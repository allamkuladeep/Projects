def gen(rng, size):
    n = rng.choice([1, 2, 3, 3, 4, rng.randint(1, 40)])
    cells = [(r, c) for r in range(n) for c in range(n)]
    rng.shuffle(cells)
    if rng.random() < 0.3 and n > 1:
        # steer toward a line win: put one line's cells first for player 1
        line = rng.choice(["row", "col", "diag", "anti"])
        k = rng.randrange(n)
        want = {"row": [(k, c) for c in range(n)], "col": [(r, k) for r in range(n)],
                "diag": [(i, i) for i in range(n)], "anti": [(i, n - 1 - i) for i in range(n)]}[line]
        rest = [x for x in cells if x not in set(want)]
        cells = []
        for i in range(n):
            cells.append(want[i])
            if rest:
                cells.append(rest.pop())
        cells += rest
    ops, args = ["TicTacToe"], [[n]]
    rows, cols = [0] * n, [0] * n
    diag = anti = 0
    player = 1
    for (r, c) in cells[:size - 1]:
        ops.append("move")
        args.append([r, c, player])
        d = 1 if player == 1 else -1
        rows[r] += d
        cols[c] += d
        if r == c:
            diag += d
        if r + c == n - 1:
            anti += d
        if n in (abs(rows[r]), abs(cols[c]), abs(diag), abs(anti)):
            break
        player = 3 - player
    return {"ops": ops, "args": args}
