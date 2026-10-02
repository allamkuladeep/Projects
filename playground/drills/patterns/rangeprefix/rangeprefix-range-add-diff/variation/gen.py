def gen(rng, size):
    trips = []
    for _ in range(size):
        a = rng.randint(0, 999)
        trips.append([rng.randint(1, 100), a, rng.randint(a + 1, min(1000, a + rng.choice([5, 50, 1000])))])
    cap = rng.randint(1, max(1, min(10**5, 30 * size + 1)))
    return {"trips": trips, "capacity": cap}
