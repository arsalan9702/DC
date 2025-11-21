def print_vc(vc, processes):
    print("-------Current Vector clocks-------")
    for i in range(processes):
        print(f"    P[{i}]: {vc[i]}")

def main():
    processes = 3
    vc = [[0] * processes for _ in range(processes)]
    print_vc(vc, processes)

    print("1. Internal event at 1")
    vc[0][0] += 1
    print_vc(vc, processes)

    print("2. Po sends message to P1")
    vc[0][0] += 1
    message_vc = vc[0]
    print(f"Message from P0 carries vector: {message_vc}")


    print(f"P1 receives message from P0")
    for i in range(processes):
        vc[1][i] = max(vc[1][i], message_vc[i])
    vc[1][1] += 1
    print_vc(vc, processes)

if __name__ == "__main__":
    main()