import math
import os


SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
TRIAL_LIMIT_SQ = 41 * 41


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL_PRIMES:
        if n == p:
            return True
        if n % p == 0:
            return False
    if n < TRIAL_LIMIT_SQ:
        return True
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in SMALL_PRIMES:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    gcd = math.gcd
    m = 128
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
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


def factor_counts(n):
    counts = {}
    stack = [(n, 1)]
    while stack:
        v, mult = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            counts[v] = counts.get(v, 0) + mult
            continue
        root = math.isqrt(v)
        if root * root == v:
            stack.append((root, mult * 2))
            continue
        d = pollard_brent(v)
        stack.append((d, mult))
        stack.append((v // d, mult))
    return counts


def divisor_sum(n, cache):
    if n in cache:
        return cache[n]
    rem = n
    total = 1
    for p in SMALL_PRIMES:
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
            for p, e in factor_counts(rem).items():
                total *= (p ** (e + 1) - 1) // (p - 1)
    cache[n] = total
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name)) as fin:
        tokens = fin.read().split()
    cache = {}
    answers = [str(divisor_sum(int(x), cache)) for x in tokens[1 : int(tokens[0]) + 1]]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w", newline="\n") as fout:
        fout.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
