import json
import time
import os

def test_ram_data():
    """Test reading Pokemon Emerald RAM data from JSON file"""
    json_file = "pokemon_emerald_data.json"
    
    print("Testing RAM extraction system...")
    print("Make sure BizHawk is running with the Lua script!")
    print("=" * 50)
    
    try:
        while True:
            if os.path.exists(json_file):
                with open(json_file, 'r') as f:
                    data = json.load(f)
                
                print(f"\n[{time.strftime('%H:%M:%S')}] Pokemon Emerald Data:")
                print(f"Player Position: ({data['player']['x']}, {data['player']['y']})")
                print(f"Map: Group {data['player']['map_group']}, Number {data['player']['map_num']}")
                print(f"Money: ${data['player']['money']:,}")
                print(f"Game State: {data['game_state']['main_state']}")
                print(f"Battle Type: {data['game_state']['battle_type']}")
                
                if data['party']:
                    print("\nPokemon Party:")
                    for i, pokemon in enumerate(data['party'], 1):
                        print(f"  {i}. {pokemon['name']} (Lv.{pokemon['level']}) - "
                              f"HP: {pokemon['hp_current']}/{pokemon['hp_max']} "
                              f"({pokemon['hp_percentage']}%)")
                else:
                    print("\nNo Pokemon party data available")
                    
            else:
                print(f"Waiting for {json_file}... (Make sure Lua script is running)")
            
            time.sleep(2)
            
    except KeyboardInterrupt:
        print("\n\nStopping RAM data test...")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_ram_data()