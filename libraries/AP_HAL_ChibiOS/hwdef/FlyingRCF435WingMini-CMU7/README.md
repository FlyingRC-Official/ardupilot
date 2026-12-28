# FlyingRC F435 Wing Mini V1

Experimental ArduPlane port for the **AT32F435** board fitted with BMI270 and SPA06-003.
The CMU7 reached ArduPilot Ready and reported IMU and barometer data over USB after an APJ update.
The CGU7 is build-tested only. Output timing and flight behavior remain untested.
Keep propellers off and motor power disconnected. Back up existing firmware, parameters and logs before programming.

## Select by the marking on the MCU

| Marking | Waf target | Local APJ ID | Application space |
| --- | --- | --- | --- |
| AT32F435CMU7 | FlyingRCF435WingMini-CMU7 | 7186 | 1952 KiB in bank 1 |
| AT32F435CGU7 | FlyingRCF435WingMini-CGU7 | 7185 | 928 KiB across both banks |

These experimental IDs are local to this fork. The STM32F405 FlyingRC F4 Wing Mini is a different product.
Use only the matching initial-install `arduplane_with_bl.hex`. It includes the bootloader and fills the
parameter area with erased bytes. An existing installation of this board's matching AP bootloader can use
`arduplane.apj` for an application update. Never interchange the two variants. The ELF files are for debugging.

## Build

Start at the root of this ArduPilot checkout with Arm GCC 10.2.1, the ArduPilot Python dependencies,
`intelhex` and `pyelftools`. The AT32 ChibiOS checkout is separate so other targets keep using their original
submodule. If it is already available, set `AT32_CHIBIOS` to that checkout and skip the clone.
Configuration checks the revision. The two boards share the CMU7 directory's include files.

```sh
git submodule update --init --recursive
git clone https://github.com/ThanachitTT/AT32F435_ChibiOS.git ../chibios-at32
git -C ../chibios-at32 checkout --detach e6b3697c76466928870bb9f9a0911e82a945b08c
python3 Tools/scripts/build_bootloaders.py 'FlyingRCF435WingMini-*'
for part in CMU7 CGU7; do
    ./waf configure --board "FlyingRCF435WingMini-$part" --no-submodule-update
    ./waf plane
done
python3 Tools/scripts/tests/test_at32_flash.py
python3 Tools/scripts/tests/check_f435_wing_mini.py
```

The images are in `build/<target>/bin/`. The host flash test uses a C++17 compiler and a simulated flash controller.
The image checker compares the linked ELF sections, vectors, board IDs, BIN, APJ and combined HEX for both boards.

## Memory

The 8 MHz crystal drives a 288 MHz system clock. The bootloader uses the first 128 KiB of SRAM.
The application expects at least 384 KiB of contiguous SRAM at `0x20000000`.
The bootloader checks the density register, bank 1 boot selection and EOPB0 settings 0 through 2.
It leaves option bytes unchanged and reports zero application capacity on mismatch.

| Inclusive range | Purpose |
| --- | --- |
| 0x08000000–0x08007FFF | AP bootloader |
| 0x08008000–0x08017FFF | Two 32 KiB logical pages for 15 KiB of parameter storage |
| 0x08018000–0x080FFFFF | CGU7 application |
| 0x08018000–0x081FFFFF | CMU7 application |

CMU7 bank 2 is outside the AP image. An external programmer's full-chip erase can still destroy its contents.
Both packages use sector erases below 128 KiB and 64 KiB block erases above it. Flash operations can stall the CPU.
Test erase time, watchdog behavior, power loss and parameter retention on hardware.

### Application code placement

Both variants use [the F435 text order](../common/at32f435/fastcode.ld). The CPU's zero-wait region
starts at the beginning of bank 1. The first 96 KiB are reserved on both variants. The installed
option bytes determine how much of the application runs there (reference manual, table 5-6).

| EOPB0 low bits | SRAM | Zero-wait Flash | Available to the application | Exclusive end |
| --- | ---: | ---: | ---: | --- |
| 000 | 512 KiB | 128 KiB | 32 KiB | 0x08020000 |
| 001 | 448 KiB | 192 KiB | 96 KiB | 0x08030000 |
| 010 | 384 KiB | 256 KiB | 160 KiB | 0x08040000 |

