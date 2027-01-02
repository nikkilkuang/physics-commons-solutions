/* Separate reviewer checker for PC-8513 (written from scratch; shares no code with the run).
 * Reads graph6 lines on stdin. For each graph:
 *   1. chromatic polynomial by a frontier dynamic programme over set partitions
 *      (counts a_k = #partitions of V into k nonempty independent sets; P = sum a_k (q)_k);
 *   2. rigorous test that all roots lie in |q|<25/6 and in |q-1|<25/7:
 *      exact integer Graeffe root squaring (GMP) and strict leading-coefficient dominance
 *      on the unit circle (Rouche). Undecided graphs are printed as "H g6 coeffs" for a
 *      second-stage certified root isolation in python-flint.
 * Mode "-p" prints every polynomial as "P g6 coeffs".
 * Summary line at the end: "S n m count pass hard" per (n,m).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

/* ---- minimal GMP ABI declarations (libgmp.so.10, no header on this host) ---- */
typedef unsigned long mp_limb_t;
typedef struct { int _mp_alloc; int _mp_size; mp_limb_t *_mp_d; } mpz_struct;
typedef mpz_struct mpz_t[1];
extern void __gmpz_init(mpz_struct *);
extern void __gmpz_set_si(mpz_struct *, long);
extern void __gmpz_set(mpz_struct *, const mpz_struct *);
extern void __gmpz_mul(mpz_struct *, const mpz_struct *, const mpz_struct *);
extern void __gmpz_mul_si(mpz_struct *, const mpz_struct *, long);
extern void __gmpz_add(mpz_struct *, const mpz_struct *, const mpz_struct *);
extern void __gmpz_sub(mpz_struct *, const mpz_struct *, const mpz_struct *);
extern void __gmpz_addmul(mpz_struct *, const mpz_struct *, const mpz_struct *);
extern void __gmpz_submul(mpz_struct *, const mpz_struct *, const mpz_struct *);
extern void __gmpz_abs(mpz_struct *, const mpz_struct *);
extern int __gmpz_cmp(const mpz_struct *, const mpz_struct *);
extern void __gmpz_ui_pow_ui(mpz_struct *, unsigned long, unsigned long);
#define SGN(z) ((z)->_mp_size < 0 ? -1 : (z)->_mp_size > 0)

#define MAXN 20
typedef __int128 i128;

static int N; static uint32_t adj[MAXN]; static int M;

static int parse_g6(const char *s) {
    int n = s[0] - 63; if (n < 1 || n > MAXN) return -1;
    N = n; M = 0; memset(adj, 0, sizeof adj);
    int bit = 0; const char *p = s + 1;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        int c = p[bit / 6] - 63; if (c < 0 || c > 63) return -1;
        if ((c >> (5 - bit % 6)) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; M++; }
        bit++;
    }
    return 0;
}

/* ---------------- frontier DP ---------------- */
#define HBITS 16
#define HCAP (1u << HBITS)
#define SMAX 40000
typedef struct { uint64_t key[SMAX]; uint64_t cnt[SMAX][MAXN + 1]; int n; uint32_t hidx[HCAP]; uint32_t hst[HCAP]; uint32_t stamp; } tab;
static tab *TA, *TB;
static long long maxstates = 0; static int maxwidth = 0;

static inline int tget(tab *T, uint64_t key) {
    uint32_t i = (uint32_t)((key * 0x9E3779B97F4A7C15ull) >> (64 - HBITS));
    for (;;) {
        if (T->hst[i] != T->stamp) { T->hst[i] = T->stamp; int s = T->n++; if (s >= SMAX) { fprintf(stderr, "too many states\n"); exit(3); }
            T->hidx[i] = s; T->key[s] = key; memset(T->cnt[s], 0, sizeof(uint64_t) * (N + 1)); return s; }
        if (T->key[T->hidx[i]] == key) return T->hidx[i];
        i = (i + 1) & (HCAP - 1);
    }
}
static void treset(tab *T) { T->n = 0; T->stamp++; if (T->stamp == 0) { memset(T->hst, 0, sizeof T->hst); T->stamp = 1; } }

