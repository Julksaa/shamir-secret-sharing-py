import random
PRIME = 2**127 - 1
def split_secret(secret: int, k: int, n: int) -> list[tuple]:
    coeffs = [secret] + [random.randint(1, PRIME-1) for _ in range(k-1)]
    return [(x, sum(c * (x**i) for i, c in enumerate(coeffs)) % PRIME) for x in range(1, n+1)]
