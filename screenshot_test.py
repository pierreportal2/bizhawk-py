import pyautogui
import pygetwindow as gw
import time
import json
import os

class GameScreenshot:
    """Capture Pokemon game screenshots"""
    
    def __init__(self):
        self.bizhawk_window = None
        self.find_bizhawk_window()
    
    def find_bizhawk_window(self):
        """Find BizHawk window"""
        windows = gw.getAllWindows()
        
        print("Available windows:")
        for window in windows:
            if window.title.strip():
                try:
                    print(f"  - {window.title}")
                except UnicodeEncodeError:
                    print(f"  - {window.title.encode('ascii', 'replace').decode('ascii')}")
        
        for window in windows:
            # Look specifically for BizHawk
            if ('bizhawk' in window.title.lower() and 
                'chrome' not in window.title.lower() and
                'browser' not in window.title.lower()):
                self.bizhawk_window = window
                print(f"Found BizHawk: {window.title}")
                return True
        
        print("BizHawk window not found!")
        print("Make sure BizHawk is open (not just a browser tab about Pokemon)")
        return False
    
    def take_screenshot(self, filename="game_screenshot.png"):
        """Take screenshot of BizHawk window"""
        if not self.bizhawk_window:
            print("No BizHawk window!")
            return None
        
        try:
            # Get window position and size
            left = self.bizhawk_window.left
            top = self.bizhawk_window.top
            width = self.bizhawk_window.width
            height = self.bizhawk_window.height
            
            # Take screenshot of the window area
            screenshot = pyautogui.screenshot(region=(left, top, width, height))
            screenshot.save(filename)
            print(f"Screenshot saved: {filename}")
            return filename
        except Exception as e:
            print(f"Screenshot failed: {e}")
            return None
    
    def get_game_status(self):
        """Get position data"""
        try:
            if os.path.exists("game_status.json"):
                with open("game_status.json", "r") as f:
                    return json.load(f)
        except:
            pass
        return None
    
    def capture_game_state(self):
        """Capture both screenshot and position data"""
        screenshot_file = self.take_screenshot()
        status = self.get_game_status()
        
        return {
            "screenshot": screenshot_file,
            "position": status,
            "timestamp": time.time()
        }

def test_screenshots():
    """Test screenshot system"""
    capturer = GameScreenshot()
    
    if not capturer.bizhawk_window:
        print("Please open BizHawk first!")
        return
    
    print("Testing screenshot capture...")
    
    # Take a few screenshots
    for i in range(3):
        print(f"Taking screenshot {i+1}...")
        game_state = capturer.capture_game_state()
        
        if game_state["screenshot"]:
            print(f"✅ Screenshot: {game_state['screenshot']}")
            if game_state["position"]:
                pos = game_state["position"]
                print(f"✅ Position: X={pos['x']}, Y={pos['y']}")
            else:
                print("❌ No position data")
        else:
            print("❌ Screenshot failed")
        
        time.sleep(2)

if __name__ == "__main__":
    test_screenshots()