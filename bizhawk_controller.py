import pyautogui
import pygetwindow as gw
import time
import json
import os

class BizHawkController:
    """Controls Pokemon via BizHawk window"""
    
    def __init__(self):
        self.bizhawk_window = None
        self.find_bizhawk_window()
        
        # Game controls mapping
        self.controls = {
            'up': 'up',
            'down': 'down', 
            'left': 'left',
            'right': 'right',
            'a': 'z',
            'b': 'x',
            'start': 'enter',
            'select': 'shift'
        }
        
        pyautogui.PAUSE = 0.05
        pyautogui.FAILSAFE = True
    
    def find_bizhawk_window(self):
        """Find BizHawk window"""
        windows = gw.getAllWindows()
        for window in windows:
            if 'bizhawk' in window.title.lower() or 'pokemon' in window.title.lower():
                self.bizhawk_window = window
                print(f"Found BizHawk window: {window.title}")
                return True
        
        print("BizHawk window not found!")
        print("Available windows:")
        for window in windows:
            if window.title.strip():
                print(f"  - {window.title}")
        return False
    
    def focus_bizhawk(self):
        """Focus the BizHawk window"""
        if self.bizhawk_window:
            try:
                self.bizhawk_window.activate()
                time.sleep(0.1)
                return True
            except:
                print("Failed to focus BizHawk window")
        return False
    
    def press_key(self, key, duration=0.1):
        """Press a key in BizHawk"""
        if not self.focus_bizhawk():
            print("Can't focus BizHawk!")
            return False
            
        if key in self.controls:
            actual_key = self.controls[key]
            pyautogui.keyDown(actual_key)
            time.sleep(duration)
            pyautogui.keyUp(actual_key)
            print(f"Pressed: {key} ({actual_key}) in BizHawk")
            return True
        else:
            print(f"Unknown key: {key}")
            return False
    
    def move(self, direction, steps=1):
        """Move character"""
        for _ in range(steps):
            self.press_key(direction, 0.15)
            time.sleep(0.1)
    
    def get_position(self):
        """Read position"""
        try:
            if os.path.exists("position.json"):
                with open("position.json", "r") as f:
                    data = json.load(f)
                return data['x'], data['y']
        except:
            pass
        return None, None
    
    def test_movement(self):
        """Test if movement works"""
        print("Testing BizHawk control...")
        
        if not self.bizhawk_window:
            print("No BizHawk window found!")
            return False
        
        # Get starting position
        start_x, start_y = self.get_position()
        if start_x is None:
            print("Can't read position! Make sure Lua script is running.")
            return False
        
        print(f"Starting position: X={start_x}, Y={start_y}")
        
        # Try moving right
        print("Moving right...")
        self.move('right', 3)
        time.sleep(1)
        
        # Check if position changed
        new_x, new_y = self.get_position()
        if new_x != start_x or new_y != start_y:
            print(f"✅ SUCCESS! Position changed to X={new_x}, Y={new_y}")
            
            # Move back
            print("Moving back...")
            self.move('left', 3)
            return True
        else:
            print("❌ Position didn't change")
            return False

if __name__ == "__main__":
    controller = BizHawkController()
    
    if controller.bizhawk_window:
        controller.test_movement()
        
        # Position monitoring
        print("\nPosition monitoring (Ctrl+C to stop):")
        try:
            while True:
                x, y = controller.get_position()
                if x is not None:
                    print(f"Position: X={x}, Y={y}")
                time.sleep(1)
        except KeyboardInterrupt:
            print("Stopped.")
    else:
        print("Please open BizHawk with Pokemon Emerald first!")