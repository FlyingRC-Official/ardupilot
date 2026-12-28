#pragma once

#if defined(AT32F435)
// get_mcu_desc() matches the low twelve bits of the AT32 product ID.
const mcu_des_t mcu_descriptions[] = {
    { 0x34D, "AT32F435CGU7" },
    { 0x54C, "AT32F435CMU7" },
    { 0x55B, "AT32F435CMU7-E" },
};

const mcu_rev_t silicon_revs[] = {};
#endif
