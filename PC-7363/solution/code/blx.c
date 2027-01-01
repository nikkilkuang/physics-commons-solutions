/* One generation of the recursion in which every incoming message is replaced, with probability eps, by one from a second population Hx (perturbation of the messages of one generation; used by fullgrad.py for the implicit part of dB_l/df).
 * Same conventions, random numbers and approximations as bl_step in bl.c (included for its helpers); the choice between Hin and Hx uses a separate random stream, so two calls with the same (seed, t) and different Hx see the same tree.
 * Hout: new messages (convolved with f), may be NULL.  Gacc[a] += sum over ngp partners of log sum_r nu_i(r) H_j(r+a), H_j a message of the window of Hin that does not enter nu_i.  Returns the number of terms, -1 if the arrays are too small. */
#include "bl.c"
long blx_step(const float *restrict Hin, const float *restrict Hx, double eps, float *restrict Hout, long U, int W, int p, int Ls, const float *restrict f, const double *restrict fcdf,
              const double *restrict dcdf, int dmax, uint64_t seed, uint64_t t, int ngp, double *restrict Gacc, double *restrict stats) {
  const int half = p / 2, NB = (p + 15) / 16; const long G = U / W; long ng = 0;
  if (p > PMAX || p < 4 || p % 2 || Ls < 2 * p + 16 || ngp > 32 || W < 1 || (W & (W - 1))) return -1;
  invcdf_t *T = (invcdf_t *)malloc(sizeof(invcdf_t));
  for (int b = 0; b <= half; b++) T->cdf[b] = (uint64_t)(fcdf[b] * 4294967296.0 + 0.5);
  T->cdf[half] = 4294967296ULL;
  { int b = 0; for (int k = 0; k < GT; k++) { uint64_t u = ((uint64_t)k) << 20; while (T->cdf[b] <= u) b++; T->guide[k] = b; } }
  float cosv[PMAX + 64] __attribute__((aligned(64))) = {0}, sinv[PMAX + 64] __attribute__((aligned(64))) = {0};
  for (int a = 0; a < p; a++) { cosv[a] = cosf(2 * M_PI * a / p); sinv[a] = sinf(2 * M_PI * a / p); }
  float f2[2 * PMAX + 128] __attribute__((aligned(64))); for (int i = 0; i < 2 * p + 32; i++) f2[i] = f[i % p];
  float prod[PMAX + 64] __attribute__((aligned(64))), tmp[PMAX + 64] __attribute__((aligned(64))); const float *ptr[700];
  for (long g = 0; g < G; g++) {
    const float *win = Hin + g * (long)W * Ls, *winx = Hx ? Hx + g * (long)W * Ls : win;
    rng_t Rg; rng_init(&Rg, seed ^ 0x5851F42D4C957F2DULL, t, (uint64_t)g);
    const uint32_t Ag = ((uint32_t)rng_next(&Rg)) | 1u, Bg = (uint32_t)(rng_next(&Rg) >> 32);
    v16 Gl[NBM]; for (int B = 0; B < NB; B++) Gl[B] = (v16){0};
    for (int r = 0; r < W; r++) {
      long i = g * W + r; rng_t R, R2; rng_init(&R, seed, t, (uint64_t)i); rng_init(&R2, seed ^ 0x9E6C63D0676A9A99ULL, t, (uint64_t)i);
      double u = (rng_next(&R) >> 11) * 0x1.0p-53; { long rp = (long)((Ag * (uint32_t)r + Bg) & (uint32_t)(W - 1)); u = ((double)(rp * G + g) + u) / (double)U; }
      int d = 0; { int lo = 0, hi = dmax; while (lo < hi) { int mid = (lo + hi) >> 1; if (dcdf[mid] > u) hi = mid; else lo = mid + 1; } d = lo; }
      if (d > 600) d = 600;
      const uint64_t jr = rng_next(&R); const uint32_t js = (uint32_t)(jr >> 32), jt = ((uint32_t)jr) | 1u;
      for (int k = 0; k < d; k++) {
        uint64_t x = rng_next(&R); uint64_t ub = x >> 32; uint32_t lo = (uint32_t)x;
        int b = T->guide[ub >> 20]; while (T->cdf[b] <= ub) b++;
        if (lo & 1u) b = p - b; if (b == p) b = 0;
        const uint32_t j = (js + (uint32_t)k * jt) & (uint32_t)(W - 1); const double c = (rng_next(&R2) >> 11) * 0x1.0p-53;
        ptr[k] = (c < eps ? winx : win) + (long)j * Ls + (p - b);
      }
      v16 *P = (v16 *)prod; int blk[NBM], nb = NB; const int k1 = d < K1 ? d : K1;
      for (int B = 0; B < NB; B++) { v16 v = {1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1}; const int o = 16 * B; for (int k = 0; k < k1; k++) v *= ld(ptr[k] + o); P[B] = v; blk[B] = B; }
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
      if (!(S > 1e-30f) || !(S < 1e30f)) { stats[7] += 1; for (int a = 0; a < 16 * NB; a++) prod[a] = 0.f; prod[0] = 1.f; S = 1.f; nb = 1; blk[0] = 0; }
      const v16 iv = splat(1.f / S); v16 cv = {0}, svn = {0};
      for (int z = 0; z < nb; z++) { const int B = blk[z]; P[B] *= iv; cv += P[B] * ld(cosv + 16 * B); svn += P[B] * ld(sinv + 16 * B); }
      float c = 0.f, s = 0.f; for (int l = 0; l < 16; l++) { c += cv[l]; s += svn[l]; }
      stats[3] += (double)c * c + (double)s * s; stats[4] += 1;
      int bl[PMAX + 64]; int nbin = 0;
      for (int z = 0; z < nb; z++) for (int l = 0; l < 16; l++) { const int a = 16 * blk[z] + l; if (prod[a] > THRB) bl[nbin++] = a; }
      if (Hout) {
        long pos = (i % G) * W + i / G; float *o = Hout + pos * Ls; v16 *Q = (v16 *)tmp; for (int B = 0; B < NB; B++) Q[B] = (v16){0};
        for (int z = 0; z < nbin; z++) { const v16 x0 = splat(prod[bl[z]]); const float *g0_ = f2 + p - bl[z]; for (int B = 0; B < NB; B++) Q[B] += x0 * ld(g0_ + 16 * B); }
        memcpy(o, tmp, sizeof(float) * p); memcpy(o + p, tmp, sizeof(float) * p); { int L = Ls - 2 * p; memcpy(o + 2 * p, tmp, sizeof(float) * (L < p ? L : p)); }
      }
      for (int y = 0; y < ngp; y++) { v16 C[NBM]; for (int B = 0; B < NB; B++) C[B] = splat(1e-30f);
        const float *hj = win + (long)((js + (uint32_t)(d + y) * jt) & (uint32_t)(W - 1)) * Ls;
        for (int z = 0; z < nbin; z++) { const v16 x0 = splat(prod[bl[z]]); const float *h0 = hj + bl[z]; for (int B = 0; B < NB; B++) C[B] += x0 * ld(h0 + 16 * B); }
        for (int B = 0; B < NB; B++) Gl[B] += vlog(C[B]);
        ng++; }
    }
    const float *q = (const float *)Gl; for (int a = 0; a < p; a++) Gacc[a] += q[a];
  }
  free(T); return ng;
}
