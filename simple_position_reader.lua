-- Simple Pokemon Emerald Position Reader
-- Using correct IWRAM addresses with signed 16-bit words

while true do
    local x = memory.read_s16_le(0x5DEC, "IWRAM") or 0
    local y = memory.read_s16_le(0x5DE8, "IWRAM") or 0
    
    -- Write to JSON for Python
    local json_str = '{"x": ' .. x .. ', "y": ' .. y .. '}'
    local file = io.open("position.json", "w")
    if file then
        file:write(json_str)
        file:close()
    end
    
    -- Display in console
    console.clear()
    console.log("X: " .. x .. ", Y: " .. y)
    
    emu.frameadvance()
end