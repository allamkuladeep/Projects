"""Seeds and case sizes, shared by the driver, validate and tests (design §5.3)."""
import hashlib
import secrets

MAX_SEED = 2**63 - 1       # largest base seed ACCEPTED from the API (FR-10.2)
JS_SAFE = 2**53 - 1        # every seed the server EMITS fits a JS number (IEEE double) exactly
DEFAULT_COUNT = 100        # Submit's random-case count (FR-7.2); API `count` 1..200 overrides per request
MAX_COUNT = 200


def new_base_seed() -> int:
    return secrets.randbits(53)


def derive_seed(base: int, tag) -> int:
    h = hashlib.sha256(f"pg:{base}:{tag}".encode()).digest()
    return int.from_bytes(h[:8], "big") & JS_SAFE


def seed_out(base: int):
    """JSON form of a base seed: int when <= JS_SAFE, else its decimal string (only user-supplied seeds can exceed it)."""
    return base if base <= JS_SAFE else str(base)


def size_for(i: int, n: int, lo: int, hi: int) -> int:
    tiny = min(8, n)
    if i < tiny:
        return min(lo + i, hi)                  # 0,1,2,... edge sizes first
    if n - tiny <= 1:
        return hi
    t = (i - tiny) / (n - tiny - 1)
    return lo + round((hi - lo) * t * t)        # quadratic ramp; last case == hi
