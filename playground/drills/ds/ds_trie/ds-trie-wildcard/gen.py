def _word(rng, alpha, max_len):
    return "".join(rng.choice(alpha) for _ in range(rng.randint(1, max_len)))


def _dotted(rng, w, rate):
    return "".join("." if rng.random() < rate else ch for ch in w)


def gen(rng, size):
    alpha = rng.choice(("ab", "abc", "abcde", "abcdefghijklmnopqrstuvwxyz"))
    max_len = rng.choice((3, 5, 8))
    rate = rng.choice((0.15, 0.3, 0.5))
    words = []
    ops, args = ["WordDictionary"], [[]]
    for _ in range(max(0, size - 1)):
        r = rng.random()
        if r < 0.45:
            w = _word(rng, alpha, max_len)
            words.append(w)
            ops.append("add_word")
            args.append([w])
        else:
            t = rng.random()
            if words and t < 0.5:
                p = _dotted(rng, rng.choice(words), rate)       # usually matches
            elif words and t < 0.6:
                w = rng.choice(words)
                p = _dotted(rng, w[:rng.randint(1, len(w))], rate)   # prefix: often no match
            else:
                p = _dotted(rng, _word(rng, alpha, max_len), rate)
            ops.append("search")
            args.append([p])
    return {"ops": ops, "args": args}
