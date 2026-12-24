/* Direct (brute-force) check of Lemma 1 and of the zero-free gap table S(k).
 * Independent of the state-exhaustion code.
 *
 *   gcc -O3 -march=native verify_theorem.c -o vt && ./vt 100000000
 *
 * Part 1: every m < LIMIT. Part 2: 2,000,000 random long m with k = 1..30 forced zeros.
 * Digits are stored with a[0] = units digit.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXL 512
static long long tested[6], viol[6], short_viol, lemma_bad, lemma_n;
static const int S[6] = {0, 3, 8, 13, 21, 26};   /* index 5 = "5 or more zeros" */

/* a := a + reverse(a); returns the new length */
static int step(unsigned char *a, int L) {
    unsigned char b[MAXL];
    int c = 0;
    if (L >= MAXL - 2) { fprintf(stderr, "buffer too small\n"); exit(1); }
    for (int i = 0; i < L; i++) {
        int v = a[i] + a[L - 1 - i] + c;
        c = v >= 10;
        b[i] = v - 10 * c;
    }
    if (c) b[L++] = 1;
    memcpy(a, b, L);
    return L;
}

/* m = digits of a number; checks Lemma 1 and the gap theorem for n = T(m) */
static void check(unsigned char *m, int L) {
    int sym[MAXL];
    for (int j = 0; j < L; j++) sym[j] = m[L - 1 - j] + m[j];
    int pred = 0;                                   /* trailing zeros predicted by Lemma 1 */
    if (sym[0] == 10) {
        pred = 1;
        while (pred < L && sym[pred] == 9) pred++;
    }
    unsigned char a[MAXL];
    memcpy(a, m, L);
    L = step(a, L);
    int z = 0;
    while (z < L && a[z] == 0) z++;
    lemma_n++;
    if (pred != z) lemma_bad++;
    if (!z) return;
    int g = z < 5 ? z : 5;
    int is_short = L < 2 * z + 2;                   /* theorem needs >= 2k+2 digits */
    if (!is_short) tested[g]++;
    for (int i = 1; i <= S[g]; i++) {
        L = step(a, L);
        if (a[0] == 0) {
            if (is_short) short_viol++; else viol[g]++;
            return;
        }
    }
}

int main(int argc, char **argv) {
    long long LIMIT = argc > 1 ? atoll(argv[1]) : 100000000LL;
    unsigned char m[MAXL];
    for (long long x = 1; x < LIMIT; x++) {
        int L = 0;
        for (long long y = x; y; y /= 10) m[L++] = y % 10;
        check(m, L);
    }
    printf("all m < %lld:\n  Lemma 1: %lld checked, %lld mismatches\n", LIMIT, lemma_n, lemma_bad);
    for (int g = 1; g <= 5; g++)
        printf("  k=%d%s: %lld cases, violations %lld\n", g, g == 5 ? "+" : "", tested[g], viol[g]);
    printf("  violations among numbers that are too short (< 2k+2 digits): %lld\n", short_viol);

    /* random long numbers with k forced trailing zeros, k = 1..30 */
    memset(tested, 0, sizeof tested);
    memset(viol, 0, sizeof viol);
    lemma_bad = lemma_n = 0;
    srand(12345);
    for (int t = 0; t < 2000000; t++) {
        int k = 1 + t % 30, L = 2 * k + 2 + rand() % 100;
        for (int i = 0; i < L; i++) m[i] = rand() % 10;
        for (int j = 0; j < k; j++) {
            int tot = j ? 9 : 10, lo = tot - 9;
            if (j == 0 && lo < 1) lo = 1;
            int hi = tot < 9 ? tot : 9, d = lo + rand() % (hi - lo + 1);
            m[L - 1 - j] = d;
            m[j] = tot - d;
        }
        check(m, L);
    }
    printf("random long numbers (k = 1..30):\n  Lemma 1: %lld checked, %lld mismatches\n", lemma_n, lemma_bad);
    for (int g = 1; g <= 5; g++)
        printf("  k=%d%s: %lld cases, violations %lld\n", g, g == 5 ? "+" : "", tested[g], viol[g]);
    return 0;
}
