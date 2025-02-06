-- Test different data types for position addresses

while true do
    -- Test X address (0x5DEC)
    local x_byte = memory.readbyte(0x5DEC, "IWRAM") or 0
    local x_word = memory.read_u16_le(0x5DEC, "IWRAM") or 0
    local x_sword = memory.read_s16_le(0x5DEC, "IWRAM") or 0
    local x_dword = memory.read_u32_le(0x5DEC, "IWRAM") or 0
    local x_sdword = memory.read_s32_le(0x5DEC, "IWRAM") or 0
    
    -- Test Y address (0x5DE8)
    local y_byte = memory.readbyte(0x5DE8, "IWRAM") or 0
    local y_word = memory.read_u16_le(0x5DE8, "IWRAM") or 0
    local y_sword = memory.read_s16_le(0x5DE8, "IWRAM") or 0
    local y_dword = memory.read_u32_le(0x5DE8, "IWRAM") or 0
    local y_sdword = memory.read_s32_le(0x5DE8, "IWRAM") or 0
    
    console.clear()
    console.log("=== Data Type Test ===")
    console.log("X Address (0x5DEC):")
    console.log("  Byte (u8):      " .. x_byte)
    console.log("  Word (u16):     " .. x_word)
    console.log("  Signed Word (s16): " .. x_sword)
    console.log("  DWord (u32):    " .. x_dword)
    console.log("  Signed DWord (s32): " .. x_sdword)
    console.log("")
    console.log("Y Address (0x5DE8):")
    console.log("  Byte (u8):      " .. y_byte)
    console.log("  Word (u16):     " .. y_word)
    console.log("  Signed Word (s16): " .. y_sword)
    console.log("  DWord (u32):    " .. y_dword)
    console.log("  Signed DWord (s32): " .. y_sdword)
    console.log("=====================")
    
    emu.frameadvance()
end