/* returns a_k in a[0..N] */
static void partitions(uint64_t *a) {
    static const double bell[17] = {1,1,2,5,15,52,203,877,4140,21147,115975,678570,4213597,27644437,190899322,1382958545,10480142147.0};
    int order[MAXN], bestorder[MAXN]; uint32_t vis = 0; int fr[MAXN], w = 0; double bestcost = 1e300;
    for (int st0 = 0; st0 < N; st0++) {
        vis = 0; double cost = 0;
        for (int s = 0; s < N; s++) {
            int best = -1, bw = 99, bt = -1;
            for (int v = 0; v < N; v++) if (!(vis >> v & 1)) {
                if (s == 0 && v != st0) continue;
                uint32_t nv = vis | 1u << v; int cw = 0;
                for (int u = 0; u < N; u++) if ((nv >> u & 1) && (adj[u] & ~nv)) cw++;
                int tie = __builtin_popcount(adj[v] & vis);
                if (cw < bw || (cw == bw && tie > bt)) { bw = cw; best = v; bt = tie; }
            }
            order[s] = best; vis |= 1u << best; cost += bell[bw > 16 ? 16 : bw];
        }
        if (cost < bestcost) { bestcost = cost; memcpy(bestorder, order, sizeof order); }
    }
    memcpy(order, bestorder, sizeof order); vis = 0;
    treset(TA); { int s0 = tget(TA, 0); TA->cnt[s0][0] = 1; }
    vis = 0; w = 0;
    for (int s = 0; s < N; s++) {
        int v = order[s]; uint32_t nvis = vis | 1u << v;
        int keep[MAXN], nk = 0; for (int i = 0; i < w; i++) if (adj[fr[i]] & ~nvis) keep[nk++] = i;
        int vstays = (adj[v] & ~nvis) != 0;
        int nfr[MAXN], nw = 0; for (int i = 0; i < nk; i++) nfr[nw++] = fr[keep[i]]; if (vstays) nfr[nw++] = v;
        uint32_t adjpos = 0; for (int i = 0; i < w; i++) if (adj[v] >> fr[i] & 1) adjpos |= 1u << i;
        treset(TB);
        int tmax = s; /* closed classes so far <= s */
        for (int st = 0; st < TA->n; st++) {
            uint64_t key = TA->key[st]; uint64_t *cnt = TA->cnt[st];
            int lab[MAXN], k = 0; for (int i = 0; i < w; i++) { lab[i] = (int)((key >> (4 * i)) & 15); if (lab[i] + 1 > k) k = lab[i] + 1; }
            uint32_t forb = 0; for (int i = 0; i < w; i++) if (adjpos >> i & 1) forb |= 1u << lab[i];
            uint32_t keptpresent = 0; for (int i = 0; i < nk; i++) keptpresent |= 1u << lab[keep[i]];
            for (int c = 0; c <= k; c++) {
                if (c < k && (forb >> c & 1)) continue;
                uint32_t present = keptpresent | (vstays ? 1u << c : 0);
                int classes_before = (c == k) ? k + 1 : k;
                int closing = classes_before - __builtin_popcount(present);
                int map[MAXN + 2]; for (int i = 0; i <= k; i++) map[i] = -1; int nl = 0; uint64_t nkey = 0;
                for (int i = 0; i < nw; i++) { int L = (i < nk) ? lab[keep[i]] : c; if (map[L] < 0) map[L] = nl++; nkey |= (uint64_t)map[L] << (4 * i); }
                int f = tget(TB, nkey); uint64_t *fc = TB->cnt[f];
                int tlim = tmax; if (tlim > N - closing) tlim = N - closing;
                if (c < k) { for (int t = 0; t <= tlim; t++) fc[t + closing] += cnt[t]; }
                else { for (int t = 0; t <= tlim; t++) { uint64_t x = cnt[t]; fc[t + closing] += x; if (t > 0) fc[t - 1 + closing] += x * (uint64_t)t; } }
            }
        }
        tab *tt = TA; TA = TB; TB = tt;
        for (int i = 0; i < nw; i++) fr[i] = nfr[i];
        w = nw; vis = nvis;
        if (w > 15) { fprintf(stderr, "frontier too wide\n"); exit(4); }
        if (w > maxwidth) maxwidth = w; if (TA->n > maxstates) maxstates = TA->n;
    }
    if (TA->n != 1 || TA->key[0] != 0) { fprintf(stderr, "bad final state\n"); exit(5); }
    for (int t = 0; t <= N; t++) a[t] = TA->cnt[0][t];
}

/* monomial coefficients c[0..N] from falling-factorial counts */
static int to_monomial(const uint64_t *a, long long *c) {
    i128 R[MAXN + 2]; memset(R, 0, sizeof R); R[0] = (i128)a[N]; int deg = 0;
    for (int k = N - 1; k >= 0; k--) { /* R = R*(q-k) + a_k */
        i128 S[MAXN + 2]; memset(S, 0, sizeof S);
        for (int i = 0; i <= deg; i++) { S[i + 1] += R[i]; S[i] -= (i128)k * R[i]; }
        deg++; S[0] += (i128)a[k]; memcpy(R, S, sizeof S);
    }
    for (int i = 0; i <= N; i++) { if (R[i] > (i128)INT64_MAX || R[i] < -(i128)INT64_MAX) return -1; c[i] = (long long)R[i]; }
    return 0;
}

