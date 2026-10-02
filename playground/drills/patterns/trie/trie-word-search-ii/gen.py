def gen(rng, size):
    R, C = rng.randint(1, 6), rng.randint(1, 6)
    letters = "abcde"[:rng.randint(2, 5)]
    board = [[rng.choice(letters) for _ in range(C)] for _ in range(R)]
    words = set()
    target = max(1, size)
    tries = 0
    while len(words) < target and tries < 10 * target:
        tries += 1
        L = rng.randint(1, 7)
        if rng.random() < 0.5:
            r, c = rng.randrange(R), rng.randrange(C)
            seen, w = {(r, c)}, [board[r][c]]
            while len(w) < L:
                nb = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
                      if 0 <= r + dr < R and 0 <= c + dc < C and (r + dr, c + dc) not in seen]
                if not nb:
                    break
                r, c = rng.choice(nb)
                seen.add((r, c))
                w.append(board[r][c])
            words.add("".join(w))
        else:
            words.add("".join(rng.choice(letters) for _ in range(L)))
    words = sorted(words)
    rng.shuffle(words)
    return {"board": board, "words": words}
