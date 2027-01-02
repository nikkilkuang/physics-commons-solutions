// model.hpp -- parameters (solution.md 1.4), the tide (5.9)-(5.10), and the test of one box of the outer region (section 6).
#pragma once
#include "iv.hpp"

static const double T1CUT = 0.3, T2CUT = 0.6;  // cut-off radii t1, t2 of section 4, in units of k
static const double CT = 24;                   // delta = CT*P^2 = 24/k^6

// i-th point of the subdivision of [a,b] into n parts; the two ends are exactly a and b, so neighbouring slabs leave no gap
static inline double grid(double a, double b, int i, int n) { return i <= 0 ? a : i >= n ? b : a + (b - a) * i / n; }

// ---- parameters as functions of D = 1-d_1, formula (1.5)
struct Par { I D, kap, c, gam, RL, GL; };  // gam is g of (1.5): c=gam*D^3;  GL=Gamma_{L1}
static inline Par params(I D) {
  Par P;
  I o(1), D2 = sqr(D), D3 = cube(D), den = o - I(2) * D + D2 + D3 * (I(2) - D);
  I L3 = icbrt((o + D + D2) / den);  // 1/R_L
  P.D = D;
  P.RL = o / L3;
  P.kap = cut((o - D) * L3, 0, 1);
  P.gam = (I(3) - I(3) * D + D2) / den;
  P.c = cut(D3 * P.gam, 0, 1);
  P.GL = I(2) * (o / P.RL + sqr(P.RL) * (I(0.5) + D2 * P.gam));
  return P;
}
// true if Gamma=1/(4p^2)-4p <= Gamma_L1 for all parameters of the box (Gamma decreases in p), i.e. no admissible energy
static inline bool below_critical(const Par &P, I p) {
  return p.lo > 0 && up(up(0.25 / dn(p.lo * p.lo)) - dn(4 * p.lo)) <= P.GL.lo;
}

// ---- tide: enclosures of a=c h/R^2, b=c h_R/R, e=c h_phi/R^2 and Q2=c (R d_R)^2 T/R^2; r=kappa R.   Valid for 0<=R<=R_L.
struct Tide { I h, hR, hf, Q2, r; };
static inline Tide tide(const Par &P, I R, I C, I S) {
  const I o(1), g = P.gam;
  Tide T;
  I r = cut(P.kap * R, 0, INF);
  T.r = r;
  I d1 = o - r;  // 1-r, which is >= D for R<=R_L
  d1.lo = std::max(d1.lo, P.D.lo);
  d1.hi = std::max(d1.hi, d1.lo);
  I De = sqr(d1) + I(2) * r * cut(o + C, 0, 2), s = isqrt(De), rC = r * C;  // Delta and its square root
  I a(-1e9, 1e9), b = a, f = a, q2 = a;                                     // c T/R^2, c T_R/R, -c T_phi/R^2, Q2
  I e2(0, 1), c3(0, g.hi);                                                  // S^2/Delta, c Delta^(-3/2)<=g
  const bool f1 = De.lo > 1e-4;
  if (f1) {  // (5.9), regular at kappa=0
    I iD32 = o / (De * s), Ph = (I(2) * C + r) * (De + s + o) / (s + o) * iD32;
    a = P.c * ((I(3) * sqr(C) - I(2) * rC * sqr(C) - sqr(o - rC)) / (s * (o + (o - rC) * s)));
    b = P.c * (C * Ph - iD32);
    f = P.c * S * Ph;
    e2 = cut(sqr(S) / De, 0, 1);
    c3 = cut(P.c * iD32, 0, g.hi);
    q2 = P.c * C * Ph + c3 * (o - I(3) * e2);
  }
  if (r.lo > 0.05) {  // (5.10), regular for D->0
    I cD(0, up(g.hi * P.D.hi)), cS(0, up(up(g.hi * P.D.hi) * P.D.hi)), e1(-1, 1), es(-1, 1);  // c/Delta, c/sqrt(Delta), (C+r)/sqrt(Delta), S/sqrt(Delta)
    if (f1) {
      cD = cut(P.c / De, cD);
      cS = cut(P.c / s, cS);
      e1 = cut((C + r) / s, -1, 1);
      es = cut(S / s, -1, 1);
    }
    a = cut(a, (cS - P.c + P.c * rC) / sqr(r));
    b = cut(b, (P.c * C - cD * e1) / r);
    f = cut(f, (P.c * S - cD * es) / r);
    I q3 = C * (P.c - c3) / r + c3 * (o - I(3) * e2);
    if (r.lo >= 0.8) { I low = C * (P.c - c3) / r - I(0.35) * g; q3.lo = std::max(q3.lo, low.lo); }  // end of section 5
    q2 = cut(q2, q3);
  }
  double Bh = up(up(g.hi * P.D.hi) * P.D.hi), B1 = up(2 * up(g.hi * P.D.hi));  // Legendre bounds (1.2), (1.6)
  a = cut(a, -Bh, Bh);
  b = cut(b, -B1, B1);
  f = cut(f, -B1, B1);
  T.h = -a;
  T.hR = -b;
  T.hf = f;
  T.Q2 = q2;
  return T;
}

