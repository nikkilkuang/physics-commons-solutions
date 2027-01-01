/* Population dynamics kernel for the rotationally invariant m=1 (tree-reconstruction) cavity equations of the
 * biased continuous coloring problem, eq. (Reconstruction_BP_II) of arXiv:2109.13645:
 *    nu(a) = (1/Z) n prod_{k=1}^d H_{j_k}(a-b_k),   H_j(a) = sum_b f(b-a) nu_j(b),   d~Poisson(2 alpha), b_k ~ n f.
 * Population: U messages stored as H (convolved, doubled so that a cyclic shift is a pointer offset).
 * Cache blocking: output group g (W elements) reads its messages from input window g; outputs are dealt evenly over all
 * windows ("perfect shuffle"), so any two members of a window come from (almost always) different groups.
 */
#include <stdint.h>
#include <math.h>
#include <string.h>
#include <stdlib.h>

static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t splitmix(uint64_t *x) {
  uint64_t z = (*x += 0x9e3779b97f4a7c15ULL);
  z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
  z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
  return z ^ (z >> 31);
}
typedef struct { uint64_t s0, s1, s2, s3; } rng_t;
static inline void rng_init(rng_t *r, uint64_t seed, uint64_t t, uint64_t i) {
  uint64_t x = seed * 0xD1342543DE82EF95ULL + 0x632BE59BD9B4E019ULL;
  x ^= splitmix(&x) + t * 0xA0761D6478BD642FULL;
  x ^= splitmix(&x) + i * 0xE7037ED1A0B428DBULL;
  r->s0 = splitmix(&x); r->s1 = splitmix(&x); r->s2 = splitmix(&x); r->s3 = splitmix(&x);
}
static inline uint64_t rng_next(rng_t *r) { /* xoshiro256++ */
  const uint64_t result = rotl(r->s0 + r->s3, 23) + r->s0, t = r->s1 << 17;
  r->s2 ^= r->s0; r->s3 ^= r->s1; r->s1 ^= r->s2; r->s0 ^= r->s3; r->s2 ^= t; r->s3 = rotl(r->s3, 45);
  return result;
}

#define GT 4096
#ifndef PMAX
#define PMAX 4096   /* largest number of angle bins; all fixed-size arrays below are sized by it (compile with -DPMAX=8192 for p = 6400) */
#endif
#define NBM (PMAX / 16 + 4)
#define BL 128

typedef float v16 __attribute__((vector_size(64), aligned(4)));
static inline v16 ld(const float *p) { return *(const v16 *)p; }
typedef int32_t i16v __attribute__((vector_size(64), aligned(4)));
static inline v16 splat(float x) { return (v16){x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x}; }
/* natural log of 16 positive normal floats (Cephes logf polynomial, relative error ~1e-7) */
static inline v16 vlog(v16 x) {
  i16v ix = (i16v)x; i16v e = (ix >> 23) - 126; v16 m = (v16)((ix & 0x007fffff) | 0x3f000000); /* m in [0.5,1) */
  i16v mask = m < splat(0.707106781186547524f); v16 ef = __builtin_convertvector(e + mask, v16);
  v16 add = (v16)((i16v)m & mask); v16 z = (m - splat(1.f)) + add; v16 z2 = z * z;
  v16 y = splat(7.0376836292e-2f); y = y * z + splat(-1.1514610310e-1f); y = y * z + splat(1.1676998740e-1f); y = y * z + splat(-1.2420140846e-1f);
  y = y * z + splat(1.4249322787e-1f); y = y * z + splat(-1.6668057665e-1f); y = y * z + splat(2.0000714765e-1f); y = y * z + splat(-2.4999993993e-1f);
  y = y * z + splat(3.3333331174e-1f); y = y * z * z2; y = y + ef * splat(-2.12194440e-4f) - splat(0.5f) * z2;
  return z + y + ef * splat(0.693359375f);
}

