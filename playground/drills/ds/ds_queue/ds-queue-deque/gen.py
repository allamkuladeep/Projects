def gen(rng, size):
    k = rng.choice([1, 2, 3, rng.randint(1, 100)])
    ops, args = ["CircularDeque"], [[k]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.4:
            ops.append(rng.choice(["insert_front", "insert_last"])); args.append([rng.randint(0, 1000)])
        elif r < 0.7:
            ops.append(rng.choice(["delete_front", "delete_last"])); args.append([])
        else:
            ops.append(rng.choice(["get_front", "get_rear", "is_empty", "is_full"])); args.append([])
    return {"ops": ops, "args": args}
