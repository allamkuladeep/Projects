def _word(rng, alpha, max_len):
    return "".join(rng.choice(alpha) for _ in range(rng.randint(1, max_len)))


def _query(rng, words, alpha, max_len):
    t = rng.random()
    if words and t < 0.4:
        return rng.choice(words)
    if words and t < 0.7:
        w = rng.choice(words)
        return w[:rng.randint(1, len(w))]
    return _word(rng, alpha, max_len)


def gen(rng, size):
    alpha = rng.choice(("ab", "abc", "abcde", "abcdefghijklmnopqrstuvwxyz"))
    max_len = rng.choice((3, 5, 8))
    words = []                  # stored copies, with repeats
    ops, args = ["WordCounter"], [[]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.4:
            w = rng.choice(words) if words and rng.random() < 0.25 else _word(rng, alpha, max_len)
            words.append(w)
            ops.append("insert")
            args.append([w])
        elif r < 0.55:
            w = rng.choice(words) if words and rng.random() < 0.75 else _query(rng, words, alpha, max_len)
            if w in words:
                words.remove(w)
            ops.append("erase")
            args.append([w])
        else:
            ops.append("count_equal" if r < 0.75 else "count_prefix")
            args.append([_query(rng, words, alpha, max_len)])
    return {"ops": ops, "args": args}
