import random

class Server:
    def __init__(self, server_id):
        self.id = server_id
        self.clock = 0

class DistributedLogger:
    def __init__(self, num_servers):
        self.servers = [Server(i) for i in range(num_servers)]
        self.central_log = []

    def local_event(self, server_id, message):
        server = self.servers[server_id]
        server.clock += 1
        log_entry = (server.clock, server_id, message)
        self.central_log.append(log_entry)
        print(f"Log on S{server_id}: (T = {server.clock}) '{message}'")

    def message_event(self, from_id, to_id, message):
        sender = self.servers[from_id]
        sender.clock += 1
        send_log = (sender.clock, from_id, f"Sent '{message}' to S{to_id}")
        self.central_log.append(send_log)
        print(f"Log on S{from_id}: (T = {sender.clock}) Sent message to {to_id}")


        receiver = self.servers[to_id]
        receiver.clock = max(sender.clock, receiver.clock) + 1
        receiver_log = (receiver.clock, to_id, f"Received '{message}' from S{from_id}")
        self.central_log.append(receiver_log)
        print(f"Log on S{to_id}: (T = {receiver.clock}) Received message from {from_id}")

    def show_merged_logs(self):
        self.central_log.sort()
        for clock, server_id, message in self.central_log:
            print(f"[Global T={clock}] [Server {server_id}]: {message}")

    
logger = DistributedLogger(num_servers=3)

logger.local_event(server_id=0, message="User logged in")
logger.local_event(server_id=1, message="File backup started")
logger.message_event(from_id=0, to_id=2, message="Login successful, initiate payment")
logger.local_event(server_id=1, message="File backup complete")
logger.message_event(from_id=2, to_id=1, message="Payment processed, confirm details")

logger.show_merged_logs()
        