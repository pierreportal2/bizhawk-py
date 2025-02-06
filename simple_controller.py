import pyautogui
import time
import json
import os

def get_position():
    """Read position"""
    try:
        if os.path.exists("position.json"):
            with open("position.json", "r") as f:
                data = json.load(f)
            return data['x'], data['y']
    except:
        pass
    return None, None

def test_single_key():
    """Test one arrow key press"""
    print("Make sure BizHawk is focused!")
    print("Testing single RIGHT arrow key in 3 seconds...")
    
    for i in range(3, 0, -1):
        print(f"{i}...")
        time.sleep(1)
    
    # Get starting position
    start_x, start_y = get_position()
    print(f"Starting position: X={start_x}, Y={start_y}")
    
    # Press right arrow with longer duration
    print("Pressing RIGHT arrow...")
    pyautogui.keyDown('right')
    time.sleep(0.3)  # Hold for longer
    pyautogui.keyUp('right')
    
    # Wait and check
    time.sleep(0.5)
    end_x, end_y = get_position()
    print(f"Ending position: X={end_x}, Y={end_y}")
    
    if end_x != start_x or end_y != start_y:
        print("✅ IT WORKED!")
        return True
    else:
        print("❌ Didn't work")
        return False

def manual_movement_test():
    """Interactive test"""
    print("Interactive movement test")
    print("Make sure BizHawk is focused!")
    print("Commands: w/a/s/d for movement, q to quit")
    
    while True:
        cmd = input("Enter command: ").lower().strip()
        
        if cmd == 'q':
            break
        elif cmd == 'w':
            pyautogui.press('up')
            print("Sent UP")
        elif cmd == 's':
            pyautogui.press('down')
            print("Sent DOWN")
        elif cmd == 'a':
            pyautogui.press('left')
            print("Sent LEFT")
        elif cmd == 'd':
            pyautogui.press('right')
            print("Sent RIGHT")
        else:
            print("Unknown command")
        
        # Show position
        x, y = get_position()
        if x is not None:
            print(f"Position: X={x}, Y={y}")

if __name__ == "__main__":
    # First try single key test
    if test_single_key():
        # If that works, try interactive test
        manual_movement_test()
    else:
        print("Single key test failed. Try the interactive test anyway:")
        manual_movement_test()