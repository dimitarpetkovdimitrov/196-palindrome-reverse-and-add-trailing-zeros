# Forced gaps between trailing zeros in reverse-and-add

Let T(m) = m + rev(m) in base 10, where rev reverses the decimal digits.
If n = T(m) ends in exactly k >= 1 zeros and has at least 2k+2 digits, then
T^j(n) has no trailing zero for j = 1..S(k), where

| k    | 1 | 2 | 3  | 4  | 5 and more |
|------|---|---|----|----|------------|
| S(k) | 3 | 8 | 13 | 21 | 26         |

Example: T(1009) = 10010, then 11011, 22022, 44044, 88088.

The condition n = T(m) is needed: 499990000 ends in four zeros and gets four trailing zeros
again after 3 steps.

**Status.** The proof (`PROOF.md`) combines a short hand argument (Lemmas 1 and 2) with a finite
exhaustion over boundary digits. It has not been independently reviewed, and I have not found the
result in the literature (this does not mean it is new). Corrections and references are welcome.

Written with the help of an AI assistant; all claims were re-checked with the code in this repository.

## How the proof works

1. **Lemma 1.** T(m) ends in exactly k zeros iff the symmetric digit-pair sums of m are
   10, 9, ..., 9 (k terms) followed by something different from 9.
2. **Lemma 2.** Then T(m) starts with `10 9^(k-1)` or `11 0^(k-1)`.
3. **Induction.** Track only the first and last w = min(k,5)+1 digits. The new last block is determined
   exactly; the new first block depends on one unknown carry in {0,1} from the middle.
4. **Exhaustion.** The finite state sets show that a trailing zero is first possible at step
   4, 9, 14, 22, 27 for k = 1..5. For k >= 6 the states are covered by the case k = 5.

## Files

| File | Purpose | Run |
|---|---|---|
| `PROOF.md` | the full proof | (read) |
| `verify_Sk_v2.py` | the exhaustion that gives S(k), a transition check, sharpness witnesses | `python3 verify_Sk_v2.py` |
| `verify_invariant.py` | checks that real states of ~300,000 numbers always lie in the exhausted sets | `python3 -I verify_invariant.py` |
| `verify_theorem.c` | independent brute-force check of Lemma 1 and the table (all m < 10^9, plus random long numbers) | `gcc -O3 verify_theorem.c -o vt && ./vt 1000000000` |
| `witnesses.txt` | numbers showing the bounds are sharp for k = 1..10, 12, 15, 20 | |

Python code uses only the standard library. `verify_Sk_v2.py` also regenerates `witnesses.txt`.

## What is not proven

- Sharpness for every k >= 5 (checked only for the listed k).
- The exhaustion is a computer computation (two independent implementations agree), not a formally verified proof.
- Novelty has not been established.

## Related observations (not proven)

In orbits of 196 and 879 (run to 3*10^5 steps) and in 40 other Lychrel candidates (200,000 steps each),
no violation of the table was found. Statistics about how often the zeros appear were also the same
for random starting numbers, so they look like properties of the map T and not of these numbers.
