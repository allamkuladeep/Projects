def gen(rng, size):
    ops, args = ["SinglyLinkedList"], [[]]
    n = 0
    hi = rng.choice([3, 10, 10**9])
    for _ in range(max(0, size - 1)):
        r = rng.random()
        x = rng.randint(-hi, hi)
        if r < 0.15:
            ops.append("insert_head"); args.append([x]); n += 1
        elif r < 0.3:
            ops.append("insert_tail"); args.append([x]); n += 1
        elif r < 0.45:
            i = rng.randint(-1, n + 1)
            ops.append("insert_at"); args.append([i, x])
            if 0 <= i <= n:
                n += 1
        elif r < 0.57:
            ops.append("delete_value"); args.append([x])
            n = max(0, n - 1)              # an estimate only; used to keep indices near range
        elif r < 0.69:
            i = rng.randint(-1, n)
            ops.append("delete_index"); args.append([i])
            if 0 <= i < n:
                n -= 1
        elif r < 0.86:
            ops.append("search"); args.append([x])
        elif r < 0.94:
            ops.append("size"); args.append([])
        else:
            ops.append("to_list"); args.append([])
    return {"ops": ops, "args": args}
