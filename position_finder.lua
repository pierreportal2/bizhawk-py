-- Player Position Finder for Pokemon Emerald
-- Focuses only on finding player X/Y coordinates

local log_file = "position_finder.log"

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
        file:write("Pokemon Emerald Position Finder Log\n")
        file:write("==================================\n\n")
        file:close()
    end
end

function safe_read_byte(address, domain)
    domain = domain or "EWRAM"
    local success, result = pcall(function()
        return memory.readbyte(address, domain)
    end)
    return success and result or nil
end

function safe_read_u16(address, domain)
    domain = domain or "EWRAM"
    local success, result = pcall(function()
        return memory.read_u16_le(address, domain)
    end)
    return success and result or nil
end

-- Store previous values to detect changes
local previous_scan = {}

local function find_position_candidates()
    clear_log()
    log_message("=== Player Position Finder ===")
    log_message("Looking for values that could be player coordinates...")
    log_message("(Move your character and run this script again to see what changes)")
    log_message("")
    
    local ewram_start = 0x02000000
    local ewram_size = memory.getmemorydomainsize("EWRAM")
    local current_scan = {}
    
    -- Look for reasonable coordinate values (typically 0-255 for positions)
    local byte_candidates = {}
    local word_candidates = {}
    
    -- Scan for byte values (8-bit coordinates)
    for addr = ewram_start, ewram_start + ewram_size - 1, 1 do
        local value = safe_read_byte(addr, "EWRAM")
        if value and value >= 0 and value <= 255 then
            current_scan[addr] = {value = value, type = "byte"}
            
            -- If we have a previous scan, check for changes
            if previous_scan[addr] then
                if previous_scan[addr].value ~= value then
                    table.insert(byte_candidates, {
                        addr = addr,
                        old_val = previous_scan[addr].value,
                        new_val = value,
                        type = "byte"
                    })
                end
            end
        end
    end
    
    -- Scan for 16-bit values (word coordinates)
    for addr = ewram_start, ewram_start + ewram_size - 2, 2 do
        local value = safe_read_u16(addr, "EWRAM")
        if value and value >= 0 and value <= 1000 then -- Reasonable coordinate range
            current_scan[addr] = {value = value, type = "word"}
            
            -- If we have a previous scan, check for changes
            if previous_scan[addr] then
                if previous_scan[addr].value ~= value then
                    table.insert(word_candidates, {
                        addr = addr,
                        old_val = previous_scan[addr].value,
                        new_val = value,
                        type = "word"
                    })
                end
            end
        end
    end
    
    -- Report results
    if #byte_candidates > 0 then
        log_message("=== BYTE VALUES THAT CHANGED ===")
        for i = 1, math.min(20, #byte_candidates) do
            local c = byte_candidates[i]
            log_message(string.format("0x%08X: %d -> %d (byte)", c.addr, c.old_val, c.new_val))
        end
        log_message(string.format("(showing first 20 of %d total)", #byte_candidates))
        log_message("")
    end
    
    if #word_candidates > 0 then
        log_message("=== WORD VALUES THAT CHANGED ===")
        for i = 1, math.min(20, #word_candidates) do
            local c = word_candidates[i]
            log_message(string.format("0x%08X: %d -> %d (16-bit)", c.addr, c.old_val, c.new_val))
        end
        log_message(string.format("(showing first 20 of %d total)", #word_candidates))
        log_message("")
    end
    
    if #byte_candidates == 0 and #word_candidates == 0 then
        if next(previous_scan) == nil then
            log_message("FIRST SCAN - No previous data to compare")
            log_message("Move your character and run this script again!")
        else
            log_message("NO CHANGES DETECTED")
            log_message("Try moving your character more and run again")
        end
    else
        log_message("=== INSTRUCTIONS ===")
        log_message("1. Move your character in different directions")
        log_message("2. Run this script again")
        log_message("3. Look for addresses that consistently change with movement")
        log_message("4. X and Y coordinates are usually stored near each other")
    end
    
    log_message("")
    log_message("Total memory addresses scanned: " .. (ewram_size))
    log_message("=====================================")
    
    -- Store current scan for next comparison
    previous_scan = current_scan
end

-- Run the position finder
find_position_candidates()