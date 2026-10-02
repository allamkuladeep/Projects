def gen(rng, size):
    ops, args = ["DoublyLinkedList"], [[]]
    kmax = max(4, size // 2)
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.3:
            ops.append("insert_tail"); args.append([rng.randint(0, kmax)])
        elif r < 0.55:
            ops.append("insert_before"); args.append([rng.randint(0, kmax), rng.randint(0, kmax)])
        elif r < 0.75:
            ops.append("move_to_back"); args.append([rng.randint(0, kmax)])
        elif r < 0.92:
            ops.append("pop_front"); args.append([])
        elif r < 0.96:
            ops.append("to_list"); args.append([])
        else:
            ops.append("to_list_reverse"); args.append([])
    return {"ops": ops, "args": args}
