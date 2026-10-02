def gen(rng, size):
    budget = [min(1000, max(0, size // 2))]
    def build(depth):
        out = []
        for _ in range(rng.randint(0, 4)):
            if budget[0] <= 0:
                break
            if depth < 6 and rng.random() < 0.35:
                out.append(build(depth + 1))
            else:
                out.append(rng.randint(-1000, 1000))
                budget[0] -= 1
        return out
    nested = []
    while budget[0] > 0 and len(nested) < 400:
        nested.append(build(1) if rng.random() < 0.6 else rng.randint(-1000, 1000))
        if not isinstance(nested[-1], list):
            budget[0] -= 1
    ops, args = ["NestedIterator"], [[nested]]
    for _ in range(size - 1):
        ops.append(rng.choice(["next", "next", "has_next"]))
        args.append([])
    return {"ops": ops, "args": args}
