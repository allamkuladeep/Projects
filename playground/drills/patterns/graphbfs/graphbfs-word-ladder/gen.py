from itertools import product


def gen(rng, size):
    L = rng.choice([1, 2, 3, 3, 4, 4])
    letters = "abcde"[:rng.randint(2, 5)]
    universe = ["".join(p) for p in product(letters, repeat=L)]
    k = max(1, min(size, len(universe)))
    word_list = rng.sample(universe, k)
    begin = rng.choice(universe)
    others = [w for w in word_list if w != begin]
    if others and rng.random() < 0.85:
        end = rng.choice(others)
    else:
        end = rng.choice([w for w in universe if w != begin])     # universe has >= 2 words
    return {"begin_word": begin, "end_word": end, "word_list": word_list}
