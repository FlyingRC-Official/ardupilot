/*
 * Default mcuconf.h settings for AT32F435xx boards.
 * Override values in hwdef.dat as needed.
 */
#pragma once

#ifndef AT32F435_MCUCONF
#define AT32F435_MCUCONF
#endif

#ifndef UID_BASE
#define UID_BASE                            0x1FFFF7E8U
#endif

#ifndef DBGMCU_BASE
#define DBGMCU_BASE                         0xE0042000U
#endif

/*
 * HAL driver system settings.
 */
#ifndef AT32_NO_INIT
#define AT32_NO_INIT                        FALSE
#endif

#ifndef AT32_HEXT_ENABLED
#define AT32_HEXT_ENABLED                   TRUE
#endif

#ifndef AT32_HICK_ENABLED
#define AT32_HICK_ENABLED                   TRUE
#endif

#ifndef AT32_LICK_ENABLED
#define AT32_LICK_ENABLED                   FALSE
#endif

#ifndef AT32_LEXT_ENABLED
#define AT32_LEXT_ENABLED                   FALSE
#endif

#define STM32_VDD                           330U

/*
 * ADC driver system settings (ADCv2).
 * AnalogIn selects the AT32 HCLK/12 prescaler before calibration.
 */
#ifndef STM32_ADC_ADCPRE
#define STM32_ADC_ADCPRE                    ADC_CCR_ADCPRE_DIV6
#endif
#ifndef STM32_ADC_USE_ADC1
#define STM32_ADC_USE_ADC1                  TRUE
#endif
#ifndef STM32_ADC_USE_ADC2
#define STM32_ADC_USE_ADC2                  FALSE
#endif
#ifndef STM32_ADC_USE_ADC3
#define STM32_ADC_USE_ADC3                  FALSE
#endif
#ifndef STM32_ADC_ADC1_DMA_PRIORITY
#define STM32_ADC_ADC1_DMA_PRIORITY         2
#endif
#ifndef STM32_ADC_ADC2_DMA_PRIORITY
#define STM32_ADC_ADC2_DMA_PRIORITY         2
#endif
#ifndef STM32_ADC_ADC3_DMA_PRIORITY
#define STM32_ADC_ADC3_DMA_PRIORITY         2
#endif
#ifndef STM32_ADC_IRQ_PRIORITY
#define STM32_ADC_IRQ_PRIORITY              6
#endif
#ifndef STM32_ADC_ADC1_DMA_IRQ_PRIORITY
#define STM32_ADC_ADC1_DMA_IRQ_PRIORITY     6
#endif
#ifndef STM32_ADC_ADC2_DMA_IRQ_PRIORITY
#define STM32_ADC_ADC2_DMA_IRQ_PRIORITY     6
#endif
#ifndef STM32_ADC_ADC3_DMA_IRQ_PRIORITY
#define STM32_ADC_ADC3_DMA_IRQ_PRIORITY     6
#endif

/*
 * EXTI driver system settings.
 */
#define STM32_IRQ_EXTI0_PRIORITY            6
#define STM32_IRQ_EXTI1_PRIORITY            6
#define STM32_IRQ_EXTI2_PRIORITY            6
#define STM32_IRQ_EXTI3_PRIORITY            6
#define STM32_IRQ_EXTI4_PRIORITY            6
#define STM32_IRQ_EXTI5_9_PRIORITY          6
#define STM32_IRQ_EXTI10_15_PRIORITY        6
#define STM32_IRQ_EXTI16_PRIORITY           6
#define STM32_IRQ_EXTI17_PRIORITY           15
#define STM32_IRQ_EXTI18_PRIORITY           6
#define STM32_IRQ_EXTI19_PRIORITY           6
#define STM32_IRQ_EXTI20_PRIORITY           6
#define STM32_IRQ_EXTI21_PRIORITY           15
#define STM32_IRQ_EXTI22_PRIORITY           15

/*
 * GPT driver system settings.
 */
#define STM32_GPT_USE_TIM1                  FALSE
#define STM32_GPT_USE_TIM2                  FALSE
#define STM32_GPT_USE_TIM3                  FALSE
#define STM32_GPT_USE_TIM4                  FALSE
#define STM32_GPT_USE_TIM5                  FALSE
#define STM32_GPT_USE_TIM6                  FALSE
#define STM32_GPT_USE_TIM7                  FALSE
#define STM32_GPT_USE_TIM8                  FALSE
#define STM32_GPT_USE_TIM9                  FALSE
#define STM32_GPT_USE_TIM10                 FALSE
#define STM32_GPT_USE_TIM11                 FALSE
#define STM32_GPT_USE_TIM12                 FALSE
#define STM32_GPT_USE_TIM13                 FALSE
#define STM32_GPT_USE_TIM14                 FALSE

