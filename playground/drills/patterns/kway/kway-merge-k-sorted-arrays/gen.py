def gen(rng, size):
    if size == 0:
        return {"lists": rng.choice([[], [[]], [[], []]])}
    k = rng.randint(1, min(50, size))
    lists = [[] for _ in range(k)]
    hi = rng.choice([5, 10**4])
    for _ in range(size):
        lists[rng.randrange(k)].append(rng.randint(-hi, hi))
    for lst in lists:
        lst.sort()
    return {"lists": lists}
