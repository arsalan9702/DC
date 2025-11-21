import threading
import string
import time
import random

class APIKeyManager():
    def __init__(self):
        self.keys = {}
        self.lock = threading.Lock()

        cleaner = threading.Thread(target=self._cleaner, daemon=True)
        cleaner.start()

    def _cleaner(self):
        while True:
            with self.lock:
                current_time = time.time()

                expired_keys = [k for k,v in self.keys.items() if v['expiry']<current_time]

                for key in expired_keys:
                    del self.keys[key]
                    print(f"[Cleaner] Expried and deleted key: {key}")
                
            time.sleep(5)

    def create_key(self):
        with self.lock:
            key = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
            expiry_time = time.time() + 300

            self.keys[key] = {'is_blocked': False, 'expiry_time': expiry_time}
            print(f"Server created new key: {key}")
            return key
    
    def get_available_key(self):
        with self.lock:
            for key, info in self.keys.items():
                if not info['is_blocked']:
                    info['is_blocked'] = True
                    print(f"[Server] Assigned and blocked key {key}")
                    return key
            print(f"[Server] No keys to assign")
            return None
        
    def keep_alive(self, key):
        with self.lock:
            if key in self.keys:
                self.keys[key]['expiry_time'] = time.time() + 300
                print(f"[Server] Keep-alive for key {key}")
            else:
                print(f"[Server] Key {key} not found")

manager = APIKeyManager()

k1 = manager.create_key()
k2 = manager.create_key()
time.sleep(1)

assigned_key = manager.get_available_key()
print(f"Client received key: {assigned_key}")
time.sleep(2)

print(manager.keys)
