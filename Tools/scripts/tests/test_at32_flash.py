#!/usr/bin/env python3
# AP_FLAKE8_CLEAN
"""Exercise the AT32 NOR flash driver and AP_FlashStorage on a host with a C++ compiler."""

import os
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

MOCK = r"""
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <functional>
#include <algorithm>

#define AT32F435 1
#define FLASH_LOAD_ADDRESS 0x08018000U
#define FLASH_BOOTLOADER_LOAD_KB 96
#define FLASH_RESERVE_END_KB 0
#define APP_START_OFFSET_KB 0
static struct { uint32_t fw_size; } board_info;
#define HAL_STORAGE_SIZE 15360
#define STORAGE_FLASH_PAGE 1
#define AP_FLASHSTORAGE_TYPE AP_FLASHSTORAGE_TYPE_H7
#define FLASH_BANK1_PRGMERR_FLAG 4U
#define FLASH_BANK1_EPPERR_FLAG 16U
#define FLASH_BANK1_ODF_FLAG 32U
#define FLASH_UNLOCK_KEY1 0x45670123U
#define FLASH_UNLOCK_KEY2 0xCDEF89ABU
#define FLASH_BANK2_START_ADDR (0x08000000U + BANK_SIZE)
#define STM32_FLASH_DISABLE_ISR 0
#define hrt_millis32() 0U
#define stm32_cacheBufferInvalidate(p, n) ((void)0)
#define MIN(a,b) ((a)<(b)?(a):(b))
#define ARRAY_SIZE(a) (sizeof(a)/sizeof(a[0]))
#define PACKED __attribute__((packed))
#define INTERNAL_ERROR(x) assert(false)
#define WARN_IF_UNUSED
#define FUNCTOR_TYPEDEF(name, ret, ...) using name = std::function<ret(__VA_ARGS__)>

static uint8_t memory[BOARD_FLASH_SIZE * 1024U];
static uint16_t capacity = CAPACITY;
static bool fail;
static unsigned erases;
uint32_t stm32_flash_getpagesize(uint32_t page);
struct Control { unsigned oplk, secers, blkers, erstr, fprgm; };
struct Status {
    uint32_t errors;
    operator uint32_t() const { return errors; }
    void operator=(uint32_t v) { errors &= ~v; }  // write-one-to-clear
};
static struct {
    Control ctrl_bit, ctrl2_bit;
    struct { bool obf; } sts_bit, sts2_bit;
    struct { bool btopt; } usd_bit;
    Status sts, sts2;
    uint32_t addr, addr2, unlock, unlock2;
} controller;
#define FLASH (&controller)
static struct { uint16_t eopb0; } options;
#define USD (&options)
#define FLASH_EOPB0_SRAM_384K 2U

static uint32_t offset(uint32_t addr) {
    assert((addr & 3U) == 0U && addr - 0x08000000U <= sizeof(memory) - 4U);
    return addr - 0x08000000U;
}
static uint16_t getreg16(uint32_t addr) {
    assert(addr == 0x1FFFF7E0U);
    return capacity;
}
static uint32_t getreg32(uint32_t addr) {
    uint32_t word;
    memcpy(&word, memory + offset(addr), 4);
    return word;
}
static void putreg32(uint32_t value, uint32_t addr) {
    const bool second = offset(addr) >= BANK_SIZE;
    assert((second ? FLASH->ctrl2_bit : FLASH->ctrl_bit).fprgm);
    assert(getreg32(addr) == UINT32_MAX);
    if (fail) {
        (second ? FLASH->sts2 : FLASH->sts).errors = FLASH_BANK1_PRGMERR_FLAG;
    } else {
        memcpy(memory + offset(addr), &value, 4);
    }
}
static void __DSB() {
    for (bool second : {false, true}) {
        Control &ctl = second ? FLASH->ctrl2_bit : FLASH->ctrl_bit;
        if (ctl.erstr) {
            const uint32_t idx = offset(second ? FLASH->addr2 : FLASH->addr);
            const auto length = ctl.blkers ? 65536U : SECTOR;
            assert(ctl.secers != ctl.blkers && second == (idx >= BANK_SIZE) && idx % length == 0);
            assert(ctl.blkers == (idx >= 128U*1024U));
            ctl.erstr = 0;
            if (fail) {
                (second ? FLASH->sts2 : FLASH->sts).errors = FLASH_BANK1_EPPERR_FLAG;
            } else {
                memset(memory + idx, 0xff, length);
                erases++;
            }
        }
    }
}
"""

