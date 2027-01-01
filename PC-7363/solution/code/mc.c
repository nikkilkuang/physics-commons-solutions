/* Zero-temperature heat-bath Monte Carlo of the biased continuous coloring on a planted Erdos-Renyi graph with random shifts (Sec. 3.2 of 2109.13645).
 * Gauge: planted configuration x=0, shift w_ij ~ n f on every edge; weight f(x_i-x_j-w_ij). Output: overlap sqrt(<cos>^2+<sin>^2) at given sweeps. */
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef float v16 __attribute__((vector_size(64), aligned(4)));
static uint64_t s[4];
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t nx(void) { uint64_t r = rotl(s[0] + s[3], 23) + s[0], t = s[1] << 17; s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl(s[3], 45); return r; }
static inline double u01(void) { return (nx() >> 11) * 0x1.0p-53; }
/* returns 0; q[0..nt-1] overlap after times[k] sweeps; viol = number of violated edges at the end */
int mc_run(int N, long M, int p, const double *f, uint64_t seed, int nt, const long *times, double *q, long *viol) {
  uint64_t x0 = seed * 0x9e3779b97f4a7c15ULL + 1; for (int i = 0; i < 4; i++) { x0 ^= x0 >> 30; x0 *= 0xbf58476d1ce4e5b9ULL; x0 ^= x0 >> 27; x0 += 0x94d049bb133111ebULL; s[i] = x0; } for (int i = 0; i < 50; i++) nx();
  int *ei = malloc(M * 4), *ej = malloc(M * 4), *deg = calloc(N + 1, 4); short *w = malloc(M * 2); double *cdf = malloc(p * 8), c = 0;
  for (int a = 0; a < p; a++) { c += f[a] / p; cdf[a] = c; }
  for (long m = 0; m < M; m++) { int i = u01() * N, j = u01() * N; while (j == i) j = u01() * N; ei[m] = i; ej[m] = j; deg[i]++; deg[j]++; double u = u01() * c; int a = 0; while (cdf[a] <= u && a < p - 1) a++; w[m] = a; }
  long *st = malloc((N + 1) * 8); st[0] = 0; for (int i = 0; i < N; i++) st[i + 1] = st[i] + deg[i]; long *pos = malloc(N * 8); memcpy(pos, st, N * 8); int *nb = malloc(2 * M * 4); short *sh = malloc(2 * M * 2);
  for (long m = 0; m < M; m++) { long a = pos[ei[m]]++; nb[a] = ej[m]; sh[a] = w[m]; a = pos[ej[m]]++; nb[a] = ei[m]; sh[a] = (p - w[m]) % p; } /* site i: f(x_i-x_j-w); site j: f(x_j-x_i+w) */
  float *f2 = malloc((2 * p + 32) * 4); for (int a = 0; a < 2 * p + 32; a++) f2[a] = f[a % p];
  int *x = calloc(N, 4); const int NB = (p + 15) / 16; v16 P[64]; long t = 0; double cs[4096], sn[4096]; for (int a = 0; a < p; a++) { cs[a] = cos(2 * M_PI * a / p); sn[a] = sin(2 * M_PI * a / p); }
  for (int k = 0; k < nt; k++) { for (; t < times[k]; t++) for (int r = 0; r < N; r++) { int i = u01() * N;
        for (int B = 0; B < NB; B++) P[B] = (v16){1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1};
        for (long e = st[i]; e < st[i + 1]; e++) { int o = p - (x[nb[e]] + sh[e]) % p; const float *g = f2 + o; for (int B = 0; B < NB; B++) P[B] *= *(const v16 *)(g + 16 * B); } /* f[(a-x_j-w) mod p] */
        const float *W = (const float *)P; double S = 0; for (int a = 0; a < p; a++) S += W[a]; double u = u01() * S; int a = 0; double y = W[0]; while (y <= u && a < p - 1) y += W[++a]; while (W[a] <= 0 && a > 0) a--; x[i] = a; }
    double C = 0, D = 0; for (int i = 0; i < N; i++) { C += cs[x[i]]; D += sn[x[i]]; } q[k] = sqrt(C * C + D * D) / N; }
  long v = 0; for (long m = 0; m < M; m++) { int a = ((x[ei[m]] - x[ej[m]] - w[m]) % p + 2 * p) % p; if (f[a] <= 0) v++; } *viol = v;
  free(ei); free(ej); free(deg); free(w); free(cdf); free(st); free(pos); free(nb); free(sh); free(f2); free(x); return 0;
}
