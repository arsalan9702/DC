import time

class Replica:
    def __init__(self, name):
        self.name = name
        self.store = {}

    def put(self, key, value):
        self.store[key] = value
        print(f"[{self.name}] PUT key='{key}', value='{value}'")

    def sync_with(self, other_replica):
        self.store.update(other_replica.store)
        print(f"[{self.name}] Synced data from {other_replica.name}")

    def print_store(self):
        print(f"Store at {self.name}: {self.store}")

r1, r2, r3 = Replica("Replica-1"), Replica("Replica-2"), Replica("Replica-3")
replicas = [r1, r2, r3]

print("Write x=10 only in 1")
r1.put("x", 10)

print("Inconsistent: ")
for r in replicas:
    r.print_store()

time.sleep(2)

r2.sync_with(r1)
r3.sync_with(r1)

print("Consistent: ")
for r in replicas:
    r.print_store()