/*
 * I2C driver system settings (I2Cv2).
 */
#ifndef STM32_I2C_USE_I2C1
#define STM32_I2C_USE_I2C1                  FALSE
#endif
#ifndef STM32_I2C_USE_I2C2
#define STM32_I2C_USE_I2C2                  FALSE
#endif
#ifndef STM32_I2C_USE_I2C3
#define STM32_I2C_USE_I2C3                  FALSE
#endif
#ifndef STM32_I2C_USE_I2C4
#define STM32_I2C_USE_I2C4                  FALSE
#endif
#ifndef STM32_I2C_BUSY_TIMEOUT
#define STM32_I2C_BUSY_TIMEOUT              50
#endif
#ifndef STM32_I2C_I2C1_IRQ_PRIORITY
#define STM32_I2C_I2C1_IRQ_PRIORITY         5
#endif
#ifndef STM32_I2C_I2C2_IRQ_PRIORITY
#define STM32_I2C_I2C2_IRQ_PRIORITY         5
#endif
#ifndef STM32_I2C_I2C3_IRQ_PRIORITY
#define STM32_I2C_I2C3_IRQ_PRIORITY         5
#endif
#ifndef STM32_I2C_I2C1_DMA_PRIORITY
#define STM32_I2C_I2C1_DMA_PRIORITY         3
#endif
#ifndef STM32_I2C_I2C2_DMA_PRIORITY
#define STM32_I2C_I2C2_DMA_PRIORITY         3
#endif
#ifndef STM32_I2C_I2C3_DMA_PRIORITY
#define STM32_I2C_I2C3_DMA_PRIORITY         3
#endif
#ifndef STM32_I2C_DMA_ERROR_HOOK
#define STM32_I2C_DMA_ERROR_HOOK(i2cp)      STM32_DMA_ERROR_HOOK(i2cp)
#endif
#ifndef STM32_I2C_ISR_LIMIT
#define STM32_I2C_ISR_LIMIT                 6
#endif

/*
 * PWM driver system settings (TIMv1).
 */
#ifndef STM32_PWM_USE_ADVANCED
#define STM32_PWM_USE_ADVANCED              FALSE
#endif
#ifndef STM32_PWM_USE_TIM2
#define STM32_PWM_USE_TIM2                  FALSE
#endif
#ifndef STM32_PWM_USE_TIM3
#define STM32_PWM_USE_TIM3                  FALSE
#endif
#ifndef STM32_PWM_USE_TIM4
#define STM32_PWM_USE_TIM4                  FALSE
#endif
#ifndef STM32_PWM_USE_TIM5
#define STM32_PWM_USE_TIM5                  FALSE
#endif
#ifndef STM32_PWM_USE_TIM12
#define STM32_PWM_USE_TIM12                 FALSE
#endif
#define STM32_PWM_TIM1_IRQ_PRIORITY         7
#define STM32_PWM_TIM2_IRQ_PRIORITY         7
#define STM32_PWM_TIM3_IRQ_PRIORITY         7
#define STM32_PWM_TIM4_IRQ_PRIORITY         7
#define STM32_PWM_TIM12_IRQ_PRIORITY        7

#define STM32_IRQ_TIM2_PRIORITY             7
#define STM32_IRQ_TIM3_PRIORITY             7
#define STM32_IRQ_TIM4_PRIORITY             7
#define STM32_IRQ_TIM8_BRK_TIM12_PRIORITY   7

/*
 * SERIAL / UART driver system settings (USARTv1).
 */
#ifndef STM32_SERIAL_USE_USART1
#define STM32_SERIAL_USE_USART1             FALSE
#endif
#ifndef STM32_SERIAL_USE_USART2
#define STM32_SERIAL_USE_USART2             FALSE
#endif
#ifndef STM32_SERIAL_USE_USART3
#define STM32_SERIAL_USE_USART3             FALSE
#endif
#ifndef STM32_SERIAL_USE_UART4
#define STM32_SERIAL_USE_UART4              FALSE
#endif
#ifndef STM32_SERIAL_USE_UART5
#define STM32_SERIAL_USE_UART5              FALSE
#endif
#ifndef STM32_SERIAL_USE_USART6
#define STM32_SERIAL_USE_USART6             FALSE
#endif
#ifndef STM32_SERIAL_USE_UART7
#define STM32_SERIAL_USE_UART7              FALSE
#endif
#ifndef STM32_SERIAL_USE_UART8
#define STM32_SERIAL_USE_UART8              FALSE
#endif
// Use the same priority as the corresponding AP UART RX DMA interrupt.
#define STM32_SERIAL_USART1_PRIORITY        12
#define STM32_SERIAL_USART2_PRIORITY        12
#define STM32_SERIAL_USART3_PRIORITY        11
#define STM32_SERIAL_UART4_PRIORITY         11
#define STM32_SERIAL_UART5_PRIORITY         11
#define STM32_SERIAL_USART6_PRIORITY        11
#define STM32_SERIAL_UART7_PRIORITY         11
#define STM32_SERIAL_UART8_PRIORITY         11

