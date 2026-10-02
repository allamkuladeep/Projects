def gen(rng, size):
    k = rng.randint(0, 20)
    total = min(1000, max(0, size // 2))
    vectors = [[] for _ in range(k)]
    for _ in range(total if k else 0):
        vectors[rng.randrange(k)].append(rng.randint(-1000, 1000))
    ops, args = ["CyclicIterator"], [[vectors]]
    for _ in range(size - 1):
        ops.append(rng.choice(["next", "next", "next", "has_next"]))
        args.append([])
    return {"ops": ops, "args": args}