TEST = r"""
int main() {
    constexpr uint32_t base = 0x08000000U, page = 32768U;
    uint32_t zero = 0;
    assert(!stm32_flash_erasepage(1));
    FLASH->usd_bit.btopt = true;
    for (unsigned i = 0; i < 8; i++) {
        USD->eopb0 = i;
        assert((stm32_flash_getnumpages() != 0) == (i <= 2));
    }
    USD->eopb0 = FLASH_EOPB0_SRAM_384K;
    capacity = CAPACITY == 4032 ? 1024 : 4032;
    board_info.fw_size = sizeof(memory) - 3*page;
    flash_init();
    assert(board_info.fw_size == 0 && num_pages == 0);
    assert(!stm32_flash_erasepage(1));
    assert(!stm32_flash_write(base, &zero, 4));
    capacity = CAPACITY;
    board_info.fw_size = sizeof(memory) - 3*page;
    flash_init();
    assert(flash_base_page == 3 && (uintptr_t)flash_base == stm32_flash_getpageaddr(3));
    assert(num_pages == stm32_flash_getnumpages() && board_info.fw_size == sizeof(memory) - 3*page);
    assert(stm32_flash_getnumpages() == 2U + sizeof(memory)/(2U*page));
    assert(!stm32_flash_erasepage(stm32_flash_getnumpages()));
    assert(!stm32_flash_write(base - 4, &zero, 4));
    assert(!stm32_flash_write(base + sizeof(memory), &zero, 4));
    assert(!stm32_flash_write(base + 1, &zero, 4));
    assert(!stm32_flash_write(base, &zero, 2));
    assert(!stm32_flash_write(base + page, &zero, 0xFFFFFFFCU));
    uint32_t next = base;
    unsigned expected_erases = 0;
    for (unsigned i = 0; i < stm32_flash_getnumpages(); i++) {
        const uint32_t addr = stm32_flash_getpageaddr(i);
        const auto size = i < 4 ? page : page*2U;
        assert(addr == next && stm32_flash_getpagesize(i) == size);
        next += size;
        assert(stm32_flash_erasepage(i));
        expected_erases += i < 4 ? page/SECTOR : 1U;
        assert(erases == expected_erases);
        fail = true;
        assert(!stm32_flash_write(addr, &zero, 4));
        assert(!stm32_flash_erasepage(i));
        fail = false;
        assert(stm32_flash_write(addr, &zero, 4));
        assert(stm32_flash_write(addr + size - 4, &zero, 4));
        assert(stm32_flash_write(addr, &zero, 4));
        uint32_t changed = 1;
        assert(!stm32_flash_write(addr, &changed, 4));
    }
    assert(next == base + sizeof(memory));
    static uint8_t params[HAL_STORAGE_SIZE], expected[HAL_STORAGE_SIZE];
    auto write = [](uint8_t s, uint32_t i, const uint8_t *p, uint16_t n) {
        assert(s < 2 && i+n <= page);
        return stm32_flash_write(base + (s+1)*page + i, p, n);
    };
    auto read = [](uint8_t s, uint32_t i, uint8_t *p, uint16_t n) {
        assert(s < 2 && i+n <= page);
        memcpy(p, memory + (s+1)*page + i, n);
        return true;
    };
    auto erase = [](uint8_t s) { assert(s < 2); return stm32_flash_erasepage(s+1); };
    static AP_FlashStorage log(params, page, write, read, erase, [] { return true; });
    assert(log.init());
    const auto initial = erases;
    for (unsigned round = 1; round <= 3; round++) {
        for (unsigned i = 0; i < sizeof(params); i += 8) {
            memset(params+i, round + i/8, 8);
            assert(log.write(i, 8));
        }
        memcpy(expected, params, sizeof(params));
        assert(log.init());
        assert(memcmp(params, expected, sizeof(params)) == 0);
    }
    assert(erases > initial);
    assert(getreg32(base + page - 4) == 0 && getreg32(FLASH_LOAD_ADDRESS) == 0);
    printf("AT32 %u KiB: flash boundaries, errors, storage rollover and reload passed\n", CAPACITY);
}
"""


def source(path):
    text = (ROOT / path).read_text()
    return re.sub(r"^#(?:include|pragma once).*", "", text, flags=re.MULTILINE)


def test_at32_flash():
    driver = source("libraries/AP_HAL_ChibiOS/hwdef/common/flash.c")
    # Replace the four ARM assembly/load-store primitives with simulated memory access.
    start = driver.index("static inline uint16_t getreg16")
    end = driver.index("static void stm32_flash_wait_idle", start)
    driver = driver[:start] + driver[end:]
    boot = source("Tools/AP_Bootloader/support.cpp")
    boot = boot[boot.index("static uint32_t flash_base_page;"):boot.index("void flash_set_keep_unlocked")]
    storage = source("libraries/AP_FlashStorage/AP_FlashStorage.h") + source("libraries/AP_FlashStorage/AP_FlashStorage.cpp")
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "test_at32_flash"
        for variant, size, sector, bank, capacity in (("G", 1024, 2048, 524288, 1024), ("M", 2048, 4096, 2097152, 4032)):
            subprocess.run([os.getenv("CXX", "c++"), "-std=c++17", "-O2", "-x", "c++", "-", "-o", binary,
                            f"-DAT32F435x{variant}", f"-DBOARD_FLASH_SIZE={size}", f"-DSECTOR={sector}",
                            f"-DBANK_SIZE={bank}", f"-DCAPACITY={capacity}"],
                           input=MOCK + driver + boot + storage + TEST, text=True, check=True)
            subprocess.run([binary], check=True)


if __name__ == "__main__":
    test_at32_flash()