/* build the guide table for the inverse cdf of |b| in 1..p/2 (cdf in units of 2^32) */
typedef struct { uint64_t cdf[PMAX / 2 + 2]; uint16_t guide[GT]; int nb; } invcdf_t;


/* stats: [0] sum log Z_i, [1] sum log Z_ij, [2] sum <cos>, [3] sum <cos>^2+<sin>^2, [4] count, [5] sum (logZi)^2,
 *        [6] sum (logZij)^2, [7] failures, [8] sum q^2, [10] sum (q with one more message - q), [11] active blocks, [12] active bins
 * Row layout: Ls = row stride (multiple of 16, >= 2p+16), content H[i mod p].  Block skipping: after the first K1 messages, 16-bin blocks
 * whose maximum is below THR*(global maximum) are dropped; bins with nu<THRB are skipped in the convolution. */
#define THR 1e-12f
#define THRB 1e-8f
#define K1 16
/* 0 (default): the messages entering one vertex, its Ke test edges and its G pair are distinct members of the window (no O(1/W) bias);
 * 1: drawn with replacement (kernel used before 2026-12-31 08:00 UTC; bias about +10/W in alpha_d, -0.9/W in Sigma_d). */
int pd_with_replacement = 0;
/* bl_step: pd_step plus the low-variance pieces of the functional B[D] for the NEW population:
 * st[9]: entropy of the new message; st[14]: I1=n sum_b H log H; st[15]: n sum_a C log C with C(a)=sum_r nu_i(r) H_j(r+a), j a new message of the previous output group (disjoint ancestors);
 * st[16]: number of pairs; st[17]: sum of (I1_i+I1_j-L_ij)^2; st[18]: sum of (I1_i+I1_j-L_ij); st[19]: sum of (entropy)^2;  G2acc: sum over pairs of log C(a). */
