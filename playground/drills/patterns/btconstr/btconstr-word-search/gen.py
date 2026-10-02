def gen(rng, size):
    s = max(1, size)
    rows, cols = rng.randint(1, s), rng.randint(1, s)
    letters = rng.choice(["ABC", "ABCD", "ABCDE"])
    board = [[rng.choice(letters) for _ in range(cols)] for _ in range(rows)]
    length = rng.randint(1, 7)
    if rng.random() < 0.5:
        # walk a self-avoiding path so the word usually exists
        r, c = rng.randrange(rows), rng.randrange(cols)
        seen = {(r, c)}
        word = [board[r][c]]
        while len(word) < length:
            nxt = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
                   if 0 <= r + dr < rows and 0 <= c + dc < cols and (r + dr, c + dc) not in seen]
            if not nxt:
                break
            r, c = rng.choice(nxt)
            seen.add((r, c))
            word.append(board[r][c])
        word = "".join(word)
    else:
        word = "".join(rng.choice(letters) for _ in range(length))
    return {"board": board, "word": word}
