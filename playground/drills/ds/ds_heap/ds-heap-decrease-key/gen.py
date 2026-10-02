def gen(rng, size):
    key_hi = 3 * size + 5
    pri_hi = rng.choice([10, 1000, 10**6])
    present = {}                # key -> current priority
    order = []                  # keys currently present, for rng.choice in a stable order
    ops, args = ["IndexedMinHeap"], [[]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.4 or (r < 0.65 and not present):
            key = rng.randint(0, key_hi)
            while key in present:
                key = rng.randint(0, key_hi)
            p = rng.randint(-pri_hi, pri_hi)
            present[key] = p
            order.append(key)
            ops.append("push")
            args.append([key, p])
        elif r < 0.65:
            key = rng.choice(order)
            p = max(-10**6, present[key] - rng.randint(0, pri_hi))
            present[key] = p
            ops.append("decrease_key")
            args.append([key, p])
        elif r < 0.85:
            ops.append("pop")
            args.append([])
            if present:
                best = min(order, key=lambda k: (present[k], k))
                del present[best]
                order.remove(best)
        elif r < 0.93:
            ops.append("peek")
            args.append([])
        else:
            if order and rng.random() < 0.5:
                key = rng.choice(order)
            else:
                key = rng.randint(0, key_hi)
            ops.append("contains")
            args.append([key])
    return {"ops": ops, "args": args}
