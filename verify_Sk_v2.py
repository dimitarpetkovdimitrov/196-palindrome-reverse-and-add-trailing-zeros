#!/usr/bin/env python3
"""Verification of the zero-free gap table S(k) for base-10 reverse-and-add.
Standard library only.   Usage: python3 verify_Sk_v2.py

Parts
  1) sanity check of the overflow step  t//10  ==  10^(w-1) + (t-M)//10
  2) the boundary transition checked against real numbers; an alternative
     (wrong) transition that uses the low-block carry is shown for contrast
  3) exhaustion over boundary states (first w and last w digits, unknown middle carry 0/1)
  4) sharpness witnesses, written to witnesses.txt
"""
import random

S = {1: 3, 2: 8, 3: 13, 4: 21, 5: 26}


def rev(x, w):
    return int(str(x).zfill(w)[::-1])


def T(n):
    return n + int(str(n)[::-1])


def z(n):
    s = str(n)
    return len(s) - len(s.rstrip("0"))


def ours(p, q, w):
    """All possible (first w digits, last w digits) after one step.
    The last block is exact; the middle carry into the first block is 0 or 1."""
    M = 10 ** w
    low = (q + rev(p, w)) % M
    out = set()
    for c in (0, 1):
        t = p + rev(q, w) + c
        out.add((t // 10 if t >= M else t, low))
    return out


def alternative(p, q, w):
    """Alternative transition that takes the carry from the LOW block (incorrect)."""
    M = 10 ** w
    u = q + rev(p, w)
    v = p + rev(q, w) + u // M
    return (10 ** (w - 1) + (v - M) // 10 if v >= M else v), u % M


print("1) t//10 versus 10^(w-1)+(t-M)//10, all t in [M, 2M), w = 1..6:")
bad = sum(t // 10 != 10 ** (w - 1) + (t - 10 ** w) // 10
          for w in range(1, 7) for t in range(10 ** w, 2 * 10 ** w))
print("   differences:", bad)

print("2) transition checked against real 30-digit numbers (w = 5):")
random.seed(3)
w = 5
N = 200000
miss_ours = miss_alt = 0
example = None
for _ in range(N):
    n = random.randrange(10 ** 29, 10 ** 30)
    s, s2 = str(n), str(T(n))
    real = (int(s2[:w]), int(s2[-w:]))
    p, q = int(s[:w]), int(s[-w:])
    miss_ours += real not in ours(p, q, w)
    if alternative(p, q, w) != real:
        miss_alt += 1
        example = example or (n, alternative(p, q, w), real)
print(f"   our transition: {miss_ours} misses out of {N};"
      f"  alternative: {miss_alt} wrong out of {N}")
if example:
    print("   example:", example[0], "alternative", example[1], "real", example[2])

print("3) exhaustion. All k >= 5 are covered by ONE case: first 6 digits 109999/110000,")
print("   last 6 digits d00000 (d = 0..9). Numbers need at least 12 digits.")


def exhaust(k):
    w = k + 1
    pref = [int(("10" + "9" * (k - 1))[:w]), int(("11" + "0" * (k - 1))[:w])]
    states = {(p, d * 10 ** k) for p in pref for d in range(10)}
    for j in range(1, 200):
        states = set().union(*(ours(p, q, w) for p, q in states))
        if any(q % 10 == 0 for _, q in states):
            return j - 1      # largest j with no trailing zero possible at steps 1..j


for k in range(1, 6):
    r = exhaust(k)
    print(f"   k={k}{'+' if k == 5 else ' '}: S={r}", "OK" if r == S[k] else "MISMATCH")

print("4) sharpness witnesses (written to witnesses.txt):")


def witness(k):
    random.seed(1000 + k)
    s = S[min(k, 5)]
    while True:
        L = 60
        m = [random.randrange(10) for _ in range(L)]
        for j in range(k):
            tot = 10 if j == 0 else 9
            a = random.randint(max(1 if j == 0 else 0, tot - 9), min(9, tot))
            m[j], m[L - 1 - j] = a, tot - a
        m = int("".join(map(str, m)))
        n = T(m)
        if z(n) != k:
            continue
        x = n
        for i in range(1, s + 2):
            x = T(x)
            if x % 10 == 0:
                break
        if x % 10 == 0 and i == s + 1:
            return m


with open("witnesses.txt", "w") as f:
    f.write("# m is a number such that n = T(m) = m + rev(m) has exactly k trailing zeros\n"
            "# and the first trailing zero among T(n), T^2(n), ... occurs at step S(k)+1.\n")
    for k in [*range(1, 11), 12, 15, 20]:
        m = witness(k)
        x = T(m)
        first = 0
        while True:
            first += 1
            x = T(x)
            if x % 10 == 0:
                break
        f.write(f"k={k} m={m} first_zero_at=+{first}\n")
        print(f"   k={k:2}: first zero at +{first} (S+1 = {S[min(k, 5)] + 1})")
