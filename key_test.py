import pyautogui
import time
import json
import os

def get_position():
    """Read current position"""
    try:
        if os.path.exists("position.json"):
            with open("position.json", "r") as f:
                data = json.load(f)
            return data['x'], data['y']
    except:
        pass
    return None, None

def test_key(key_name, key_code):
    """Test a specific key and see if position changes"""
    print(f"Testing {key_name} ({key_code})...")
    
    # Get starting position
    start_x, start_y = get_position()
    if start_x is None:
        print("Can't read position!")
        return
    
    print(f"Starting position: X={start_x}, Y={start_y}")
    
    # Press the key
    pyautogui.keyDown(key_code)
    time.sleep(0.2)
    pyautogui.keyUp(key_code)
    
    # Wait a bit and check position
    time.sleep(0.5)
    end_x, end_y = get_position()
    
    if end_x != start_x or end_y != start_y:
        print(f"✅ {key_name} WORKS! Position changed to X={end_x}, Y={end_y}")
        return True
    else:
        print(f"❌ {key_name} didn't work")
        return False

def main():
    print("Key Test for Pokemon Emerald")
    print("Make sure BizHawk is the active window!")
    time.sleep(3)
    
    # Test different possible keys
    keys_to_test = [
        ("Arrow Up", "up"),
        ("Arrow Down", "down"), 
        ("Arrow Left", "left"),
        ("Arrow Right", "right"),
        ("W", "w"),
        ("A", "a"),
        ("S", "s"),
        ("D", "d"),
        ("I", "i"),
        ("J", "j"),
        ("K", "k"),
        ("L", "l"),
        ("Numpad 8", "num8"),
        ("Numpad 4", "num4"),
        ("Numpad 6", "num6"),
        ("Numpad 2", "num2")
    ]
    
    working_keys = []
    
    for key_name, key_code in keys_to_test:
        if test_key(key_name, key_code):
            working_keys.append((key_name, key_code))
        time.sleep(1)  # Wait between tests
    
    print("\n=== RESULTS ===")
    if working_keys:
        print("Working keys found:")
        for key_name, key_code in working_keys:
            print(f"  {key_name}: {key_code}")
    else:
        print("No working keys found!")
        print("Check that:")
        print("1. BizHawk is the active window")
        print("2. Pokemon game is running")
        print("3. Character can move manually")

if __name__ == "__main__":
    main()