def gen(rng, size):
    hi = rng.choice([20, 1000, 10**6])
    mono = rng.random() < 0.15          # increasing inserts build a chain
    nxt = rng.randint(-hi, 0)
    inserted = []
    ops, args = ["BST"], [[]]
    for i in range(max(0, size - 1)):
        if i == size - 2:
            ops.append("tree")
            args.append([])
            break
        r = rng.random()
        if r < 0.45:
            if mono:
                key = nxt
                nxt = min(hi, nxt + rng.randint(0, 2))
            elif inserted and rng.random() < 0.15:
                key = rng.choice(inserted)
            else:
                key = rng.randint(-hi, hi)
            inserted.append(key)
            ops.append("insert")
            args.append([key])
        elif r < 0.75:
            key = rng.choice(inserted) if inserted and rng.random() < 0.5 else rng.randint(-hi, hi)
            ops.append("search")
            args.append([key])
        elif r < 0.86:
            ops.append("min_key")
            args.append([])
        elif r < 0.97:
            ops.append("max_key")
            args.append([])
        else:
            ops.append("tree")
            args.append([])
    return {"ops": ops, "args": args}
