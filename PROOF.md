# Proof of the zero-free gaps after k trailing zeros

Base 10. T(m) = m + rev(m). Position 0 is the units digit. The number m has L digits
d_0 .. d_{L-1}, with d_{L-1} >= 1, and s_i = d_i + d_{L-1-i} (so s_i = s_{L-1-i}).

## Lemma 1 (when T(m) has exactly k trailing zeros), 1 <= k < L

T(m) ends in exactly k zeros  <=>  s_0 = 10, s_1 = ... = s_{k-1} = 9, s_k != 9.

Proof. The digit at position i is (s_i + c_i) mod 10, where c_i is the carry from position i-1 (c_0 = 0).

- Position 0: a zero digit <=> s_0 in {0, 10}. Since d_{L-1} >= 1, s_0 >= 1, so s_0 = 10 and the carry is 1.
- Position j (1 <= j <= k-1) with c_j = 1: a zero digit <=> s_j + 1 in {10, 20}. Since s_j <= 18,
  this means s_j = 9, and the carry is again 1.
- Position k with c_k = 1: the digit is non-zero <=> s_k + 1 != 10 <=> s_k != 9 (as s_k + 1 <= 19).

QED

## Lemma 2 (the leading digits of n = T(m) with k trailing zeros)

Let L >= 2k+1 (so n has L+1 >= 2k+2 digits). Then the first k+1 digits of n are
10 9^(k-1)  or  11 0^(k-1).

Proof. By Lemma 1 and the symmetry, s_{L-1} = 10, s_{L-2} = ... = s_{L-k} = 9, and
s_{L-k-1} = s_k != 9. The top k positions (L-k .. L-1) are different from the bottom k positions
(0 .. k-1) because L >= 2k. The carry out of position L-k-1 does not depend on the carry coming in:
it is 0 if s_k <= 8 and 1 if s_k >= 10 (the value 9 is excluded).

- Carry 0: positions L-k .. L-2 give digit 9, position L-1 gives 0 with carry 1,
  so n starts with 1 0 9^(k-1).
- Carry 1: the nines become 0 with carry 1, position L-1 gives 10+1, i.e. digit 1 and carry 1,
  so n starts with 1 1 0^(k-1).

QED

## Theorem

Let n = T(m), z(n) = k >= 1, and let n have at least 2k+2 digits. Then T^j(n) does not end in 0
for j = 1, ..., S(k), where

    S(1) = 3,  S(2) = 8,  S(3) = 13,  S(4) = 21,  S(k) = 26 for k >= 5.

### Step 0: initial state

Let kappa = min(k, 5) and w = kappa + 1 (so w <= 6). Then 2w <= 2k+2 <= number of digits of n.
The state of a number x is (p, q): p = its first w digits, q = its last w digits.

By Lemma 2 the initial state of n lies in

    A_0 = { (p, q) : p in {10 9^(kappa-1), 11 0^(kappa-1)}  (as w-digit numbers),
                     q = d * 10^kappa,  d = 0..9 }.

For k <= 5 this is immediate (kappa = k). For k >= 6 the first 6 digits are 109999 or 110000,
and the last 6 digits are 000000 = d00000 with d = 0, so the state is again in A_0 for kappa = 5.
(A_0 is a superset: it also allows d = 0 when there are exactly k zeros.)

### Step 1: the transition covers every real step (the induction)

Let x have L_x >= 2w digits and state (p, q), and put M = 10^w. The digit string of rev(x)
(with leading zeros allowed) is the reversed digit string of x. Hence the first and last w digits of
rev(x) are the reversed last and first w digits of x. The two blocks of x do not overlap
(L_x >= 2w), therefore:

- the last w digits of T(x) are exactly  q' = (q + rev_w(p)) mod M
  (carries from lower positions stay inside the lower block);
- the first w digits of T(x) are the top w digits of  t = p + rev_w(q) + c,
  where c is the carry from the middle digits into the top block.
  A carry in an addition of two numbers plus a carry is 0 or 1, so c is 0 or 1.
  If t >= M, then T(x) has one more digit and its first w digits are t div 10; otherwise they are t.

So the state of T(x) lies in  ours(p, q) = { (f(t_c), q') : c = 0, 1 }.
The number of digits never decreases, so L >= 2w holds at every step.

Let A_{j+1} be the union of ours(p, q) over (p, q) in A_j.
By induction, the real state of T^j(n) lies in A_j.

### Step 2: finite exhaustion

Each A_j is a finite set (at most a few thousand elements). The program `verify_Sk_v2.py`
(function `exhaust`) computes A_1, A_2, ... and finds the smallest j for which some state in A_j
has a last digit 0:

    kappa = 1: j = 4,   kappa = 2: j = 9,   kappa = 3: j = 14,
    kappa = 4: j = 22,  kappa = 5: j = 27.

No A_i with i < j contains such a state. Hence for the real T^i(n), i = 1 .. j-1, the last digit is
not 0, i.e. S = 3, 8, 13, 21, 26.

QED (relying on the computer exhaustion in Step 2)

## What is NOT proven here

- Sharpness (that the bounds cannot be improved) is shown by explicit numbers for
  k = 1..10, 12, 15, 20 (`witnesses.txt`), not for every k >= 5.
- The programs are checked against independent implementations (C and Python),
  but they are not formally verified.
- Novelty with respect to the literature has not been established.
