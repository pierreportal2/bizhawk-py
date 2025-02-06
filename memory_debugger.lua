-- Memory Debugger for Pokemon Emerald
-- Shows actual memory contents to help find the right addresses

local log_file = "memory_debug.log"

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
        file:write("Pokemon Emerald Memory Debug Log\n")
        file:write("===============================\n\n")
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

-- Sample memory at regular intervals to see what's changing
local function sample_memory_regions()
    log_message("=== Memory Sample ===")
    
    -- Sample different memory regions
    local regions = {
        {start = 0x02000000, size = 0x1000, name = "EWRAM Start"},
        {start = 0x02010000, size = 0x1000, name = "EWRAM Mid1"},
        {start = 0x02020000, size = 0x1000, name = "EWRAM Mid2"},
        {start = 0x02030000, size = 0x1000, name = "EWRAM End"},
    }
    
    for _, region in ipairs(regions) do
        log_message(string.format("--- %s (0x%08X) ---", region.name, region.start))
        
        -- Sample first 32 bytes of each region
        local sample = ""
        for i = 0, 31 do
            local byte = safe_read_byte(region.start + i, "EWRAM")
            if byte then
                sample = sample .. string.format("%02X ", byte)
            else
                sample = sample .. "?? "
            end
            if (i + 1) % 16 == 0 then
                log_message("  " .. sample)
                sample = ""
            end
        end
        if sample ~= "" then
            log_message("  " .. sample)
        end
        
        -- Look for non-zero patterns
        local non_zero_count = 0
        local interesting_values = {}
        
        for i = 0, region.size - 1, 4 do
            local value = safe_read_u16(region.start + i, "EWRAM")
            if value and value > 0 then
                non_zero_count = non_zero_count + 1
                if #interesting_values < 10 and value < 1000 then
                    table.insert(interesting_values, {
                        addr = region.start + i,
                        value = value
                    })
                end
            end
        end
        
        log_message(string.format("  Non-zero 16-bit values: %d", non_zero_count))
        if #interesting_values > 0 then
            log_message("  Interesting values (< 1000):")
            for _, item in ipairs(interesting_values) do
                log_message(string.format("    0x%08X = %d", item.addr, item.value))
            end
        end
        log_message("")
    end
end

-- Look for specific patterns that might be Pokemon data
local function look_for_pokemon_patterns()
    log_message("=== Looking for Pokemon-like patterns ===")
    
    local ewram_start = 0x02000000
    local ewram_size = memory.getmemorydomainsize("EWRAM")
    
    -- Look for values in Pokemon species range (1-386)
    local species_candidates = {}
    for addr = ewram_start, ewram_start + ewram_size - 2, 2 do
        local value = safe_read_u16(addr, "EWRAM")
        if value and value >= 1 and value <= 386 then
            table.insert(species_candidates, {addr = addr, species = value})
            if #species_candidates > 20 then break end -- Limit output
        end
    end
    
    log_message(string.format("Found %d potential Pokemon species values:", #species_candidates))
    for _, candidate in ipairs(species_candidates) do
        log_message(string.format("  0x%08X = %d", candidate.addr, candidate.species))
    end
    
    -- Look for level-like values (1-100)
    local level_candidates = {}
    for addr = ewram_start, ewram_start + ewram_size - 1, 1 do
        local value = safe_read_byte(addr, "EWRAM")
        if value and value >= 1 and value <= 100 then
            table.insert(level_candidates, {addr = addr, level = value})
            if #level_candidates > 20 then break end -- Limit output
        end
    end
    
    log_message(string.format("Found %d potential level values:", #level_candidates))
    for i = 1, math.min(10, #level_candidates) do
        local candidate = level_candidates[i]
        log_message(string.format("  0x%08X = %d", candidate.addr, candidate.level))
    end
    
    log_message("========================================")
end

-- Main function
clear_log()
log_message("Starting memory debug session...")
log_message("Make sure you're in-game with Pokemon in your party!")
log_message("")

sample_memory_regions()
look_for_pokemon_patterns()

log_message("Debug complete. Check the log file for results.")
log_message("If in-game, try walking around and running this again.")