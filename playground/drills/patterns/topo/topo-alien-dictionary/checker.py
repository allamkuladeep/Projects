def check(inp, got, expected):
    words = inp["words"]
    if not isinstance(got, str):
        return "expected a string"
    if expected == "":
        return True if got == "" else 'the words cannot be ordered, so the answer is ""'
    letters = set("".join(words))
    if len(got) != len(letters) or set(got) != letters:
        return "the answer must contain every letter of the words exactly once"
    pos = {c: i for i, c in enumerate(got)}
    for w1, w2 in zip(words, words[1:]):
        for a, b in zip(w1, w2):
            if a != b:
                if pos[a] > pos[b]:
                    return f"'{a}' must come before '{b}' ({w1!r} < {w2!r})"
                break
    return True
