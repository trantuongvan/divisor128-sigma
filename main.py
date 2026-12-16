from math import gcd, isqrt
import os

def prime(n):
  d, s = n - 1, 0
  while d % 2 == 0:
    d //= 2
    s += 1
  return all((x := pow(a, d, n)) in (1, n - 1) or any((x := x * x % n) == n - 1 for _ in range(s - 1)) for a in range(2, min(n, 38)))

def split(n):
  r = isqrt(n)
  if r * r == n: return r
  c, m = 1, 128
  while 1:
    y, l, q, g = 2, 1, 1, 1
    while g == 1:
      x = y
      for _ in range(l): y = (y * y + c) % n
      for k in range(0, l, m):
        for _ in range(min(m, l - k)):
          y = (y * y + c) % n
          q = q * (x - y) % n
        g = gcd(q, n)
        if g > 1: break
      l *= 2
    if g < n: return g
    c, m = (c, 1) if m > 1 else (c + 1, 128)

def sigma(n):
  s = 1
  while n > 1:
    p = 2 if n % 2 == 0 else n
    while not prime(p): p = split(p)
    t = 1
    while n % p == 0:
      n //= p
      t = t * p + 1
    s *= t
  return str(s)

e = os.environ.get
i, o = e("MAKEFUN_INPUT_DIR", "/input"), e("MAKEFUN_OUTPUT_DIR", "/output")
f = os.listdir(i)[0]
open(f"{o}/{f[:-2]}out", "w").write("\n".join(sigma(int(x)) for x in open(f"{i}/{f}").read().split()[1:]) + "\n")