long bl_step(const float *restrict Hin, float *restrict Hout, long U, int W, int p, int Ls,
             const float *restrict f, const double *restrict fcdf /* cdf of |b|, index 0..p/2 */,
             const double *restrict dcdf /* poisson cdf */, int dmax, uint64_t seed, uint64_t t,
             long g0, long g1, double *restrict stats, double *restrict nubar, int stratify, int Ke, int gs, double *restrict Gacc, double *restrict G2acc) {
  const int half = p / 2, NB = (p + 15) / 16; const long G = U / W;
  if (p > PMAX || p < 4 || p % 2 || Ls < 2 * p + 16 || Ke > 32 || W < 1 || (W & (W - 1))) return -1;   /* outside the range of the fixed-size arrays */
  invcdf_t *T = (invcdf_t *)malloc(sizeof(invcdf_t));
  for (int b = 0; b <= half; b++) T->cdf[b] = (uint64_t)(fcdf[b] * 4294967296.0 + 0.5);
  T->cdf[half] = 4294967296ULL;
  { int b = 0; for (int k = 0; k < GT; k++) { uint64_t u = ((uint64_t)k) << 20; while (T->cdf[b] <= u) b++; T->guide[k] = b; } }
  float cosv[PMAX + 64] __attribute__((aligned(64))) = {0}, sinv[PMAX + 64] __attribute__((aligned(64))) = {0};
  for (int a = 0; a < p; a++) { cosv[a] = cosf(2 * M_PI * a / p); sinv[a] = sinf(2 * M_PI * a / p); }
  float f2[2 * PMAX + 128] __attribute__((aligned(64))); for (int i = 0; i < 2 * p + 32; i++) f2[i] = f[i % p];
  float prod[PMAX + 64] __attribute__((aligned(64))), tmp[PMAX + 64] __attribute__((aligned(64)));
  const float *ptr[640]; double st[24] = {0}; long ng = 0; double *I1g = (double *)calloc(2 * W, sizeof(double));
  for (long g = g0; g < g1; g++) {
    const float *win = Hin + g * (long)W * Ls;
    rng_t Rg; rng_init(&Rg, seed ^ 0x5851F42D4C957F2DULL, t, (uint64_t)g);
    const uint32_t Ag = ((uint32_t)rng_next(&Rg)) | 1u, Bg = (uint32_t)(rng_next(&Rg) >> 32);
    v16 Gl[NBM]; for (int B = 0; B < NB; B++) Gl[B] = (v16){0};
    v16 Gm[NBM]; for (int B = 0; B < NB; B++) Gm[B] = (v16){0};
    for (int r = 0; r < W; r++) {
      long i = g * W + r;
      rng_t R; rng_init(&R, seed, t, (uint64_t)i);
      double u = (rng_next(&R) >> 11) * 0x1.0p-53;
      if (stratify) { long rp = (long)((Ag * (uint32_t)r + Bg) & (uint32_t)(W - 1)); u = ((double)(rp * G + g) + u) / (double)U; }
      int d = 0; { int lo = 0, hi = dmax; while (lo < hi) { int mid = (lo + hi) >> 1; if (dcdf[mid] > u) hi = mid; else lo = mid + 1; } d = lo; }
      if (d > 600) d = 600;
      const uint64_t jr = rng_next(&R); const uint32_t js = (uint32_t)(jr >> 32), jt = ((uint32_t)jr) | 1u;   /* distinct messages: rows js + k*jt mod W, jt odd, W a power of 2 */
      for (int k = 0; k < d + Ke; k++) {
        uint64_t x = rng_next(&R); uint64_t ub = x >> 32; uint32_t lo = (uint32_t)x;
        int b = T->guide[ub >> 20]; while (T->cdf[b] <= ub) b++;
        if (lo & 1u) b = p - b; if (b == p) b = 0;
        uint32_t j = pd_with_replacement ? (uint32_t)(((uint64_t)(lo >> 1) * (uint64_t)W) >> 31) : ((js + (uint32_t)k * jt) & (uint32_t)(W - 1));
        ptr[k] = win + (long)j * Ls + (p - b);
      }
      v16 *P = (v16 *)prod; int blk[NBM], nb = NB; const int k1 = d < K1 ? d : K1;
      for (int B = 0; B < NB; B++) { v16 v = {1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1}; const int o = 16 * B;
        for (int k = 0; k < k1; k++) v *= ld(ptr[k] + o);
        P[B] = v; blk[B] = B; }
      for (int a = p; a < 16 * NB; a++) prod[a] = 0.f;
      if (d > K1) {
        float bm[NBM], gm = 0.f;
        for (int B = 0; B < NB; B++) { float m = 0.f; const float *q = prod + 16 * B; for (int l = 0; l < 16; l++) m = q[l] > m ? q[l] : m; bm[B] = m; if (m > gm) gm = m; }
        nb = 0; for (int B = 0; B < NB; B++) if (bm[B] > THR * gm) blk[nb++] = B; else P[B] = (v16){0};
        for (int z = 0; z < nb; z++) { const int o = 16 * blk[z]; v16 v = P[blk[z]]; int k = K1;
          for (; k + 4 <= d; k += 4) v *= (ld(ptr[k] + o) * ld(ptr[k + 1] + o)) * (ld(ptr[k + 2] + o) * ld(ptr[k + 3] + o));
          for (; k < d; k++) v *= ld(ptr[k] + o);
          P[blk[z]] = v; }
      }
      v16 sv = {0}; for (int z = 0; z < nb; z++) sv += P[blk[z]];
      float S = 0.f; for (int l = 0; l < 16; l++) S += sv[l];
      if (!(S > 1e-30f) || !(S < 1e30f)) { st[7] += 1; for (int a = 0; a < 16 * NB; a++) prod[a] = 0.f; prod[0] = 1.f; S = 1.f; nb = 1; blk[0] = 0; }
      const float iS = 1.f / S; const v16 iv = {iS,iS,iS,iS,iS,iS,iS,iS,iS,iS,iS,iS,iS,iS,iS,iS};
      v16 cv = {0}, svn = {0};
      for (int z = 0; z < nb; z++) { const int B = blk[z]; P[B] *= iv; cv += P[B] * ld(cosv + 16 * B); svn += P[B] * ld(sinv + 16 * B); }
      float c = 0.f, s = 0.f; for (int l = 0; l < 16; l++) { c += cv[l]; s += svn[l]; }
      double lz = log((double)S / p), le = 0, dq = 0, q = (double)c * c + (double)s * s;
      for (int e = 0; e < Ke; e++) { const float *he = ptr[d + e]; v16 z0 = {0}, z1 = {0}, z2 = {0};
        for (int z = 0; z < nb; z++) { const int B = blk[z]; const v16 v = P[B] * ld(he + 16 * B); z0 += v; z1 += v * ld(cosv + 16 * B); z2 += v * ld(sinv + 16 * B); }
        float ze = 0.f, ce = 0.f, se = 0.f; for (int l = 0; l < 16; l++) { ze += z0[l]; ce += z1[l]; se += z2[l]; }
        if (ze > 0) { le += log((double)ze); dq += ((double)ce * ce + (double)se * se) / ((double)ze * ze); } else { le += -50.0; st[7] += 1; } }
      if (Ke > 0) { le /= Ke; dq = dq / Ke - q; }
      st[0] += lz; st[1] += le; st[2] += c; st[3] += q; st[4] += 1; st[5] += lz * lz; st[6] += le * le; st[8] += q * q; st[10] += dq; st[11] += nb;
      if (nubar) for (int a = 0; a < p; a++) nubar[a] += prod[a];
      /* convolution: H[a] = sum_b nu[b] f[(a-b) mod p] (f symmetric), only over bins with nu>THRB */
      long pos = (i % G) * W + i / G; float *o = Hout + pos * Ls; v16 *Q = (v16 *)tmp; for (int B = 0; B < NB; B++) Q[B] = (v16){0};
      int bl[PMAX + 64]; int nbin = 0;
      for (int z = 0; z < nb; z++) for (int l = 0; l < 16; l++) { const int a = 16 * blk[z] + l; if (prod[a] > THRB) bl[nbin++] = a; }
      st[12] += nbin; int z = 0;
      for (; z + 4 <= nbin; z += 4) { const float x0 = prod[bl[z]], x1 = prod[bl[z+1]], x2 = prod[bl[z+2]], x3 = prod[bl[z+3]];
        const float *g0_ = f2 + p - bl[z], *g1_ = f2 + p - bl[z+1], *g2_ = f2 + p - bl[z+2], *g3_ = f2 + p - bl[z+3];
        for (int B = 0; B < NB; B++) Q[B] += x0 * ld(g0_ + 16 * B) + x1 * ld(g1_ + 16 * B) + x2 * ld(g2_ + 16 * B) + x3 * ld(g3_ + 16 * B); }
      for (; z < nbin; z++) { const float x0 = prod[bl[z]]; const float *g0_ = f2 + p - bl[z]; for (int B = 0; B < NB; B++) Q[B] += x0 * ld(g0_ + 16 * B); }
      { v16 h = {0}; for (int z2 = 0; z2 < nb; z2++) { const v16 v = P[blk[z2]]; h += v * vlog(v + splat(1e-30f)); } float hs = 0.f; for (int l = 0; l < 16; l++) hs += h[l]; st[9] -= hs; st[19] += (double)hs * hs;
        v16 k1v = {0}; for (int a = p; a < 16 * NB; a++) tmp[a] = 0.f; for (int B = 0; B < NB; B++) k1v += Q[B] * vlog(Q[B] + splat(1e-30f)); float ks_ = 0.f; for (int l = 0; l < 16; l++) ks_ += k1v[l]; I1g[W + r] = (double)ks_ / p; st[14] += (double)ks_ / p; }
      if (g > g0 && gs > 0 && r % gs == 0) { long i2 = i - W; const float *hj = Hout + ((i2 % G) * W + i2 / G) * Ls; int y = 0; v16 C[NBM]; for (int B = 0; B < NB; B++) C[B] = splat(1e-30f);
        for (; y + 4 <= nbin; y += 4) { const float *h0 = hj + bl[y], *h1 = hj + bl[y+1], *h2 = hj + bl[y+2], *h3 = hj + bl[y+3]; const float x0 = prod[bl[y]], x1 = prod[bl[y+1]], x2 = prod[bl[y+2]], x3 = prod[bl[y+3]];
          for (int B = 0; B < NB; B++) C[B] += x0 * ld(h0 + 16 * B) + x1 * ld(h1 + 16 * B) + x2 * ld(h2 + 16 * B) + x3 * ld(h3 + 16 * B); }
        for (; y < nbin; y++) { const float *h0 = hj + bl[y]; const float x0 = prod[bl[y]]; for (int B = 0; B < NB; B++) C[B] += x0 * ld(h0 + 16 * B); }
        double L_ = 0; for (int B = 0; B < NB; B++) { v16 lc = vlog(C[B]); Gm[B] += lc; v16 w = C[B] * lc; int lim = p - 16 * B < 16 ? p - 16 * B : 16; for (int l = 0; l < lim; l++) L_ += w[l]; }
        L_ /= p; double x = I1g[r] + I1g[W + r] - L_; st[15] += L_; st[16] += 1; st[17] += x * x; st[18] += x; }
      if (gs > 0 && r % gs == 0) { /* G(a) = E log sum_r nu_i(r) H_j(r+a), j an independent message of the same window */
        v16 C[NBM]; for (int B = 0; B < NB; B++) C[B] = splat(1e-30f);
        const float *hj = win + (pd_with_replacement ? (long)((rng_next(&R) >> 32) * (uint64_t)W >> 32) : (long)((js + (uint32_t)(d + Ke) * jt) & (uint32_t)(W - 1))) * Ls; int y = 0;
        for (; y + 4 <= nbin; y += 4) { const float *h0 = hj + bl[y], *h1 = hj + bl[y+1], *h2 = hj + bl[y+2], *h3 = hj + bl[y+3];
          const float x0 = prod[bl[y]], x1 = prod[bl[y+1]], x2 = prod[bl[y+2]], x3 = prod[bl[y+3]];
          for (int B = 0; B < NB; B++) C[B] += x0 * ld(h0 + 16 * B) + x1 * ld(h1 + 16 * B) + x2 * ld(h2 + 16 * B) + x3 * ld(h3 + 16 * B); }
        for (; y < nbin; y++) { const float *h0 = hj + bl[y]; const float x0 = prod[bl[y]]; for (int B = 0; B < NB; B++) C[B] += x0 * ld(h0 + 16 * B); }
        for (int B = 0; B < NB; B++) Gl[B] += vlog(C[B]);
        ng++;
      }
      memcpy(o, tmp, sizeof(float) * p); memcpy(o + p, tmp, sizeof(float) * p); { int L = Ls - 2 * p; memcpy(o + 2 * p, tmp, sizeof(float) * (L < p ? L : p)); }
    }
    for (int r = 0; r < W; r++) I1g[r] = I1g[W + r];
    if (gs > 0) { const float *q2 = (const float *)Gm; for (int a = 0; a < p; a++) G2acc[a] += q2[a]; }
    if (gs > 0) { const float *q = (const float *)Gl; for (int a = 0; a < p; a++) Gacc[a] += q[a]; }
  }
  st[13] = ng;
  for (int k = 0; k < 24; k++) stats[k] += st[k];
  free(T); free(I1g);
  return 0;
}

/* fill population with the convolution of a single message nu0 (planted init: delta at 0) */
void pd_fill(float *H, long U, int p, int Ls, const float *h0) {
  for (long i = 0; i < U; i++) for (int a = 0; a < Ls; a++) H[i * Ls + a] = h0[a % p];
}
