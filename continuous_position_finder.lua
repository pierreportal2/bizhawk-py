-- Continuous Position Finder for Pokemon Emerald
-- Runs continuously and detects changes in real-time

local log_file = "continuous_position_finder.log"

function log_message(message)
    console.log(message)
    local file = io.open(log_file, "a")
    if file then
        file:write(os.date("[%Y-%m-%d %H:%M:%S] ") .. message .. "\n")
        file:close()
    end
end

local function clear_log()
    local file = io.open(log_file, "w")
    if file then
        file:write("Continuous Position Finder Log\n")
        file:write("==============================\n\n")
        file:close()
    end
end

-- Store previous scan for comparison
local previous_scan = {}
local scan_count = 0

local function scan_and_compare()
    local ewram_size = memory.getmemorydomainsize("EWRAM")
    local current_scan = {}
    local changes = {}
    
    -- Scan EWRAM using simple addressing (0-based offsets)
    for addr = 0, ewram_size - 1, 1 do
        local value = memory.readbyte(addr, "EWRAM")
        if value then
            current_scan[addr] = value
            
            -- Check for changes from previous scan
            if previous_scan[addr] and previous_scan[addr] ~= value then
                table.insert(changes, {
                    addr = addr,
                    old_val = previous_scan[addr],
                    new_val = value
                })
            end
        end
    end
    
    scan_count = scan_count + 1
    
    -- Report changes
    if #changes > 0 then
        console.clear()
        console.log("=== POSITION CHANGES DETECTED ===")
        console.log("Scan #" .. scan_count .. " - Found " .. #changes .. " changes:")
        console.log("")
        
        -- Show first 20 changes in console
        for i = 1, math.min(20, #changes) do
            local c = changes[i]
            console.log(string.format("0x%06X: %3d -> %3d (change: %+d)", 
                       c.addr, c.old_val, c.new_val, c.new_val - c.old_val))
        end
        
        if #changes > 20 then
            console.log("... and " .. (#changes - 20) .. " more changes")
        end
        
        -- Log all changes to file
        log_message("=== SCAN #" .. scan_count .. " - CHANGES DETECTED ===")
        for i = 1, #changes do
            local c = changes[i]
            log_message(string.format("0x%06X: %3d -> %3d (change: %+d)", 
                       c.addr, c.old_val, c.new_val, c.new_val - c.old_val))
        end
        log_message("")
        
    else
        -- Just update the console occasionally
        if scan_count % 60 == 0 then -- Every ~1 second
            console.clear()
            console.log("=== CONTINUOUS POSITION MONITOR ===")
            console.log("Scan #" .. scan_count .. " - No changes detected")
            console.log("Move your character to see position changes!")
            console.log("Check continuous_position_finder.log for results")
            console.log("=====================================")
        end
    end
    
    -- Store current scan for next comparison
    previous_scan = current_scan
end

-- Initialize
clear_log()
log_message("Starting continuous position monitoring...")
log_message("Move your character to see which addresses change!")
log_message("")

console.log("=== CONTINUOUS POSITION MONITOR ===")
console.log("Monitoring memory for changes...")
console.log("Move your character around!")
console.log("=====================================")

-- Main continuous loop
while true do
    scan_and_compare()
    emu.frameadvance() -- Required for BizHawk
end