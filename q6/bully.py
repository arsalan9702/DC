class Process:
    def __init__(self, pid):
        self.id = pid
        self.is_alive = True

def bully_election(processes, initiator_id):
    print(f"Election started by {initiator_id}")

    initiator = next(p for p in processes if p.id == initiator_id)
    higher_processes = [p for p in processes if p.id>initiator.id and p.is_alive]

    if not higher_processes:
        print(f"Process {initiator.id} has the highest ID")
        print(f"New Leader is {initiator.id}")
        return initiator.id
    
    for p in higher_processes:
        print(f"Process {initiator.id} sends election message to {p.id}")
        return bully_election(processes, p.id)
    

def main():
    num_processes = 5
    processes = [Process(i) for i in range(1, num_processes+1)]

    current_leader = max([p.id for p in processes if p.is_alive])
    print(f"Initial state: {current_leader}")
    print(f"Initial leader: {current_leader}")

    processes[current_leader - 1].is_alive = False
    initiator_id = 2
    print(f"Process {initiator_id} detects failure")

    new_leader = bully_election(processes, initiator_id)
    print(f"New leader: {new_leader}")

if __name__ == "__main__":
    main()
        