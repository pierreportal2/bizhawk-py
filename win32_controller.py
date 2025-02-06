import ctypes
import ctypes.wintypes
import time
import json
import os

# Windows API constants
WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101
VK_UP = 0x26
VK_DOWN = 0x28
VK_LEFT = 0x25
VK_RIGHT = 0x27
VK_Z = 0x5A
VK_X = 0x58

class Win32Controller:
    """Control BizHawk using Windows API directly"""
    
    def __init__(self):
        self.user32 = ctypes.windll.user32
        self.bizhawk_hwnd = None
        self.find_bizhawk_window()
        
        # Key mappings
        self.keys = {
            'up': VK_UP,
            'down': VK_DOWN,
            'left': VK_LEFT,
            'right': VK_RIGHT,
            'a': VK_Z,
            'b': VK_X
        }
    
    def find_bizhawk_window(self):
        """Find BizHawk window handle"""
        def enum_windows_callback(hwnd, windows):
            if self.user32.IsWindowVisible(hwnd):
                length = self.user32.GetWindowTextLengthW(hwnd)
                if length > 0:
                    buffer = ctypes.create_unicode_buffer(length + 1)
                    self.user32.GetWindowTextW(hwnd, buffer, length + 1)
                    title = buffer.value
                    if 'bizhawk' in title.lower() or 'pokemon' in title.lower():
                        windows.append((hwnd, title))
            return True
        
        windows = []
        WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.wintypes.BOOL, ctypes.wintypes.HWND, ctypes.wintypes.LPARAM)
        self.user32.EnumWindows(WNDENUMPROC(enum_windows_callback), ctypes.cast(ctypes.pointer(ctypes.py_object(windows)), ctypes.wintypes.LPARAM))
        
        if windows:
            self.bizhawk_hwnd = windows[0][0]
            print(f"Found BizHawk: {windows[0][1]}")
            return True
        else:
            print("BizHawk window not found!")
            return False
    
    def send_key(self, vk_code, duration=0.1):
        """Send key directly to BizHawk window"""
        if not self.bizhawk_hwnd:
            print("No BizHawk window!")
            return False
        
        # Send key down
        self.user32.PostMessageW(self.bizhawk_hwnd, WM_KEYDOWN, vk_code, 0)
        time.sleep(duration)
        # Send key up
        self.user32.PostMessageW(self.bizhawk_hwnd, WM_KEYUP, vk_code, 0)
        
        return True
    
    def press_key(self, key, duration=0.1):
        """Press a game key"""
        if key in self.keys:
            vk_code = self.keys[key]
            self.send_key(vk_code, duration)
            print(f"Sent: {key}")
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
        """Test movement"""
        print("Testing Win32 API control...")
        
        start_x, start_y = self.get_position()
        if start_x is None:
            print("Can't read position!")
            return False
        
        print(f"Starting position: X={start_x}, Y={start_y}")
        
        # Try moving
        print("Moving right...")
        self.move('right', 3)
        time.sleep(1)
        
        new_x, new_y = self.get_position()
        if new_x != start_x or new_y != start_y:
            print(f"✅ SUCCESS! Position: X={new_x}, Y={new_y}")
            return True
        else:
            print("❌ No movement detected")
            return False

if __name__ == "__main__":
    controller = Win32Controller()
    
    if controller.bizhawk_hwnd:
        controller.test_movement()
    else:
        print("Please open BizHawk first!")