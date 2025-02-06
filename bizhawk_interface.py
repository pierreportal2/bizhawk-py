import socket
import json
import time
from typing import Dict, Any, Optional

class BizHawkInterface:
    """Interface for communicating with BizHawk emulator via Lua socket"""
    
    def __init__(self, host='localhost', port=12345):
        self.host = host
        self.port = port
        self.socket = None
        
    def connect(self):
        """Connect to BizHawk Lua socket"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.connect((self.host, self.port))
            print(f"Connected to BizHawk at {self.host}:{self.port}")
            return True
        except Exception as e:
            print(f"Failed to connect to BizHawk: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from BizHawk"""
        if self.socket:
            self.socket.close()
            self.socket = None
    
    def send_command(self, command: str) -> Optional[str]:
        """Send a command to BizHawk and get response"""
        if not self.socket:
            return None
            
        try:
            self.socket.send((command + '\n').encode())
            response = self.socket.recv(4096).decode().strip()
            return response
        except Exception as e:
            print(f"Error sending command: {e}")
            return None
    
    def read_memory(self, address: int) -> Optional[int]:
        """Read a byte from memory"""
        command = f"memory.readbyte({hex(address)})"
        response = self.send_command(command)
        try:
            return int(response)
        except:
            return None
    
    def get_game_data(self) -> Dict[str, Any]:
        """Get comprehensive Pokemon game data"""
        # This would be called after running the Lua script
        # For now, return mock data structure
        return {
            "player": {
                "x": self.read_memory(0xD362) or 0,
                "y": self.read_memory(0xD361) or 0,
                "map_id": self.read_memory(0xD35E) or 0
            },
            "party": [],  # Would be populated by Lua script
            "game_state": self.read_memory(0xD057) or 0
        }

# Alternative: File-based communication
class BizHawkFileInterface:
    """Interface using file I/O for BizHawk communication"""
    
    def __init__(self, data_file='pokemon_data.json'):
        self.data_file = data_file
    
    def get_game_data(self) -> Optional[Dict[str, Any]]:
        """Read game data from file written by Lua script"""
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error reading game data: {e}")
            return None

if __name__ == "__main__":
    # Test the interface
    interface = BizHawkInterface()
    if interface.connect():
        while True:
            data = interface.get_game_data()
            print(f"Player position: ({data['player']['x']}, {data['player']['y']})")
            print(f"Map ID: {data['player']['map_id']}")
            time.sleep(1)
    else:
        print("Using file interface instead...")
        file_interface = BizHawkFileInterface()
        while True:
            data = file_interface.get_game_data()
            if data:
                print(f"Game data: {data}")
            time.sleep(1)