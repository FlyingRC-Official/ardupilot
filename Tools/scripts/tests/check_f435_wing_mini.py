#!/usr/bin/env python3
# AP_FLAKE8_CLEAN
"""Check local FlyingRC F435 Wing Mini ArduPlane builds with intelhex and pyelftools.

Run after building the bootloader, copying its BIN and HEX to Tools/bootloaders,
and building Plane. Omit the package argument to check both variants.
"""

import argparse
import base64
import hashlib
import json
import re
import struct
import sys
import zlib

from pathlib import Path

from elftools.common.exceptions import ELFError
from elftools.elf.constants import SH_FLAGS
from elftools.elf.elffile import ELFFile
from intelhex import IntelHex
from intelhex import IntelHexError

ROOT = Path(__file__).resolve().parents[3]
FLASH = 0x08000000
RAM = 0x20000000
RAM_END = RAM + 384 * 1024
PAGE_SIZE = 32 * 1024
APP = FLASH + 3 * PAGE_SIZE  # Bootloader, then two parameter pages
VECTORS = struct.Struct("<136I")  # Initial SP, 15 core exceptions and 120 external IRQ slots
# Only bank 1 is used on CMU7.
BOARDS = {"CMU7": (7186, 2048), "CGU7": (7185, 1024)}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def check_elf(path, image, base, capacity):
    check(VECTORS.size <= len(image) <= capacity and len(image) % 4 == 0, f"{path.name} image size")
    ram_limit = RAM + 128 * 1024 if base == FLASH else RAM_END
    with path.open("rb") as stream:
        elf = ELFFile(stream)
        check(elf["e_machine"] == "EM_ARM" and elf.elfclass == 32 and elf.little_endian, "ELF architecture")
        # objcopy uses allocated sections. The first PT_LOAD may also cover ELF headers
        # and alignment padding before the actual vector table.
        reconstructed = bytearray(b"\xff" * len(image))
        segments = list(elf.iter_segments(type="PT_LOAD"))
        loads = []
        for section in elf.iter_sections():
            if not section["sh_flags"] & SH_FLAGS.SHF_ALLOC or not section["sh_size"]:
                continue
            address = section["sh_addr"]
            limit = address + section["sh_size"]
            check(base <= address <= limit <= base + capacity or RAM <= address <= limit <= ram_limit,
                  f"{path.name} {section.name} {address:#x}..{limit:#x} out of bounds")
            if section["sh_type"] != "SHT_NOBITS":
                matches = [s for s in segments if s.section_in_segment(section)]
                check(len(matches) == 1, f"{path.name} missing or ambiguous load segment for {section.name}")
                start = matches[0]["p_paddr"] + address - matches[0]["p_vaddr"]
                loads.append((start, section.data()))
        end = base
        for start, data in sorted(loads):
            check(end <= start and start + len(data) <= base + len(image), f"{path.name} invalid load address {start:#x}")
            end = start + len(data)
            reconstructed[start - base:end - base] = data
        check(end == base + len(image) and reconstructed == image, f"{path.name} ELF/BIN mismatch")

        vectors = elf.get_section_by_name("startup")
        stack = elf.get_section_by_name(".mstack")
        text = elf.get_section_by_name(".text")
        check(vectors and stack and text, f"{path.name} missing startup, stack or text")
        check(vectors["sh_addr"] == base and vectors.data() == image[:VECTORS.size], f"{path.name} vector table")
        sp, *handlers = VECTORS.unpack_from(image)
        check(RAM < sp <= ram_limit and sp % 8 == 0 and sp == stack["sh_addr"] + stack["sh_size"],
              f"{path.name} invalid initial stack {sp:#x}")
        check(handlers[0] == elf["e_entry"], f"{path.name} reset vector differs from ELF entry")
        for index, pc in enumerate(handlers, 1):
            check(pc & 1 and text["sh_addr"] <= pc - 1 < text["sh_addr"] + text["sh_size"],
                  f"{path.name} invalid vector {index} at {pc:#x}")
        if base == APP:
            symbols = elf.get_section_by_name(".symtab")
            check(symbols, "expected unstripped Plane ELF")
            functions = [s.name for s in symbols.iter_symbols() if s["st_info"]["type"] == "STT_FUNC"]
            for driver in ("AP_InertialSensor_BMI270", "AP_Baro_DPS310", "AP_Baro_SPL06",
                           "AP_OSD_MAX7456", "ChibiOS10UARTDriver"):
                check(any(driver in name for name in functions), f"{driver} missing from Plane ELF")
        print(f"  {path.name} {len(image)}/{capacity} bytes, SP {sp:#010x}, reset {handlers[0]:#010x}")


