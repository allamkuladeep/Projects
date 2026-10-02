"""spec.json validation (design §3). Pure functions: no I/O besides the arguments.

    errors = validate_spec(spec, groups=..., patterns=..., coverage_ids=...,
                           contract_dir_has_checker={"main": bool, "variation": bool}, orders_seen=set())

Returns a list of plain error strings (empty = valid).
"""
import keyword
import math
import re

ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
COMPANIES = ("google", "amazon", "meta", "apple", "microsoft")
LEVELS = ("skeleton", "template", "variation")
DIFFICULTIES = ("Easy", "Medium", "Hard")
COMPARE_MODES = ("exact", "unordered", "unordered_deep", "float", "float_list", "custom")
ARG_TYPES = ("list", "tree", "graph", "cycle_list")
RETURN_TYPES = ("list", "tree", "graph", "node_index")
FUNC_MAX_SIZE = 200000
CLASS_MAX_SIZE = 2000

TOP_KEYS = {"schema", "id", "title", "track", "group", "topic", "pattern_ids", "covers", "order", "difficulty",
            "companies", "levels", "hints", "complexity", "variation"}
CONTRACT_KEYS = {"kind", "entry", "params", "methods", "arg_types", "return_type", "output_from", "compare",
                 "float_tol", "rng_param", "samples", "min_size", "max_size", "timeout_s"}
VARIATION_KEYS = {"title", "hints", "complexity", "covers"} | CONTRACT_KEYS
REQUIRED_TOP = ["schema", "id", "title", "track", "group", "topic", "pattern_ids", "covers", "order", "difficulty",
                "companies", "levels", "hints", "complexity"]
REQUIRED_CONTRACT = ["kind", "entry", "compare", "samples", "max_size"]
REQUIRED_VARIATION = ["title", "hints", "complexity", "covers"]


# ----------------------------------------------------------------------------- type words (§3)
def is_int(x):
    return type(x) is int


def is_number(x):
    return type(x) is int or (type(x) is float and math.isfinite(x))


def is_str(x):
    return type(x) is str


def is_identifier(s):
    return isinstance(s, str) and s.isidentifier() and not keyword.iskeyword(s)


def _str_list(x, lo, hi, unique=True):
    if type(x) is not list or not (lo <= len(x) <= hi) or not all(type(v) is str for v in x):
        return False
    return not unique or len(set(x)) == len(x)


def group_slug(group_id: str) -> str:
    return group_id.lower().replace("_", "-")


def group_topic(group: dict, patterns: dict):
    """Track A -> groups.json topic; Track B -> patterns.json[group].topic."""
    if group.get("track") == "ds":
        return group.get("topic")
    p = patterns.get(group.get("id"))
    return p.get("topic") if isinstance(p, dict) else None


# ----------------------------------------------------------------------------- sample shapes (§5.4)
def input_shape_error(contract: dict, inp):
    """None if `inp` has the exact shape required by the contract kind, else a reason string."""
    kind = contract.get("kind")
    if kind == "function":
        params = contract.get("params") or []
        if type(inp) is not dict:
            return "input must be an object keyed by params"
        if set(inp) != set(params):
            return f"input keys {sorted(inp)} != params {list(params)}"
        return None
    if kind == "class":
        if type(inp) is not dict or set(inp) != {"ops", "args"}:
            return 'input must be {"ops": [...], "args": [...]}'
        ops, args = inp["ops"], inp["args"]
        if type(ops) is not list or type(args) is not list:
            return "ops and args must be lists"
        if not (1 <= len(ops) == len(args)):
            return "len(ops) must equal len(args) and be >= 1"
        if not all(type(o) is str for o in ops):
            return "ops must be strings"
        if not all(type(a) is list for a in args):
            return "each args entry must be a list"
        if ops[0] != contract.get("entry"):
            return f"ops[0] must be {contract.get('entry')!r}"
        methods = set(contract.get("methods") or [])
        bad = [o for o in ops[1:] if o not in methods]
        if bad:
            return f"op {bad[0]!r} not in methods"
        return None
    return "unknown kind"


