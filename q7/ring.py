class Process:
    def __init__(self, pid):
        self.id = pid
        self.is_alive = True

def ring_election(processes, initiator_id):
    print(f"Election started by process {initiator_id}")

    ring = sorted([p for p in processes if p.is_alive], key=lambda p: p.id)
    initiator_index = next(i for i,p in enumerate(ring) if p.id==initiator_id)

    election_message = [initiator_index]

    current_index = (initiator_index + 1)%len(ring)
    while ring[current_index].id != initiator_id:
        current_process = ring[current_index]
        print(f"Message passed to {current_process.id}. Current list: {election_message}")
        election_message.append(current_process.id)
        current_index = (current_index + 1)%len(ring)

    new_leader_id = max(election_message)
    print(f"New leader is process {new_leader_id}")
    return new_leader_id

def main():
    num_processes = 5
    p_ids = [10, 20, 30, 40, 50] # Using non-sequential IDs
    processes = [Process(pid) for pid in p_ids]

    current_leader = max([p.id for p in processes])
    print(f"Initial leader: {current_leader}")

    next(p for p in processes if p.id == current_leader).is_alive = False

    initiator_id = 20
    print(f"\nProcess {initiator_id} detects leader failure and starts an election.")
    
    new_leader = ring_election(processes, initiator_id)
    print(f"\nFinal election result: New Leader is Process {new_leader}.")

if __name__ == "__main__":
    main()