#!/usr/bin/env python3
# AP_FLAKE8_CLEAN
"""Pin and peripheral definitions for AT32F435CGU7 and AT32F435CMU7 (QFN48).

Adapted from ThanachitTT/AT32F435_ArduPilot commit 570c2a1f.
The board selects the package, memory limits and peripheral assignments.
"""

# additional build information for ChibiOS
build = {
    "CHIBIOS_STARTUP_MK": "os/common/startup/ARMCMx/compilers/GCC/mk/startup_at32f435_437.mk",
    "CHIBIOS_PLATFORM_MK": "os/hal/ports/AT32/AT32F435xx/platform.mk"
}

# MCU parameters
mcu = {
    # ram map, as list of (address, size-kb, flags)
    # flags of 1 means DMA-capable
    # AT32F435 default SRAM is 384 KB (configurable up to 512 KB via USD)
    'RAM_MAP': [
        (0x20000000, 384, 1),
    ],

    # The bootloader must run even when the user option bytes select
    # less SRAM than the application requires.
    'RAM_MAP_BOOTLOADER': [(0x20000000, 128, 1)],

    'EXPECTED_CLOCK': 288000000,

    # Prioritise time-critical application code in the zero-wait Flash prefix.
    'LINKER_TEXT_ORDER': 'at32f435/fastcode.ld',

    'DEFINES': {
        'AT32F435': '1',
        'CRT0_AREAS_NUMBER': '1',
    }
}

pincount = {
    'A': 16,
    'B': 16,
    'C': 16,
    'D': 16,
    'E': 16,
    'F': 16,
    'G': 16,
    'H': 4,
    'I': 0,
    'J': 0,
    'K': 0,
}

