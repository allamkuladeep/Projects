def gen(rng, size):
    ops, args = ["DoublyLinkedList"], [[]]
    kmax = max(4, size // 2)
    for _ in range(max(0, size - 1)):
        r = rng.random()
        k = rng.randint(0, kmax)
        if r < 0.27:
            ops.append("insert_head"); args.append([k])
        elif r < 0.54:
            ops.append("insert_tail"); args.append([k])
        elif r < 0.84:
            ops.append("delete"); args.append([k])
        elif r < 0.96:
            ops.append("size"); args.append([])
        elif r < 0.98:
            ops.append("to_list"); args.append([])
        else:
            ops.append("to_list_reverse"); args.append([])
    return {"ops": ops, "args": args}
