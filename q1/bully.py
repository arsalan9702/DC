import time

class Server:
    def __init__(self, server_id):
        self.id = server_id
        self.balance = 1000
        self.clock = 0
        self.is_alive = True
        self.is_leader = False

    def local_transaction(self, amount, transaction_type):
        self.clock += 1
        if transaction_type == "DEPOSIT":
            self.balance += amount
        elif transaction_type == "WITHDRAW":
            if self.balance >= amount:
                self.balance -= amount
            else:
                print(f"Transaction failed on server {self.id}: Insufficient funds")
        print(f"Server {self.id} (Clock: {self.clock}):  {transaction_type} of amount: {amount}. New balance: {self.balance}")

def bully_election(servers):
    active_servers = [s for s in servers if s.is_alive]
    if not active_servers:
        print("No server elected as leader")
        return None
    
    new_leader = max(active_servers, key=lambda s: s.id)
    for s in servers:
        s.is_leader = False
    new_leader.is_leader = True

    print(f"New leader: Server {new_leader.id}")
    return new_leader

def main():
    servers = [Server(i) for i in range(1,5)]

    leader = bully_election(servers)

    if leader:
        leader.local_transaction(100, "DEPOSIT")

    if leader:
        print(f"Leader Server {leader.id} crashed")
        leader.is_alive = False
        leader.is_leader = False

    time.sleep(1)
    new_leader = bully_election(servers)

    if new_leader:
        new_leader.local_transaction(300, "DEPOSIT")

if __name__ == "__main__":
    main()

    