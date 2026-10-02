def gen(rng, size):
    pattern = rng.choice(("random", "random", "small", "increasing", "decreasing", "zigzag"))
    hi = 30 if pattern == "small" else 10**6
    up = rng.randint(-10**5, 0)
    down = rng.randint(0, 10**5)
    lo_z, hi_z = rng.randint(-10**5, 0), rng.randint(0, 10**5)
    inserted = []
    ops, args = ["AVLTree"], [[]]
    for i in range(max(0, size - 1)):
        if i == size - 2:
            ops.append("tree")
            args.append([])
            break
        r = rng.random()
        if r < 0.7:
            if pattern == "increasing":
                up += rng.randint(1, 3)
                key = up
            elif pattern == "decreasing":
                down -= rng.randint(1, 3)
                key = down
            elif pattern == "zigzag":
                if len(inserted) % 2:
                    lo_z += rng.randint(1, 3)
                    key = lo_z
                else:
                    hi_z -= rng.randint(1, 3)
                    key = hi_z
            elif inserted and rng.random() < 0.1:
                key = rng.choice(inserted)          # duplicate
            else:
                key = rng.randint(-hi, hi)
            inserted.append(key)
            ops.append("insert")
            args.append([key])
        elif r < 0.88:
            key = rng.choice(inserted) if inserted and rng.random() < 0.5 else rng.randint(-hi, hi)
            ops.append("contains")
            args.append([key])
        elif r < 0.97:
            ops.append("height")
            args.append([])
        else:
            ops.append("tree")
            args.append([])
    return {"ops": ops, "args": args}
