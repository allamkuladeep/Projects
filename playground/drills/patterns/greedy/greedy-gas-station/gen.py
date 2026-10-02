def gen(rng, size):
    n = max(1, size)
    gas = [rng.randint(0, 100) for _ in range(n)]
    cost = [rng.randint(0, 100) for _ in range(n)]
    if rng.random() < 0.6:
        # make the circuit feasible: move the deficit into stations that have room
        deficit = sum(cost) - sum(gas)
        while deficit > 0:
            i = rng.randrange(n)
            add = min(deficit, 100 - gas[i])
            gas[i] += add
            deficit -= add
            if add == 0:
                j = rng.randrange(n)
                take = min(deficit, cost[j])
                cost[j] -= take
                deficit -= take
    return {"gas": gas, "cost": cost}