# ----------------------------------------------------------------------------- contract (§3.2, §3.2.1)
def _validate_contract(c: dict, where: str, has_checker):
    E = []
    err = lambda m: E.append(f"{where}{m}")
    for k in REQUIRED_CONTRACT:
        if k not in c:
            err(f"missing required field '{k}'")
    kind = c.get("kind")
    if "kind" in c and kind not in ("function", "class"):
        err("kind must be 'function' or 'class'")
    entry = c.get("entry")
    if "entry" in c and not is_identifier(entry):
        err("entry must be a Python identifier")
    compare = c.get("compare")
    if "compare" in c and compare not in COMPARE_MODES:
        err(f"compare must be one of {list(COMPARE_MODES)}")

    params = c.get("params")
    methods = c.get("methods")
    if kind == "function":
        if "params" not in c:
            err("function contract requires 'params'")
        elif not (_str_list(params, 0, 8) and all(is_identifier(p) for p in params)):
            err("params must be 0..8 unique identifiers")
            params = None
        if "methods" in c:
            err("function contract must not have 'methods'")
        arg_types = c.get("arg_types", {})
        if type(arg_types) is not dict:
            err("arg_types must be an object")
            arg_types = {}
        for p, t in arg_types.items():
            if params is not None and p not in params:
                err(f"arg_types key {p!r} not in params")
            if t not in ARG_TYPES:
                err(f"arg_types[{p!r}] must be one of {list(ARG_TYPES)}")
        rt = c.get("return_type")
        if rt is not None and rt not in RETURN_TYPES:
            err(f"return_type must be null or one of {list(RETURN_TYPES)}")
        of = c.get("output_from", "return")
        of_param = None
        if not is_str(of):
            err("output_from must be a string")
        elif of == "return":
            pass
        elif of.startswith("arg:") or of.startswith("return+arg:"):
            of_param = of.split(":", 1)[1]
            if params is not None and of_param not in params:
                err(f"output_from param {of_param!r} not in params")
            if arg_types.get(of_param) == "cycle_list":
                err("output_from cannot reference a cycle_list param")
            if of.startswith("arg:") and rt is not None:
                err("return_type must be null when output_from is 'arg:<p>'")
        else:
            err("output_from must be 'return', 'arg:<param>' or 'return+arg:<param>'")
        if rt == "node_index":
            listy = [p for p, t in arg_types.items() if t in ("list", "cycle_list")]
            if len(listy) != 1:
                err("return_type 'node_index' requires exactly one list/cycle_list param")
            if of != "return":
                err("return_type 'node_index' requires output_from 'return'")
        rp = c.get("rng_param")
        if rp is not None:
            if not is_identifier(rp):
                err("rng_param must be an identifier")
            if params is not None and rp in params:
                err("rng_param must not be one of params")
            if rp == entry:
                err("rng_param must differ from entry")
    elif kind == "class":
        for k in ("params", "arg_types", "return_type", "output_from"):
            if k in c:
                err(f"class contract must not have '{k}'")
        if "methods" not in c:
            err("class contract requires 'methods'")
        elif not (_str_list(methods, 1, 20) and all(is_identifier(m) for m in methods)):
            err("methods must be 1..20 unique identifiers")
            methods = None
        if methods and entry in methods:
            err("entry must not be one of methods")
        rp = c.get("rng_param")
        if rp is not None:
            if not is_identifier(rp):
                err("rng_param must be an identifier")
            if rp == entry:
                err("rng_param must differ from entry")
            if methods and rp in methods:
                err("rng_param must not be one of methods")

    if "float_tol" in c:
        tol = c["float_tol"]
        if compare not in ("float", "float_list"):
            err("float_tol is only allowed with compare 'float' or 'float_list'")
        if not is_number(tol) or not (0 < tol <= 1e-2):
            err("float_tol must be a number in (0, 1e-2]")

    max_size = c.get("max_size")
    cap = CLASS_MAX_SIZE if kind == "class" else FUNC_MAX_SIZE
    if "max_size" in c and (not is_int(max_size) or not (1 <= max_size <= cap)):
        err(f"max_size must be an int in 1..{cap}")
        max_size = None
    min_size = c.get("min_size", 0)
    if not is_int(min_size) or min_size < 0:
        err("min_size must be an int >= 0")
    elif is_int(max_size) and min_size > max_size:
        err("min_size must be <= max_size")
    if "timeout_s" in c and (not is_number(c["timeout_s"]) or not (1 <= c["timeout_s"] <= 20)):
        err("timeout_s must be a number in 1..20")

    if has_checker is not None and compare in COMPARE_MODES:
        if (compare == "custom") != bool(has_checker):
            err("compare 'custom' requires checker.py (and checker.py requires compare 'custom')")

    samples = c.get("samples")
    if "samples" in c:
        if type(samples) is not list or not (2 <= len(samples) <= 10):
            err("samples must be a list of 2..10 items")
        else:
            for i, s in enumerate(samples, 1):
                if type(s) is not dict or not ({"input", "output"} <= set(s)) or not (set(s) <= {"input", "output", "note"}):
                    err(f"sample {i}: must be {{input, output, note?}}")
                    continue
                if "note" in s and (not is_str(s["note"]) or len(s["note"]) > 200):
                    err(f"sample {i}: note must be a string <= 200 chars")
                if kind in ("function", "class") and (kind != "function" or params is not None) \
                        and (kind != "class" or methods is not None):
                    r = input_shape_error(c, s["input"])
                    if r:
                        err(f"sample {i}: {r}")
    return E


