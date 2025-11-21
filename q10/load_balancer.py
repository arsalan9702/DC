class RoundRobinLoadBalancer:
    def __init__(self, server_list):
        self.servers = server_list
        self.pointer =0 

    def get_next_server(self):
        if not self.servers:
            return None
        
        server = self.servers[self.pointer]

        self.pointer = (self.pointer + 1)%len(self.servers)

        return server
    
def main():
    servers = ["Server-A", "Server-B", "Server-C"]

    lb = RoundRobinLoadBalancer(servers)

    print(f"Load Balancer initialized with servers: {servers}")

    for i in range(10):
        selected_server = lb.get_next_server()
        print(f"Request {i} dispatched to server {selected_server}")

if __name__ == "__main__":
    main()

        