AltFunction_map = {
    # format is PIN:FUNCTION : MUXNUM
    # Port A
    "PA0:TIM2_CH1": 1,
    "PA0:TIM2_ETR": 1,
    "PA0:TIM5_CH1": 2,
    "PA0:USART2_CTS": 7,
    "PA0:UART4_TX": 8,
    "PA0:EVENTOUT": 15,

    "PA1:TIM2_CH2": 1,
    "PA1:TIM5_CH2": 2,
    "PA1:USART2_RTS": 7,
    "PA1:UART4_RX": 8,
    "PA1:EVENTOUT": 15,

    "PA2:TIM2_CH3": 1,
    "PA2:TIM5_CH3": 2,
    "PA2:TIM9_CH1": 3,
    "PA2:USART2_TX": 7,
    "PA2:EVENTOUT": 15,

    "PA3:TIM2_CH4": 1,
    "PA3:TIM5_CH4": 2,
    "PA3:TIM9_CH2": 3,
    "PA3:USART2_RX": 7,
    "PA3:EVENTOUT": 15,

    "PA4:SPI1_NSS": 5,
    "PA4:SPI3_NSS": 6,
    "PA4:USART2_CK": 7,
    "PA4:EVENTOUT": 15,

    "PA5:TIM2_CH1": 1,
    "PA5:TIM2_ETR": 1,
    "PA5:SPI1_SCK": 5,
    "PA5:EVENTOUT": 15,

    "PA6:TIM3_CH1": 2,
    "PA6:SPI1_MISO": 5,
    "PA6:TIM13_CH1": 9,
    "PA6:EVENTOUT": 15,

    "PA7:TIM3_CH2": 2,
    "PA7:SPI1_MOSI": 5,
    "PA7:TIM14_CH1": 9,
    "PA7:EVENTOUT": 15,

    "PA8:TIM1_CH1": 1,
    "PA8:I2C3_SCL": 4,
    "PA8:USART1_CK": 7,
    "PA8:OTG_FS_SOF": 10,
    "PA8:EVENTOUT": 15,

    "PA9:TIM1_CH2": 1,
    "PA9:I2C1_SCL": 4,
    "PA9:SPI2_SCK": 5,
    "PA9:USART1_TX": 7,
    "PA9:EVENTOUT": 15,

    "PA10:TIM1_CH3": 1,
    "PA10:I2C1_SDA": 4,
    "PA10:SPI2_MOSI": 5,
    "PA10:USART1_RX": 7,
    "PA10:OTG_FS_ID": 10,
    "PA10:EVENTOUT": 15,

    "PA11:TIM1_CH4": 1,
    "PA11:USART1_CTS": 7,
    "PA11:CAN1_RX": 9,
    "PA11:OTG_FS_DM": 10,
    "PA11:EVENTOUT": 15,

    "PA12:TIM1_ETR": 1,
    "PA12:USART1_RTS": 7,
    "PA12:CAN1_TX": 9,
    "PA12:OTG_FS_DP": 10,
    "PA12:EVENTOUT": 15,

    "PA13:JTMS-SWDIO": 0,
    "PA13:EVENTOUT": 15,

    "PA14:JTCK-SWCLK": 0,
    "PA14:EVENTOUT": 15,

    "PA15:JTDI": 0,
    "PA15:TIM2_CH1": 1,
    "PA15:TIM2_ETR": 1,
    "PA15:SPI1_NSS": 5,
    "PA15:SPI3_NSS": 6,
    "PA15:USART1_TX": 7,
    "PA15:EVENTOUT": 15,

    # Port B
    "PB0:TIM3_CH3": 2,
    "PB0:SPI3_MOSI": 6,
    "PB0:USART2_RX": 7,
    "PB0:EVENTOUT": 15,

    "PB1:TIM3_CH4": 2,
    "PB1:SPI2_SCK": 5,
    "PB1:USART3_RTS": 7,
    "PB1:EVENTOUT": 15,

    "PB2:TIM2_CH4": 1,
    "PB2:SPI3_MOSI": 7,
    "PB2:EVENTOUT": 15,

    "PB3:JTDO": 0,
    "PB3:TIM2_CH2": 1,
    "PB3:I2C2_SDA": 4,
    "PB3:SPI1_SCK": 5,
    "PB3:SPI3_SCK": 6,
    "PB3:USART1_RX": 7,
    "PB3:EVENTOUT": 15,

    "PB4:NJTRST": 0,
    "PB4:TIM3_CH1": 2,
    "PB4:I2C3_SDA": 4,
    "PB4:SPI1_MISO": 5,
    "PB4:SPI3_MISO": 6,
    "PB4:EVENTOUT": 15,

    "PB5:TIM3_CH2": 2,
    "PB5:SPI1_MOSI": 5,
    "PB5:SPI3_MOSI": 6,
    "PB5:UART5_RX": 8,
    "PB5:CAN2_RX": 9,
    "PB5:EVENTOUT": 15,

    "PB6:TIM4_CH1": 2,
    "PB6:I2C1_SCL": 4,
    "PB6:USART1_TX": 7,
    "PB6:UART5_TX": 8,
    "PB6:CAN2_TX": 9,
    "PB6:EVENTOUT": 15,

    "PB7:TIM4_CH2": 2,
    "PB7:I2C1_SDA": 4,
    "PB7:USART1_RX": 7,
    "PB7:EVENTOUT": 15,

    "PB8:TIM4_CH3": 2,
    "PB8:I2C1_SCL": 4,
    "PB8:UART5_RX": 8,
    "PB8:CAN1_RX": 9,
    "PB8:EVENTOUT": 15,

    "PB9:TIM4_CH4": 2,
    "PB9:I2C1_SDA": 4,
    "PB9:SPI2_NSS": 5,
    "PB9:UART5_TX": 8,
    "PB9:CAN1_TX": 9,
    "PB9:EVENTOUT": 15,

    "PB10:TIM2_CH3": 1,
    "PB10:I2C2_SCL": 4,
    "PB10:SPI2_SCK": 5,
    "PB10:USART3_TX": 7,
    "PB10:EVENTOUT": 15,

    "PB11:TIM2_CH4": 1,
    "PB11:I2C2_SDA": 4,
    "PB11:USART3_RX": 7,
    "PB11:EVENTOUT": 15,

    "PB12:TIM5_CH1": 2,
    "PB12:SPI2_NSS": 5,
    "PB12:SPI3_SCK": 7,
    "PB12:CAN2_RX": 9,
    "PB12:EVENTOUT": 15,

    "PB13:SPI2_SCK": 5,
    "PB13:I2C3_SCL": 4,
    "PB13:USART3_CTS": 7,
    "PB13:CAN2_TX": 9,
    "PB13:EVENTOUT": 15,

    "PB14:SPI2_MISO": 5,
    "PB14:USART3_RTS": 7,
    "PB14:TIM12_CH1": 9,
    "PB14:EVENTOUT": 15,

    "PB15:SPI2_MOSI": 5,
    "PB15:TIM12_CH2": 9,
    "PB15:EVENTOUT": 15,

    # Port H
    "PH0:I2C1_SDA": 4,
    "PH0:EVENTOUT": 15,

    "PH1:I2C1_SCL": 4,
    "PH1:EVENTOUT": 15,

    "PH2:TIM5_CH1": 2,
    "PH2:I2C2_SCL": 4,
    "PH2:UART4_RX": 8,
    "PH2:EVENTOUT": 15,

    "PH3:TIM5_CH2": 2,
    "PH3:I2C2_SDA": 4,
    "PH3:UART4_TX": 8,
    "PH3:EVENTOUT": 15,
}

ADC1_map = {
    # format is PIN : ADC_CHANNEL (QFN-48 / LQFP-48 pins)
    "PA0": 0,
    "PA1": 1,
    "PA2": 2,
    "PA3": 3,
    "PA4": 4,
    "PA5": 5,
    "PA6": 6,
    "PA7": 7,
    "PB0": 8,
    "PB1": 9,
}

# AT32F435 uses DMAMUX (flexible DMA request multiplexer across DMA1/DMA2/EDMA).
# Setting DMA_Map = None tells dma_resolver to use DMAMUX-style dynamic allocation.
DMA_Map = None
