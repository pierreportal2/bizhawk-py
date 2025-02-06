import pyautogui
import time
import json
import os

class PokemonController:
    """Controls Pokemon Emerald via keyboard inputs"""
    
    def __init__(self):
        # Game controls mapping - using arrow keys
        self.controls = {
            'up': 'up',       # Arrow keys
            'down': 'down', 
            'left': 'left',
            'right': 'right',
            'a': 'z',         # A button 
            'b': 'x',         # B button
            'start': 'enter',
            'select': 'shift'
        }
        
        # Set pyautogui settings
        pyautogui.PAUSE = 0.05  # Small delay between inputs
        pyautogui.FAILSAFE = True
    
    def press_key(self, key, duration=0.1):
        """Press a game key"""
        if key in self.controls:
            actual_key = self.controls[key]
            pyautogui.keyDown(actual_key)
            time.sleep(duration)
            pyautogui.keyUp(actual_key)
            print(f"Pressed: {key} ({actual_key})")
        else:
            print(f"Unknown key: {key}")
    
    def move(self, direction, steps=1):
        """Move character in specified direction"""
        for _ in range(steps):
            self.press_key(direction, 0.1)
            time.sleep(0.1)
    
    def get_position(self):
        """Read current position from JSON file"""
        try:
            if os.path.exists("position.json"):
                with open("position.json", "r") as f:
                    data = json.load(f)
                return data['x'], data['y']
        except:
            pass
        return None, None
    
    def test_controls(self):
        """Test all game controls"""
        print("Testing Pokemon controls...")
        print("Make sure BizHawk/Pokemon is the active window!")
        time.sleep(3)
        
        # Test movement
        print("Testing movement...")
        self.move('up', 2)
        time.sleep(0.5)
        self.move('right', 2) 
        time.sleep(0.5)
        self.move('down', 2)
        time.sleep(0.5)
        self.move('left', 2)
        
        # Test buttons
        print("Testing buttons...")
        self.press_key('a')
        time.sleep(0.5)
        self.press_key('b')
        
        print("Control test complete!")

if __name__ == "__main__":
    controller = PokemonController()
    
    # Test the controls
    controller.test_controls()
    
    # Show position monitoring
    print("\nPosition monitoring (Ctrl+C to stop):")
    try:
        while True:
            x, y = controller.get_position()
            if x is not None:
                print(f"Position: X={x}, Y={y}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopped.")