import gc
import math
import os

gc.disable()

TRIAL_LIMIT_SQ = 1_000_000
SINCLAIR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
SMALL_BASES = (2, 7, 61)


def build_prime_chunks():
    sieve = bytearray(b"\x01") * 1000
    for i in range(3, 32, 2):
        if sieve[i]:
            sieve[i * i :: 2 * i] = b"\x00" * ((999 - i * i) // (2 * i) + 1)
    primes = (2, *(i for i in range(3, 1000, 2) if sieve[i]))
    return tuple(
        (math.prod(primes[i : i + 64]), primes[i : i + 64])
        for i in range(0, len(primes), 64)
    )


PRIME_CHUNKS = build_prime_chunks()


def is_prime(n):
    # Called only after trial division has removed all primes < 1000.
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    nm1 = n - 1
    # Exact for all n < 2^64 (Sinclair bases are all < 4,759,123,141 <= n).
    bases = SMALL_BASES if n < 4_759_123_141 else SINCLAIR_BASES
    for a in bases:
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == nm1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    gcd = math.gcd
    isqrt = math.isqrt
    # Short Fermat probe catches close-prime semiprimes (including > 2^53) in O(1).
    a = isqrt(n) + 1
    for _ in range(4):
        b2 = a * a - n
        b = isqrt(b2)
        if b * b == b2:
            return a - b
        a += 1
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r >> 2):
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
            for _ in range(r & 3):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = min(256, r - k)
                for _ in range(lim >> 2):
                    y = (y * y + c) % n
                    d1 = x - y
                    y = (y * y + c) % n
                    d2 = x - y
                    y = (y * y + c) % n
                    d3 = x - y
                    y = (y * y + c) % n
                    q = q * d1 * d2 * d3 * (x - y) % n
                for _ in range(lim & 3):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
                if g > 1:
                    break
        if g < n:
            return g
        c += 1


def divisor_sum(n, cache):
    if n in cache:
        return cache[n]
    rem = n
    total = 1
    gcd = math.gcd
    for prod_p, primes in PRIME_CHUNKS:
        if primes[0] * primes[0] > rem:
            break
        if gcd(rem, prod_p) == 1:
            continue
        for p in primes:
            if p * p > rem:
                break
            if rem % p == 0:
                term = 1
                while rem % p == 0:
                    rem //= p
                    term = term * p + 1
                total *= term
    if rem > 1:
        if rem < TRIAL_LIMIT_SQ or is_prime(rem):
            total *= rem + 1
        else:
            isqrt = math.isqrt
            counts = {}
            stack = [(rem, 1)]
            while stack:
                v, mult = stack.pop()
                if v < TRIAL_LIMIT_SQ or is_prime(v):
                    counts[v] = counts.get(v, 0) + mult
                    continue
                root = isqrt(v)
                if root * root == v:
                    stack.append((root, mult * 2))
                    continue
                cb = round(v ** (1 / 3))
                if cb * cb * cb == v:
                    stack.append((cb, mult * 3))
                    continue
                d = pollard_brent(v)
                stack.append((d, mult))
                stack.append((v // d, mult))
            for p, e in counts.items():
                total *= p + 1 if e == 1 else (p ** (e + 1) - 1) // (p - 1)
    cache[n] = total
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fin:
        tokens = fin.read().split()
    cache = {}
    answers = [str(divisor_sum(int(x), cache)) for x in tokens[1 : int(tokens[0]) + 1]]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as fout:
        fout.write(("\n".join(answers) + "\n").encode())


if __name__ == "__main__":
    main()
