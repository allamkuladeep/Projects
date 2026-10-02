CAP = 100000


def _build(rng, n, depth, cap):
    out, dl, used = [], 0, 0
    while used < n and dl < cap:
        room = cap - dl
        if depth < 4 and n - used >= 4 and rng.random() < 0.35:
            k = rng.randint(1, 9)
            if room // k < 1:
                k = 1
            inner_n = rng.randint(1, max(1, (n - used - 3) // 2))
            enc, il = _build(rng, inner_n, depth + 1, room // k)
            piece = f"{k}[{enc}]"
            out.append(piece)
            used += len(piece)
            dl += k * il
        else:
            r = min(rng.randint(1, 3), room)
            out.append("".join(rng.choice("abcxyz") for _ in range(r)))
            used += r
            dl += r
    return "".join(out), dl


def gen(rng, size):
    s, _ = _build(rng, size, 0, CAP)
    return {"s": s}
