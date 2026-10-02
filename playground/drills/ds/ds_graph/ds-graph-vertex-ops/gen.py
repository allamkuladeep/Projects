def gen(rng, size):
    labels = sorted(set(rng.randint(-1000, 1000) for _ in range(rng.randint(2, 30))))
    ops, args = ["Graph"], [[]]
    for _ in range(size):
        r = rng.random()
        if r < 0.15:
            ops.append("add_vertex")
            args.append([rng.choice(labels)])
        elif r < 0.22:
            ops.append("remove_vertex")
            args.append([rng.choice(labels)])
        elif r < 0.5:
            ops.append("add_edge")
            args.append([rng.choice(labels), rng.choice(labels)])
        elif r < 0.6:
            ops.append("remove_edge")
            args.append([rng.choice(labels), rng.choice(labels)])
        elif r < 0.85:
            ops.append(rng.choice(["neighbors", "degree"]))
            args.append([rng.choice(labels)])
        else:
            ops.append(rng.choice(["vertex_count", "edge_count"]))
            args.append([])
    return {"ops": ops, "args": args}
