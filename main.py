import os, glob
from math import gcd

SMALL = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
BASES = [2,325,9375,28178,450775,9780504,1795265022]

def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        if a % n == 0:
            continue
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

def pollard(n, seed=2):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    y = seed
    c = seed - 1
    m = 256
    g = 1
    r = 1
    q = 1
    while g == 1:
        x = y
        for _ in range(r):
            y = (y * y + c) % n
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r - k)):
                y = (y * y + c) % n
                q = q * abs(x - y) % n
            g = gcd(q, n)
            k += m
        r *= 2
    if g == n:
        g = 1
        while g == 1:
            ys = (ys * ys + c) % n
            g = gcd(abs(x - ys), n)
    return g

def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    seed = 2
    d = pollard(n, seed)
    while d == n:
        seed += 1
        d = pollard(n, seed)
    factor(d, out)
    factor(n // d, out)

def solve_one(n):
    out = []
    for p in SMALL:
        while n % p == 0:
            out.append(p)
            n //= p
        if n == 1:
            break
    if n > 1:
        factor(n, out)
    out.sort()
    return ' '.join(map(str, out))

def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    path = glob.glob(os.path.join(in_dir, '*.in'))[0]
    data = list(map(int, open(path).read().split()))
    nums = data[1:1 + data[0]]
    ans = '\n'.join(solve_one(n) for n in nums) + '\n'
    name = os.path.basename(path)[:-3] + '.out'
    with open(os.path.join(out_dir, name), 'w') as fh:
        fh.write(ans)

main()
