def check(inp, got, expected):
    n = inp["num_courses"]
    if not isinstance(got, list):
        return "expected a list of course ids"
    if expected == []:
        return True if got == [] else "the prerequisites contain a cycle, so the answer is []"
    if any(type(x) is not int for x in got):
        return "every entry must be an integer course id"
    if len(got) != n or sorted(got) != list(range(n)):
        return f"the order must contain each course 0..{n - 1} exactly once"
    pos = {c: i for i, c in enumerate(got)}
    for a, b in inp["prerequisites"]:
        if pos[b] > pos[a]:
            return f"course {b} must come before course {a}"
    return True
