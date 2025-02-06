-- Quick X/Y Test for Pokemon Emerald
-- Shows both addresses to determine which is X and which is Y

while true do
    local addr1 = memory.readbyte(0x0206BA, "EWRAM") or 0  -- Address 1
    local addr2 = memory.readbyte(0x0206E4, "EWRAM") or 0  -- Address 2
    
    console.clear()
    console.log("=== X/Y Address Test ===")
    console.log("Address 0x0206BA: " .. addr1)
    console.log("Address 0x0206E4: " .. addr2)
    console.log("")
    console.log("Move LEFT/RIGHT to test X coordinate")
    console.log("Move UP/DOWN to test Y coordinate")
    console.log("Watch which address changes!")
    console.log("========================")
    
    emu.frameadvance()
end