The image checker verifies the timer, interrupt, scheduler and BMI270 paths in the first 32 KiB,
the MAVLink send path and the four Plane fast-task entry points in the first 96 KiB, and selected
controller, output, DCM and EKF3 functions in the first 160 KiB. The EKF3 rotation matrix output
stays with prediction. The smaller CGU7 build also fits position and height fusion into this window.

The linker orders complete input sections without adding padding at the three boundaries.
The image checker scans every `.text` function for crossings at all three addresses above.
These checks depend on the final code sizes. If one fails, inspect the named function and
reorder nearby sections in the shared text order, then build and check both variants again.

After a toolchain or feature change, rebuild both boards, run the image checker and inspect the
`__f435_*` markers in each `Linker.map`. The checks cover placement in the standard Plane builds.
Measure IMU timing, control-loop overruns and simultaneous MAVLink streams on the target before
drawing conclusions about real-time performance. Bootloaders retain the standard link order.

## Connections and first checks

| Device | Connection and defaults |
| --- | --- |
| USB | SERIAL0, PA11/PA12, MAVLink |
| GPS | SERIAL1, PA9/PA10 |
| Receiver | SERIAL2, PA2/PA3, serial RC input for CRSF |
| Inverted SBUS | SERIAL3, PB10/PB11, disabled by default. Move RC input from SERIAL2 to SERIAL3 to test SBUS. |
| DJI | SERIAL4, PA0/PA1, MSP DisplayPort |
| BMI270 | SPI1, PA4 CS, PC13 interrupt pad, Yaw180 |
| Analog OSD | MAX7456 compatible, SPI1, PC14 CS |
| SPA06-003 | I2C1 at 0x76, PB8/PB9 shared with the external bus |
| Optional airspeed sensor | No onboard sensor. Select the installed sensor with ARSPD_TYPE and use ARSPD_BUS 0 for I2C1. |
| Voltage | PB1, analog pin 9, 21:1 divider |
| Current | PB0, analog pin 8. Select and calibrate the external sensor before enabling current monitoring. |
| S1/S2 | TMR5, PB12/PH3 |
| S3/S4 | TMR2, PA15/PB2. PB2 is also BOOT1. |
| S5/S6 | TMR4, PB6/PB7 |

INAV 9.1.0 displayed DPS310 for the SPA06-003 on the tested CMU7. Register 0x0D returned 0x11 twice.
The ArduPilot SPL06 driver handles this ID using its SPA06 path with 21 bytes of calibration data.
The reported BARO1_DEVID was 1472001 (0x167601).

Check USB enumeration and bootloader handoff, then move each axis independently and confirm HUD direction,
stationary gyro behavior with analog OSD active, barometer response, receiver failsafe and all six outputs.
Check voltage against a meter. Check PWM timing with a scope before connecting servos or ESCs.
DShot and high-rate serial traffic need separate bench verification. PA8 is held low.
There is no onboard log storage configured. The smaller CGU7 build uses the reduced FPV/OSD feature set.

## Sources

The MCU support adapts [ThanachitTT's ArduPilot port](https://github.com/ThanachitTT/AT32F435_ArduPilot/commit/570c2a1f8ed63176e2d43da096d2f54ddee0064a)
and uses [the companion ChibiOS port](https://github.com/ThanachitTT/AT32F435_ChibiOS/commit/e6b3697c76466928870bb9f9a0911e82a945b08c).
Pin assignments follow the FlyingRC F435 Wing Mini V1 schematic and
[the FlyingRC INAV target](https://github.com/FlyingRC-Official/inav/tree/6496bb4ec751d377212a40dfd34af51c6c6d8aa2/src/main/target/FLYINGRCF435WINGMINI).
See the [Artery F435/437 reference manual](https://www.arterychip.com/download/RM/RM_AT32F435_437_V2.07_EN.pdf) for memory and flash controller details.