def _validate_meta_common(obj, where, coverage_ids, E):
    err = lambda m: E.append(f"{where}{m}")
    t = obj.get("title")
    if "title" in obj and (not is_str(t) or not (1 <= len(t) <= 80)):
        err("title must be 1..80 chars")
    h = obj.get("hints")
    if "hints" in obj and (type(h) is not list or not (1 <= len(h) <= 5)
                           or not all(is_str(x) and x.strip() and len(x) <= 400 for x in h)):
        err("hints must be 1..5 non-empty strings of <= 400 chars")
    cx = obj.get("complexity")
    if "complexity" in obj and (type(cx) is not dict or set(cx) != {"time", "space"}
                                or not all(is_str(cx[k]) and 1 <= len(cx[k]) <= 60 for k in ("time", "space"))):
        err('complexity must be {"time": str 1..60, "space": str 1..60}')
    cv = obj.get("covers")
    if "covers" in obj:
        if type(cv) is not list or not all(is_str(x) for x in cv) or len(set(cv)) != len(cv):
            err("covers must be a list of unique strings")
        elif coverage_ids is not None:
            for x in cv:
                if x not in coverage_ids:
                    err(f"unknown coverage id {x!r}")


def validate_spec(spec, *, groups, patterns, coverage_ids, contract_dir_has_checker=None, orders_seen=None):
    """groups: {group_id: group entry}; patterns: patterns.json dict; coverage_ids: set of ids.
    contract_dir_has_checker: {"main": bool, "variation": bool} or None to skip the checker.py rule.
    orders_seen: optional set of (group, order) already used; this spec's pair is added when unique."""
    if type(spec) is not dict:
        return ["spec must be a JSON object"]
    E = []
    for k in sorted(set(spec) - TOP_KEYS - CONTRACT_KEYS):
        E.append(f"unknown key '{k}'")
    for k in REQUIRED_TOP:
        if k not in spec:
            E.append(f"missing required field '{k}'")
    if "schema" in spec and not (is_int(spec["schema"]) and spec["schema"] == 1):
        E.append("schema must be 1")

    gid = spec.get("group")
    group = groups.get(gid) if is_str(gid) else None
    if "group" in spec and group is None:
        E.append(f"unknown group {gid!r}")

    did = spec.get("id")
    if "id" in spec:
        if not is_str(did) or not ID_RE.fullmatch(did) or not (3 <= len(did) <= 48):
            E.append("id must match ^[a-z0-9]+(?:-[a-z0-9]+)*$ and be 3..48 chars")
        elif group is not None and not did.startswith(group_slug(gid) + "-"):
            E.append(f"id must start with '{group_slug(gid)}-'")

    track = spec.get("track")
    if "track" in spec:
        if track not in ("ds", "patterns"):
            E.append("track must be 'ds' or 'patterns'")
        elif group is not None and group.get("track") != track:
            E.append(f"track {track!r} does not match group track {group.get('track')!r}")

    if "topic" in spec and group is not None:
        want = group_topic(group, patterns)
        if spec["topic"] != want:
            E.append(f"topic must equal the group's topic {want!r}")
    elif "topic" in spec and not is_str(spec["topic"]):
        E.append("topic must be a string")

    pids = spec.get("pattern_ids")
    if "pattern_ids" in spec:
        if not _str_list(pids, 1, 4):
            E.append("pattern_ids must be 1..4 unique strings")
        else:
            for p in pids:
                if p not in patterns:
                    E.append(f"unknown pattern id {p!r}")
            if track == "patterns" and pids[0] != gid:
                E.append("pattern_ids[0] must equal group for track 'patterns'")

    order = spec.get("order")
    if "order" in spec:
        if not is_int(order) or not (1 <= order <= 99):
            E.append("order must be an int in 1..99")
        elif orders_seen is not None:
            key = (gid, order)
            if key in orders_seen:
                E.append(f"order {order} already used in group {gid}")
            else:
                orders_seen.add(key)
    if "difficulty" in spec and spec["difficulty"] not in DIFFICULTIES:
        E.append(f"difficulty must be one of {list(DIFFICULTIES)}")
    comp = spec.get("companies")
    if "companies" in spec and (not _str_list(comp, 1, 5) or not all(x in COMPANIES for x in comp)):
        E.append(f"companies must be 1..5 unique of {list(COMPANIES)}")
    levels = spec.get("levels")
    if "levels" in spec:
        if not _str_list(levels, 2, 3) or not all(x in LEVELS for x in levels) \
                or "skeleton" not in levels or "template" not in levels:
            E.append("levels must contain 'skeleton' and 'template', optionally 'variation', no others")
        elif ("variation" in levels) != ("variation" in spec):
            E.append("'variation' in levels requires the variation object (and vice versa)")

    _validate_meta_common(spec, "", coverage_ids, E)
    hc = contract_dir_has_checker or {}
    E += _validate_contract(spec, "", hc.get("main") if contract_dir_has_checker is not None else None)

    if "variation" in spec:
        v = spec["variation"]
        if type(v) is not dict:
            E.append("variation must be an object")
        else:
            for k in sorted(set(v) - VARIATION_KEYS):
                E.append(f"variation: unknown key '{k}'")
            for k in REQUIRED_VARIATION:
                if k not in v:
                    E.append(f"variation: missing required field '{k}'")
            _validate_meta_common(v, "variation: ", coverage_ids, E)
            E += _validate_contract(v, "variation: ",
                                    hc.get("variation") if contract_dir_has_checker is not None else None)
    return E
