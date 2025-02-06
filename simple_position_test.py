import json
import time
import os

def test_position():
    print("Testing Pokemon position...")
    
    while True:
        try:
            if os.path.exists("position.json"):
                with open("position.json", "r") as f:
                    data = json.load(f)
                
                print(f"X: {data['x']}, Y: {data['y']}")
            else:
                print("Waiting for position.json...")
            
            time.sleep(0.1)
            
        except KeyboardInterrupt:
            print("\nStopped.")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(1)

if __name__ == "__main__":
    test_position()