def check_apj(path, image, board, board_id, capacity):
    apj = json.loads(path.read_text())
    expected = {
        "magic": "APJFWv1", "board_id": board_id, "summary": board,
        "flash_total": capacity, "image_maxsize": capacity, "image_size": len(image),
        "flash_free": capacity - len(image), "extf_image_size": 0, "extflash_total": 0,
    }
    for field, value in expected.items():
        check(apj[field] == value, f"{path.name} {field} expected {value}, got {apj[field]}")
    for field, payload in (("image", image), ("extf_image", b"")):
        check(zlib.decompress(base64.b64decode(apj[field], validate=True)) == payload, f"{path.name} {field} mismatch")


def check_hex(path, image):
    data = IntelHex(str(path))
    check(data.segments() == [(FLASH, FLASH + len(image))], f"{path.name} unexpected HEX ranges")
    check(data.tobinstr() == image, f"{path.name} payload or erased padding mismatch")


def check_hwdef(path, package, board_id, flash_kb):
    header = path.read_text().replace("\\\n", "")
    defines = {name: re.sub(r"\s+", "", value)
               for name, value in re.findall(r"^#define (\w+)[ \t]+(.+)$", header, re.MULTILINE)}
    expected = {
        f"AT32F435{package}": 1, "BOARD_FLASH_SIZE": flash_kb, "APJ_BOARD_ID": board_id,
        "HAL_MEMORY_TOTAL_KB": (RAM_END - RAM) // 1024, "FLASH_LOAD_ADDRESS": f"{APP:#010x}",
        "STORAGE_FLASH_PAGE": 1, "HAL_STORAGE_SIZE": 15360, "STM32_ST_USE_TIMER": 3,
        "HAL_PWM_COUNT": 6, "SHARED_DMA_MASK": 0, "STM32_HSECLK": "8000000U",
        "HAL_SERIAL_DEVICE_LIST": "HAL_OTG1_CONFIG,HAL_USART1_CONFIG,HAL_USART2_CONFIG,HAL_USART3_CONFIG,HAL_UART4_CONFIG",
        "DEFAULT_SERIAL2_PROTOCOL": "SerialProtocol_RCIN",
    }
    for name, value in expected.items():
        check(defines.get(name) == str(value), f"{name} expected {value}, got {defines.get(name)}")
    probe = 'AP_InertialSensor_BMI270::probe(*this,hal.spi->get_device("bmi270"),ROTATION_YAW_180)'
    check(probe in defines["HAL_INS_PROBE1"], "BMI270 probe or orientation")
    check("probe_i2c_dev(AP_Baro_DPS310::probe,0,118)" in defines["HAL_BARO_PROBE1"], "DPS310 probe")
    check("probe_i2c_dev(AP_Baro_SPL06::probe,0,118)" in defines.get("HAL_BARO_PROBE2", ""), "SPA06 fallback")
    pins = {
        "SPI1_SCK": "A5", "SPI1_MISO": "A6", "SPI1_MOSI": "A7", "BMI270_CS": "A4", "OSD_CS": "C14",
        "I2C1_SCL": "B8", "I2C1_SDA": "B9", "OTG_FS_DM": "A11", "OTG_FS_DP": "A12",
        "USART1_TX": "A9", "USART1_RX": "A10", "USART2_TX": "A2", "USART2_RX": "A3",
        "USART3_TX": "B10", "USART3_RX": "B11", "UART4_TX": "A0", "UART4_RX": "A1",
    }
    groups = [(5, (0, 1, 255, 255)), (2, (2, 255, 255, 3)), (4, (4, 5, 255, 255))]
    outputs = ["B12", "H3", "A15", "B2", "B6", "B7"]
    for number, (timer, channels) in enumerate(groups, 1):
        group = defines[f"HAL_PWM_GROUP{number}"]
        mapping = ",".join(map(str, channels))
        check(group.startswith("{false,{" + mapping + "},") and f"&PWMD{timer},{timer}," in group,
              f"TIM{timer} PWM output order")
        for channel, output in enumerate(channels, 1):
            if output != 255:
                pins[f"TIM{timer}_CH{channel}"] = outputs[output]
    for name, pin in pins.items():
        check(defines[f"HAL_GPIO_PIN_{name}"] == f"PAL_LINE(GPIO{pin[0]},{pin[1:]}U)", f"{name} must be P{pin}")

    streams = set()
    requests = set()
    for name, value in defines.items():
        if name.endswith("_DMA_STREAM"):
            check(re.fullmatch(r"STM32_DMA_STREAM_ID\([12],[1-7]\)", value), f"invalid {name} {value}")
            check(value not in streams, f"{name} reuses {value}")
            streams.add(value)
            request = name.removesuffix("_DMA_STREAM").split("_", 2)[2]
            channel = name.removesuffix("STREAM") + "CHAN"
            check(defines[channel] == "STM32_DMAMUX1_" + request, f"DMAMUX request {name}")
            requests.add(request)
    expected_requests = {"ADC1", "TIM2_UP", "TIM4_UP", "TIM5_UP"}
    for bus in ("SPI1", "I2C1", "USART1", "USART2"):
        expected_requests.update((bus + "_RX", bus + "_TX"))
    check(requests == expected_requests, f"unexpected DMA mapping {requests ^ expected_requests}")


