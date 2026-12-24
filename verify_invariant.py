#!/usr/bin/env python3
"""Closing the induction: for real numbers n = T(m) with exactly k trailing zeros and
at least 2k+2 digits, check that at every step j the real state
(first w digits, last w digits), with w = min(k,5)+1, belongs to the set A_j built by
the exhaustion. Standard library only.   Usage: python3 -I verify_invariant.py
"""
import random

S = {1: 3, 2: 8, 3: 13, 4: 21, 5: 26}


def rev(x, w):
    return int(str(x).zfill(w)[::-1])


def T(n):
    return n + int(str(n)[::-1])


def ours(p, q, w):
    M = 10 ** w
    low = (q + rev(p, w)) % M
    out = set()
    for c in (0, 1):
        t = p + rev(q, w) + c
        out.add((t // 10 if t >= M else t, low))
    return out


def layers(k, steps):
    """A_0, A_1, ..., A_steps"""
    w = k + 1
    pref = [int(("10" + "9" * (k - 1))[:w]), int(("11" + "0" * (k - 1))[:w])]
    A = [{(p, d * 10 ** k) for p in pref for d in range(10)}]
    for _ in range(steps):
        A.append(set().union(*(ours(p, q, w) for p, q in A[-1])))
    return A


def build(k, L):
    """Random m of length L whose symmetric digit-pair sums are 10, 9, ..., 9 (k terms)."""
    m = [random.randrange(10) for _ in range(L)]
    for j in range(k):
        tot = 10 if j == 0 else 9
        a = random.randint(max(1 if j == 0 else 0, tot - 9), min(9, tot))
        m[j], m[L - 1 - j] = a, tot - a
    return int("".join(map(str, m)))


random.seed(24)
total = viol_state = viol_zero = 0
for k in (*range(1, 11), 12, 15, 20, 30):
    kk = min(k, 5)
    w = kk + 1
    steps = S[kk]
    A = layers(kk, steps)
    cnt = 0
    for _ in range(40000 if k <= 5 else 15000):
        L = random.randint(2 * k + 1, 2 * k + 40)
        n = T(build(k, L))
        s = str(n)
        zz = len(s) - len(s.rstrip("0"))
        if zz != k or len(s) < 2 * k + 2:
            continue
        cnt += 1
        total += 1
        x = n
        for j in range(1, steps + 1):
            x = T(x)
            s = str(x)
            if x % 10 == 0:
                viol_zero += 1
            if (int(s[:w]), int(s[-w:])) not in A[j]:
                viol_state += 1
    print(f"k={k:2}: {cnt:6} numbers, all {steps} steps checked")
print(f"\ntotal: {total} numbers | real state outside the set: {viol_state}"
      f" | trailing zero within S: {viol_zero}")
