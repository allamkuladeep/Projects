def gen(rng, size):
    k = rng.randint(2, 8)
    codes = ["JFK"]
    while len(codes) < k:
        c = "".join(rng.choice("ABCDLMSX") for _ in range(3))
        if c not in codes:
            codes.append(c)
    cur, tickets = "JFK", []
    for _ in range(max(1, size)):
        nxt = rng.choice([c for c in codes if c != cur])
        tickets.append([cur, nxt])
        cur = nxt
    rng.shuffle(tickets)
    return {"tickets": tickets}