def check_board(package):
    board = f"FlyingRCF435WingMini-{package}"
    board_id, flash_kb = BOARDS[package]
    capacity = FLASH + flash_kb * 1024 - APP
    build = ROOT / "build" / board
    folder = build / "bin"
    loaders = ROOT / "Tools" / "bootloaders"
    print(f"{board} (board ID {board_id})")
    check_hwdef(build / "hwdef.h", package, board_id, flash_kb)
    boot = (loaders / f"{board}_bl.bin").read_bytes()
    check(boot.count(struct.pack("<4I", board_id, 0, capacity, 0)) == 1, "bootloader board_info mismatch")
    check_hex(loaders / f"{board}_bl.hex", boot)
    check_elf(build / "bootloader" / "AP_Bootloader", boot, FLASH, PAGE_SIZE)
    check_apj(folder / "AP_Bootloader.apj", boot, board, board_id, PAGE_SIZE)
    check((folder / "AP_Bootloader.bin").read_bytes() == boot, "stale bootloader BIN")
    plane = (folder / "arduplane.bin").read_bytes()
    check_elf(folder / "arduplane", plane, APP, capacity)
    check_apj(folder / "arduplane.apj", plane, board, board_id, capacity)
    # make_intel_hex.py explicitly fills the gap, including parameter pages, with erased bytes.
    check_hex(folder / "arduplane_with_bl.hex", boot.ljust(APP - FLASH, b"\xff") + plane)
    for path in (loaders / f"{board}_bl.bin", folder / "arduplane.bin", folder / "arduplane.apj",
                 folder / "arduplane_with_bl.hex"):
        print(f"  {hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}")
    print(f"PASS {board}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", nargs="?", choices=BOARDS)
    selected = parser.parse_args().package
    for variant in [selected] if selected else BOARDS:
        try:
            check_board(variant)
        except (ELFError, IntelHexError, KeyError, OSError, ValueError, zlib.error) as exc:
            sys.exit(f"FAIL {variant} - {exc}")
