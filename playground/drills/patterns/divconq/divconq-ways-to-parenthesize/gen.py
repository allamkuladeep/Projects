def gen(rng, size):
    parts = [str(rng.randint(0, rng.choice([9, 99])))]
    for _ in range(size):
        parts.append(rng.choice("+-*"))
        parts.append(str(rng.randint(0, rng.choice([9, 99]))))
    return {"expression": "".join(parts)}
