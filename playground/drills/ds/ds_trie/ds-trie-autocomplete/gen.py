def _word(rng, alpha, max_len):
    return "".join(rng.choice(alpha) for _ in range(rng.randint(1, max_len)))


def gen(rng, size):
    alpha = rng.choice(("abc", "abcde", "abcdefghij", "abcdefghijklmnopqrstuvwxyz"))
    max_len = rng.choice((4, 6, 8))
    words = []                  # inserted words, with repeats (popular words repeat more)
    ops, args = ["Autocomplete"], [[]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.65:
            w = rng.choice(words) if words and rng.random() < 0.35 else _word(rng, alpha, max_len)
            words.append(w)
            ops.append("insert")
            args.append([w])
        else:
            t = rng.random()
            if words and t < 0.75:
                w = rng.choice(words)
                p = w[:rng.randint(min(2, len(w)), len(w))]
            else:
                p = _word(rng, alpha, 3)
            ops.append("suggest")
            args.append([p, rng.randint(1, 5)])
    return {"ops": ops, "args": args}
