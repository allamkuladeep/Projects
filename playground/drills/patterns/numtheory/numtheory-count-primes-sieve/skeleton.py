from typing import List, Optional
from core.structures import ListNode, TreeNode
def count_primes(n: int) -> int:
    if n < 3:
        return 0
    is_prime = [True] * n
    is_prime[0] = is_prime[1] = False
    p = 2
    while p * p < n:
        if is_prime[p]:
            # TODO: mark p*p, p*p + p, ... (all < n) as not prime
            pass
        p += 1
    return sum(is_prime)
