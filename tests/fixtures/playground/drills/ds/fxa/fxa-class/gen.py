def gen(rng, size):
    ops, args = ["KeyCounter"], [[]]
    for _ in range(max(0, size - 1)):      # len(ops) == max(1, size) <= 2000
        ops.append(rng.choice(["add", "add", "get", "discard"]))
        args.append([rng.choice("abcde")])
    return {"ops": ops, "args": args}