// ---- one box of the outer region; C,S=cos,sin(phi); co,si=cos,sin(psi).
// returns 1: F_W>0 and G_W>0 by (5.2),(5.3);  3: both, at least one by the neck criterion;  2: no point of the outer region;  0: undecided
// sl = slacks (F direct, F neck, G direct, G neck); only the splitting rule uses their size
static inline int outer_box(const Par &P, I p, I x, I C, I S, I co, I si, double *sl) {
  const I o(1);
  for (int i = 0; i < 4; i++) sl[i] = -1e9;
  if (below_critical(P, p)) return 2;
  I p2 = sqr(p), p3 = cube(p), x2 = sqr(x), R = x2 * p2;
  if (R.lo >= P.RL.hi) return 2;
  R.hi = std::min(R.hi, P.RL.hi);
  Tide T = tide(P, R, C, S);
  I x4 = sqr(x2), x6 = x4 * x2, x3 = x2 * x, x5 = x4 * x;
  I Y2 = I(8) - x2 + I(16) * p3 * x2 + I(4) * x6 * sqr(p3) * (o - I(2) * T.h);  // (5.1)
  if (Y2.hi < 0) return 2;
  I Y = isqrt(Y2), kb = o + I(2) * x2 * p3, l = o / kb;  // kb=kbar/k
  I Ux = Y * co, Uy = x * kb + Y * si, U2 = sqr(Ux) + sqr(Uy);
  double lim = dn(dn(T1CUT * T1CUT) * x2.lo);
  if (U2.hi < lim) return 2;
  U2.lo = std::max(U2.lo, lim);
  I w = o - I(CT) * sqr(p3), Hr = T.hR + l * T.h, Hi = T.hf, Ys = Y * si;
  I tid = U2.lo > 0 ? x5 * p3 * (Hi * Ux - Hr * Uy) / U2 : I(-INF, INF);  // x^5 P Im(hh conj U)/|U|^2
  I F = I(0.5) + Ys * (x * (l / I(16) + x2 * (I(0.5) * p3 - w / I(64))))
      + p3 * (I(2) * x2 - w * x6 * (o - T.hR) / I(32) + x6 * p3 * (o - I(0.5) * (T.hR + I(2) * T.h))) + tid / I(4) - I(CT / 32) * p3;  // (5.2)
  I G = o - I(16) * p3 - I(64) * sqr(p3) * x2 - I(32) * x6 * sqr(p3) * p3 * (o - I(0.5) * (T.hR + I(2) * T.h))
      - I(2) * x * p3 * Ys * (l + I(8) * x2 * p3) - I(8) * p3 * tid;  // (5.3)
  sl[0] = F.lo;
  sl[2] = G.lo;
#ifndef PROBE  // probe.cpp wants the neck bounds as well
  if (F.lo > 0 && G.lo > 0) return 1;
#endif
  // neck criterion (Lemma 5): q > th*y with th=sqrt(min_{[R,R_L]} g_phi)/2
  if (p.lo <= 0.05 || R.lo < 0.3 * P.RL.lo) return 0;
  I k = o / p, R1(R.lo, P.RL.hi);
  Tide T2 = tide(P, R1, C, S);
  I g = o / R1 + I(2) * sqr(R1) + sqr(R1) * T2.Q2;
  if (!(g.lo > 0)) return 0;
  double th = dn(0.5 * dn(std::sqrt(g.lo)));
  I om = k / I(4) * w, be = I(2) * p2, K = k + I(2) * R, y = Y / isqrt(R), v2 = y * si, v1 = y * co, u2 = sqr(K + v2) + sqr(v1);
  double pc = up(2 * up(mag(sqr(R) * T.hf) * mag(co)));  // 2|c h_phi||cos psi|
  I A = (om - I(2) * be) * R * u2 - I(2) * (K + v2);     // brackets of (6.1)
  I B = (I(0.5) * om - I(2) * be) * sqr(R) * u2 + I(0.25) * (k - I(6) * R) * K - I(0.25) * sqr(y);
  if (A.lo > 0) sl[1] = dn(dn(th * A.lo) - up(pc + up(mag(si) * mag(B))));
  I A2 = I(2) * (K + v2) + I(2) * be * R * u2;           // brackets of (6.2)
  I B2 = I(0.25) * (k - I(6) * R) * K - I(0.25) * sqr(y) - I(2) * be * sqr(R) * u2, E = I(2) * R * y + I(0.5) * be * R * y * u2;
  if (A2.lo > 0) sl[3] = dn(dn(th * A2.lo) - up(up(pc + up(mag(si) * mag(B2))) + std::max(E.hi, 0.0)));
  return (sl[0] > 0 || sl[1] > 0) && (sl[2] > 0 || sl[3] > 0) ? 3 : 0;
}
