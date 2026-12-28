/* AT32F435 Cortex-M4F. Use the package selected by hwdef.dat. */
#pragma once
#define CORTEX_MODEL            4
#define CORTEX_HAS_FPU          1
#define CORTEX_PRIORITY_BITS    4U
#define CORTEX_NUM_VECTORS      120
#define CORTEX_MPU_REGIONS      8

#if !defined(_FROM_ASM_)
#include "hwdef.h"
#if defined(AT32F435CGU7) == defined(AT32F435CMU7)
#error "Select exactly one AT32F435 package"
#endif

#pragma push_macro("FALSE")
#pragma push_macro("TRUE")
#undef FALSE
#undef TRUE
// Keep legacy BSP typedefs out of the MAVLink message namespace.
#define s32 at32_s32
#define s16 at32_s16
#define s8 at32_s8
#define u32 at32_u32
#define u16 at32_u16
#define u8 at32_u8
#define error_status at32_error_status
#include "at32f435_437.h"
#undef s32
#undef s16
#undef s8
#undef u32
#undef u16
#undef u8
#undef error_status
#pragma pop_macro("TRUE")
#pragma pop_macro("FALSE")

#if CORTEX_MODEL != __CORTEX_M
#error "CMSIS __CORTEX_M mismatch"
#endif
#endif