#define STM32_UART_USART1_DMA_PRIORITY      0
#define STM32_UART_USART2_DMA_PRIORITY      0
#define STM32_UART_USART3_DMA_PRIORITY      0
#define STM32_UART_UART4_DMA_PRIORITY       0
#define STM32_UART_UART5_DMA_PRIORITY       0
#define STM32_UART_DMA_ERROR_HOOK(uartp)    STM32_DMA_ERROR_HOOK(uartp)

#define STM32_IRQ_USART1_PRIORITY           12
#define STM32_IRQ_USART2_PRIORITY           12
#define STM32_IRQ_USART3_PRIORITY           12
#define STM32_IRQ_UART4_PRIORITY            12
#define STM32_IRQ_UART5_PRIORITY            12

/*
 * SPI driver system settings (SPIv1).
 */
#ifndef STM32_SPI_USE_SPI1
#define STM32_SPI_USE_SPI1                  FALSE
#endif
#ifndef STM32_SPI_USE_SPI2
#define STM32_SPI_USE_SPI2                  FALSE
#endif
#ifndef STM32_SPI_USE_SPI3
#define STM32_SPI_USE_SPI3                  FALSE
#endif
#ifndef STM32_SPI_USE_SPI4
#define STM32_SPI_USE_SPI4                  FALSE
#endif
#define STM32_SPI_SPI1_DMA_PRIORITY         1
#define STM32_SPI_SPI2_DMA_PRIORITY         1
#define STM32_SPI_SPI3_DMA_PRIORITY         1
#define STM32_SPI_SPI4_DMA_PRIORITY         1
#define STM32_SPI_SPI1_IRQ_PRIORITY         10
#define STM32_SPI_SPI2_IRQ_PRIORITY         10
#define STM32_SPI_SPI3_IRQ_PRIORITY         10
#define STM32_SPI_SPI4_IRQ_PRIORITY         10
#define STM32_SPI_DMA_ERROR_HOOK(spip)      STM32_DMA_ERROR_HOOK(spip)

/*
 * ST driver system settings (use 32-bit TMR5 since TMR2 is used for PWM1 on PB3).
 */
#ifndef STM32_ST_IRQ_PRIORITY
#define STM32_ST_IRQ_PRIORITY               8
#endif
#ifndef STM32_ST_USE_TIMER
#define STM32_ST_USE_TIMER                  5
#endif

/*
 * USB OTGFS driver system settings.
 */
#ifndef AT32_USB_USE_OTG1
#define AT32_USB_USE_OTG1                   STM32_USB_USE_OTG1
#endif
#ifndef AT32_USB_USE_OTG2
#define AT32_USB_USE_OTG2                   FALSE
#endif
#ifndef STM32_USB_USE_OTG2
#define STM32_USB_USE_OTG2                  FALSE
#endif
#ifndef STM32_USB_OTG1_IRQ_PRIORITY
#define STM32_USB_OTG1_IRQ_PRIORITY         14
#endif
#ifndef STM32_USB_OTG1_RX_FIFO_SIZE
#define STM32_USB_OTG1_RX_FIFO_SIZE         512
#endif
#ifndef STM32_USB_OTGFIFO_FILL_BASEPRI
#define STM32_USB_OTGFIFO_FILL_BASEPRI      0
#endif

/*
 * WDG driver system settings.
 */
#define STM32_WDG_USE_IWDG                  FALSE

/*
 * Compatibility bit masks used by AP_HAL_ChibiOS drivers.
 */
#ifndef TIM_DIER_UDE
#define TIM_DIER_UDE                        (1U << 8)
#endif
#ifndef I2C_CR1_SMBHEN
#define I2C_CR1_SMBHEN                      (1U << 20)
#endif
#ifndef USART_CR3_ONEBIT
#define USART_CR3_ONEBIT                    (1U << 11)
#endif

#include "at32f435/peripherals.h"