/* ---------------- Graeffe dominance test ---------------- */
static mpz_t G[2][MAXN + 1], tmp, sumabs, ab;
/* all roots of p (coeffs c[0..d], integer) in open disk |q-cen| < a/b ? 1 = certified, 0 = undecided */
static int disk_test(const long long *c, int d, int cen, int a, int b, int steps) {
    /* Taylor shift by cen (cen in {0,1}) */
    i128 t[MAXN + 1]; for (int i = 0; i <= d; i++) t[i] = c[i];
    if (cen) for (int i = 0; i < d; i++) for (int j = d - 1; j >= i; j--) t[j] += t[j + 1];
    /* strip roots at the centre (w=0), which are inside */
    int lo = 0; while (lo < d && t[lo] == 0) lo++;
    int D = d - lo; if (D == 0) return 1;
    for (int i = 0; i <= D; i++) {
        /* h_i = t[lo+i] * a^(lo+i) * b^(d-lo-i); common factor a^lo dropped */
        __gmpz_ui_pow_ui(G[0][i], (unsigned long)a, (unsigned long)i);
        __gmpz_ui_pow_ui(tmp, (unsigned long)b, (unsigned long)(D - i));
        __gmpz_mul(G[0][i], G[0][i], tmp);
        long long lw = (long long)(t[lo + i]);
        __gmpz_mul_si(G[0][i], G[0][i], (long)lw);
        if (t[lo + i] != (i128)lw) { fprintf(stderr, "shift overflow2\n"); exit(6); }
    }
    int cur = 0;
    for (int s = 0; ; s++) {
        __gmpz_set_si(sumabs, 0);
        for (int i = 0; i < D; i++) { __gmpz_abs(ab, G[cur][i]); __gmpz_add(sumabs, sumabs, ab); }
        __gmpz_abs(ab, G[cur][D]);
        if (__gmpz_cmp(ab, sumabs) > 0) return 1;
        if (s == steps) return 0;
        /* g(y) = E(y)^2 - y O(y)^2 where h(w)=E(w^2)+wO(w^2); coefficient k of g:
           sum_{i+j=2k} (-1)^i h_i h_j  (i,j in 0..D) times (-1)^k ... sign irrelevant for dominance per coefficient? no: keep exact */
        int nx = 1 - cur;
        for (int k = 0; k <= D; k++) {
            __gmpz_set_si(G[nx][k], 0);
            for (int i = 0; i <= D; i++) { int j = 2 * k - i; if (j < 0 || j > D) continue;
                if (i & 1) __gmpz_submul(G[nx][k], G[cur][i], G[cur][j]); else __gmpz_addmul(G[nx][k], G[cur][i], G[cur][j]); }
        }
        cur = nx;
    }
}

int main(int argc, char **argv) {
    int printall = (argc > 1 && strcmp(argv[1], "-p") == 0);
    int steps = 7;
    TA = calloc(1, sizeof(tab)); TB = calloc(1, sizeof(tab)); TA->stamp = TB->stamp = 1;
    for (int x = 0; x < 2; x++) for (int i = 0; i <= MAXN; i++) __gmpz_init(G[x][i]);
    __gmpz_init(tmp); __gmpz_init(sumabs); __gmpz_init(ab);
    static long long cntnm[MAXN + 1][100], passnm[MAXN + 1][100], hardnm[MAXN + 1][100];
    char line[256];
    if (argc > 1 && strcmp(argv[1], "-c") == 0) { /* polynomial test mode: "d c0 ... cd" per line */
        int d; while (scanf("%d", &d) == 1) { long long c[MAXN + 1]; for (int i = 0; i <= d; i++) if (scanf("%lld", &c[i]) != 1) return 9;
            printf("%d %d\n", disk_test(c, d, 0, 25, 6, steps), disk_test(c, d, 1, 25, 7, steps)); }
        return 0; }
    while (fgets(line, sizeof line, stdin)) {
        int L = strlen(line); while (L && (line[L - 1] == '\n' || line[L - 1] == '\r')) line[--L] = 0;
        if (!L) continue;
        if (parse_g6(line)) { fprintf(stderr, "bad g6 %s\n", line); return 2; }
        uint64_t a[MAXN + 1]; long long c[MAXN + 1];
        partitions(a);
        if (to_monomial(a, c)) { fprintf(stderr, "coef overflow %s\n", line); return 7; }
        if (c[N] != 1 || (N >= 1 && c[N - 1] != -M)) { fprintf(stderr, "lead check fail %s\n", line); return 8; }
        cntnm[N][M]++;
        if (printall) { printf("P %s", line); for (int i = 0; i <= N; i++) printf(" %lld", c[i]); printf("\n"); continue; }
        int ok = disk_test(c, N, 0, 25, 6, steps) && disk_test(c, N, 1, 25, 7, steps);
        if (ok) passnm[N][M]++;
        else { hardnm[N][M]++; printf("H %s", line); for (int i = 0; i <= N; i++) printf(" %lld", c[i]); printf("\n"); }
    }
    for (int n = 0; n <= MAXN; n++) for (int m = 0; m < 100; m++) if (cntnm[n][m])
        printf("S %d %d %lld %lld %lld\n", n, m, cntnm[n][m], passnm[n][m], hardnm[n][m]);
    fprintf(stderr, "maxwidth %d maxstates %lld\n", maxwidth, maxstates);
    return 0;
}
