def gen(rng, size):
    ops, args = ["DoublyLinkedList"], [[]]
    kmax = max(4, size)
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.3:
            ops.append("insert_tail"); args.append([rng.randint(0, kmax)])
        elif r < 0.6:
            ops.append("insert_after"); args.append([rng.randint(0, kmax), rng.randint(0, kmax)])
        elif r < 0.92:
            ops.append("move_to_front"); args.append([rng.randint(0, kmax)])
        elif r < 0.96:
            ops.append("to_list"); args.append([])
        else:
            ops.append("to_list_reverse"); args.append([])
    return {"ops": ops, "args": args}
