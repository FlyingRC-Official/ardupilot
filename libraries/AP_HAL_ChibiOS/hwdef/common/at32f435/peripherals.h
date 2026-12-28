/*
 * Extend the AT32F435 ChibiOS port for I2C1, UART4 and TMR5 PWM.
 * The ChibiOS registry initially only describes I2C2 and UART5.
 */
#pragma once
#include "at32_registry.h"

#undef STM32_HAS_I2C1
#define STM32_HAS_I2C1                  TRUE
#define STM32_I2C1_EVENT_HANDLER        VectorBC
#define STM32_I2C1_ERROR_HANDLER        VectorC0
#define STM32_I2C1_EVENT_NUMBER         31
#define STM32_I2C1_ERROR_NUMBER         32
#define STM32_I2C1_RX_DMA_MSK           STM32_DMA_ALL_MSK
#define STM32_I2C1_TX_DMA_MSK           STM32_DMA_ALL_MSK
#define STM32_I2C1_RX_DMA_CHN           0U
#define STM32_I2C1_TX_DMA_CHN           0U
#define STM32_I2C1CLK                   STM32_PCLK1
#define STM32_DMAMUX1_I2C1_RX           0x10U
#define STM32_DMAMUX1_I2C1_TX           0x11U
#undef I2C1
#define I2C1 ((I2C_TypeDef *)I2C1_BASE)
#define rccEnableI2C1(lp) do { (void)(lp); CRM->apb1en_bit.i2c1en = 1; (void)CRM->apb1en; } while (0)
#define rccDisableI2C1() do { CRM->apb1en_bit.i2c1en = 0; } while (0)
#define rccResetI2C1() do { CRM->apb1rst_bit.i2c1rst = 1; CRM->apb1rst_bit.i2c1rst = 0; } while (0)

#undef STM32_HAS_UART4
#define STM32_HAS_UART4                 TRUE
#define STM32_UART4_HANDLER             Vector110
#define STM32_UART4_NUMBER              52
#define STM32_UART4_RX_DMA_MSK          STM32_DMA_ALL_MSK
#define STM32_UART4_TX_DMA_MSK          STM32_DMA_ALL_MSK
#define STM32_UART4_RX_DMA_CHN          0U
#define STM32_UART4_TX_DMA_CHN          0U
#define STM32_DMAMUX1_UART4_RX          0x1EU
#define STM32_DMAMUX1_UART4_TX          0x1FU
#undef UART4
#define UART4 ((USART_TypeDef *)UART4_BASE)
#define rccEnableUART4(lp) do { (void)(lp); CRM->apb1en_bit.uart4en = 1; (void)CRM->apb1en; } while (0)
#define rccDisableUART4() do { CRM->apb1en_bit.uart4en = 0; } while (0)
#define rccResetUART4() do { CRM->apb1rst_bit.uart4rst = 1; CRM->apb1rst_bit.uart4rst = 0; } while (0)

#define STM32_DBGMCU_TIM3_STOP()        do {} while (0)
#define STM32_PWM_TIM5_IRQ_PRIORITY     7
#define STM32_IRQ_TIM5_PRIORITY         7
#define STM32_DMAMUX1_TIM5_CH1          0x48U
#define STM32_DMAMUX1_TIM5_CH2          0x49U
#define STM32_DMAMUX1_TIM5_CH3          0x4AU
#define STM32_DMAMUX1_TIM5_CH4          0x4BU
#define STM32_DMAMUX1_TIM5_UP           0x4CU
