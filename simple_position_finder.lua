-- Simple Position Finder for Pokemon Emerald
-- Uses BizHawk's memory addressing directly

local log_file = "simple_position_finder.log"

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
        file:write("Simple Position Finder Log\n")
        file:write("=========================\n\n")
        file:close()
    end
end

-- Store previous scan for comparison
local previous_scan = {}

local function simple_scan()
    clear_log()
    log_message("=== Simple Position Scanner ===")
    log_message("Scanning EWRAM for changing values...")
    log_message("")
    
    local ewram_size = memory.getmemorydomainsize("EWRAM")
    log_message("EWRAM Size: " .. ewram_size .. " bytes")
    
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
    
    -- Report changes
    if #changes > 0 then
        log_message("=== MEMORY ADDRESSES THAT CHANGED ===")
        log_message(string.format("Found %d addresses that changed:", #changes))
        log_message("")
        
        -- Show first 50 changes
        for i = 1, math.min(50, #changes) do
            local c = changes[i]
            log_message(string.format("0x%06X: %3d -> %3d (change: %+d)", 
                       c.addr, c.old_val, c.new_val, c.new_val - c.old_val))
        end
        
        if #changes > 50 then
            log_message(string.format("... and %d more changes", #changes - 50))
        end
        
        log_message("")
        log_message("=== INSTRUCTIONS ===")
        log_message("1. Look for addresses with small changes (+1, -1, +16, -16)")
        log_message("2. Move your character and run again")
        log_message("3. X/Y coordinates typically change by 16 pixels per step")
        log_message("4. Look for pairs of addresses that change together")
        
    else
        if next(previous_scan) == nil then
            log_message("FIRST SCAN COMPLETE")
            log_message("Now move your character and run this script again!")
        else
            log_message("NO CHANGES DETECTED")
            log_message("Try moving your character and running again")
        end
    end
    
    log_message("")
    log_message("Total addresses scanned: " .. ewram_size)
    log_message("=============================")
    
    -- Store current scan for next comparison
    previous_scan = current_scan
end

-- Run the scan
simple_scan()