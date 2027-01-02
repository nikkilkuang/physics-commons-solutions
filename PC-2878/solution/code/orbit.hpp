// orbit.hpp -- enclosure of the retrograde orbit B for a box of parameters (D,p), p=1/k>=0 (solution.md section 7).
// Unknown: b=b_B=u_B/(k p^3) as a function of s=-theta on [0,pi/2] (phi=-2s), b=e^{i nu s}(i alpha+P I(s)), P=p^3, nu=2/(1+8P),
// I'=e^{-i nu s} G(b,s).  Closing condition f(alpha)=alpha sin(eta)/P+I_1 cos(eta)+I_2 sin(eta)=0 at s=pi/2, eta=8 pi P/(1+8P).
#pragma once
#include "model.hpp"
#include <vector>
#ifndef NSUBDIV
#define NSUBDIV 10  // torbit is also built with larger values to get tight enclosures
#endif
static const int NC = 64, NSUB = NSUBDIV, NS = NC * NSUB;  // cells used by inner.cpp, integration steps per cell

// step i covers s in [i,i+1]*pi/(2 NS); C,S = cos,sin of phi=-2s on it
struct Tab {
  I C[NS], S[NS], s[NS], h;
  Tab() {
    h = PI / I(2.0 * NS);
    for (int i = 0; i < NS; i++) {
      I a = PI * I(i) / I(2.0 * NS), b = PI * I(i + 1) / I(2.0 * NS), S2, C2;
      s[i] = I(a.lo, b.hi);
      isincos(I(dn(2 * a.lo), up(2 * b.hi)), S2, C2);
      C[i] = C2;
      S[i] = -S2;
    }
  }
};
static const Tab &tab() { static Tab T; return T; }

// a-priori interval for rho=k^2 R on L: 0<rho<16 and R<R_L (Lemma 1)
static inline I rho_apriori(const Par &P, I p2) { return I(0, p2.lo > 0 ? std::min(16.0, up(P.RL.hi / p2.lo)) : 16.0); }

// The point of L with given theta and uh=u/k: rho solves rho*M=4, M=1-uh2+l|uh|^2/2+4P^2 rho^2 l a (5.4).
// Starting from rho0 (which contains the solution) the enclosure is improved it times.  hfR = E2 of (5.9) if der.
struct Pt { I rho, l, M; Tide T; I hfR; bool ok; };
static inline Pt solve_rho(const Par &P, I p2, I P3, I C, I S, I u1, I u2, I rho0, int it, bool der = false) {
  Pt q;
  const I o(1), a2 = sqr(u1) + sqr(u2);
  I rho = rho0;
  q.ok = u2.hi < 1;  // (theta,u) are coordinates on L for Im u<k
  for (int i = 0; i <= it; i++) {
    q.T = tide(P, rho * p2, C, S);
    q.l = o / (o + I(2) * rho * P3);
    if (i == it) break;
    I m = I(-1) * u2 + I(0.5) * q.l * a2 + I(4) * sqr(P3 * rho) * q.l * q.T.h, M = o + m;
    if (!(M.lo > 0)) { q.ok = false; M.lo = 1e-3; }
    rho = cut(rho, I(4) / M);
    if (empty(rho)) { q.ok = false; rho = rho0; return q; }
  }
  q.rho = rho;
  q.M = I(1) - u2 + I(0.5) * q.l * a2 + I(4) * sqr(P3 * rho) * q.l * q.T.h;
  if (der) {
    I r = q.T.r, De = sqr(o - r) + I(2) * r * cut(o + C, 0, 2), s = isqrt(De), i3 = o / (De * s);
    I Ph = (I(2) * C + r) * (De + s + o) / (s + o) * i3;
    q.hfR = P.c * S * (Ph + I(3) * (C + r) * i3 / De);
  }
  return q;
}

// g1+i g2 = G(b,s) of (7.1)
static inline void Gf(const Par &P, I p2, I P3, I nu, I C, I S, I b1, I b2, I &g1, I &g2, Pt &q) {
  I u1 = P3 * b1, u2 = P3 * b2;
  q = solve_rho(P, p2, P3, C, S, u1, u2, rho_apriori(P, p2), 4);
  I b2s = sqr(b1) + sqr(b2);
  I r4 = I(4) * (b2 - I(0.5) * q.l * P3 * b2s - I(4) * P3 * sqr(q.rho) * q.l * q.T.h) / q.M * P3;  // rho-4
  I Om = I(0.25) * (I(1) + I(2) * q.rho * P3 - u2), hr = q.T.hR + q.l * q.T.h, hi = q.T.hf;
  I t = I(2) * r4 - b2, r2 = I(2) * sqr(q.rho);
  g1 = (I(-0.25) * (sqr(b1) - sqr(b2)) + I(0.5) * q.rho * P3 * q.l * b2s - r2 * hr + I(0.25) * nu * b2 * t) / Om;
  g2 = (I(-0.5) * b1 * b2 - r2 * hi - I(0.25) * nu * b1 * t) / Om;
}

// enclosures of b_B=b1+i b2 and b_B'=d1+i d2 on the cells s in [c,c+1]*pi/(2 NC); dT encloses (k T_B/(8 pi)-1)/P^2, see (7.3)
struct Orb { I b1[NC], b2[NC], d1[NC], d2[NC]; I dT; bool ok = false; double r = 0, ac = 0; };
static inline double ubound(const Orb &O, I P3, bool d) {  // upper bound for max|uh_B| (d=false) or max|uh_B'| (d=true)
  double m = 0;
  for (int c = 0; c < NC; c++) {
    double x = mag(d ? O.d1[c] : O.b1[c]), y = mag(d ? O.d2[c] : O.b2[c]);
    m = std::max(m, up(P3.hi * up(std::sqrt(up(up(x * x) + up(y * y))))));
  }
  return m;
}

// integrates I over [0,pi/2] for alpha in a; returns an enclosure of f(alpha); fills O if given
struct Shoot { I f; bool ok; };
static inline Shoot shoot(const Par &P, I p2, I P3, I a, const std::vector<I> &cn, const std::vector<I> &sn, I nu, I eta, Orb *O = nullptr) {
  const Tab &T = tab();
  Shoot R;
  R.ok = true;
  I J1(0), J2(0), sum(0);  // J=I(s) at the beginning of the step
  double m1 = 50, m2 = 50;  // guesses for |I_1'|, |I_2'|
  for (int i = 0; i < NS; i++) {
    I Y1, Y2, g1, g2, k1, k2, b1, b2;
    Pt q;
    bool good = false;
    double h = T.h.hi;
    for (int t = 0; t < 8; t++) {  // Picard: find Y with J+[0,h]*I'(Y) inside Y
      Y1 = I(J1.lo - h * m1, J1.hi + h * m1);
      Y2 = I(J2.lo - h * m2, J2.hi + h * m2);
      I z1 = P3 * Y1, z2 = a + P3 * Y2;
      b1 = cn[i] * z1 - sn[i] * z2;
      b2 = sn[i] * z1 + cn[i] * z2;
      Gf(P, p2, P3, nu, T.C[i], T.S[i], b1, b2, g1, g2, q);
      if (!q.ok) { R.ok = false; return R; }
      k1 = cn[i] * g1 + sn[i] * g2;
      k2 = cn[i] * g2 - sn[i] * g1;
      I n1 = J1 + I(0, h) * k1, n2 = J2 + I(0, h) * k2;
      if (n1.lo >= Y1.lo && n1.hi <= Y1.hi && n2.lo >= Y2.lo && n2.hi <= Y2.hi) { good = true; break; }
      m1 = std::max(m1, 1.2 * mag(k1) + 1);
      m2 = std::max(m2, 1.2 * mag(k2) + 1);
    }
    if (!good) { R.ok = false; return R; }
    if (O) {
      int c = i / NSUB;
      I e1 = -(nu * b2) + P3 * g1, e2 = nu * b1 + P3 * g2;  // b'=i nu b+P G
      if (i % NSUB == 0) { O->b1[c] = b1; O->b2[c] = b2; O->d1[c] = e1; O->d2[c] = e2; }
      else { O->b1[c] = hull(O->b1[c], b1); O->b2[c] = hull(O->b2[c], b2); O->d1[c] = hull(O->d1[c], e1); O->d2[c] = hull(O->d2[c], e2); }
      I bs = sqr(b1) + sqr(b2), r4P = I(4) * (b2 - I(0.5) * q.l * P3 * bs - I(4) * P3 * sqr(q.rho) * q.l * q.T.h) / q.M;  // (rho-4)/P
      sum = sum - (q.rho * q.l * bs / I(8) + q.rho * sqr(q.rho) * q.l * q.T.h + r4P * e1 / I(8));
    }
    J1 = J1 + T.h * k1;
    J2 = J2 + T.h * k2;
    m1 = 1.1 * mag(k1) + 1;
    m2 = 1.1 * mag(k2) + 1;
  }
  I se, ce;
  isincos(eta, se, ce);
  I slope = I(8) * PI / (I(1) + I(8) * P3) * I(dn(1 - up(eta.hi * eta.hi) / 6), 1);  // sin(eta)/P, from 1-eta^2/6<=sin(eta)/eta<=1
  R.f = a * slope + J1 * ce + J2 * se;
  if (O) O->dT = sum / I(NS);
  return R;
}

// finds alpha_-=ac-r<alpha_+=ac+r with f(alpha_-)<0<f(alpha_+) for all parameters of the box, then encloses the orbits with alpha between them
static inline Orb orbit(I D, I p) {
  Orb O;
  O.ok = false;
  I p2 = sqr(p), P3 = cube(p), nu, eta;
  std::vector<I> cn, sn;  // cos, sin of nu*s on the steps
  auto prep = [&](I Pc) {
    nu = I(2) / (I(1) + I(8) * Pc);
    eta = I(8) * PI * Pc / (I(1) + I(8) * Pc);
    cn.resize(NS);
    sn.resize(NS);
    for (int i = 0; i < NS; i++) isincos(nu * tab().s[i], sn[i], cn[i]);
  };
  // approximate zero ac of f at the midpoint of the parameter box (no rigour needed here)
  double pm = 0.5 * (p.lo + p.hi), Dm = 0.5 * (D.lo + D.hi), sl = 8 * 3.14159265358979 / (1 + 8 * pm * pm * pm), ac = 0;
  I pp(pm);
  Par Q = params(I(Dm));
  prep(cube(pp));
  for (int i = 0; i < 4; i++) {
    Shoot s = shoot(Q, sqr(pp), cube(pp), I(ac), cn, sn, nu, eta);
    if (!s.ok) return O;
    double f = 0.5 * (s.f.lo + s.f.hi);
    ac -= f / sl;
    if (std::fabs(f) < 1e-6) break;
  }
  // rigorous part, for the whole parameter box
  Par P = params(D);
  prep(P3);
  Shoot s = shoot(P, p2, P3, I(ac), cn, sn, nu, eta);
  if (!s.ok) return O;
  double sm = dn(8 * PIlo / up(1 + up(8 * P3.hi))) * 0.98, r = 1.15 * std::max(std::fabs(s.f.lo), std::fabs(s.f.hi)) / sm + 1e-9;
  for (int t = 0; t < 6; t++) {
    double am = ac - r, ap = ac + r;
    Shoot m = shoot(P, p2, P3, I(am), cn, sn, nu, eta), q = shoot(P, p2, P3, I(ap), cn, sn, nu, eta);
    if (m.ok && q.ok && m.f.hi < 0 && q.f.lo > 0) {
      Shoot e = shoot(P, p2, P3, I(am, ap), cn, sn, nu, eta, &O);
      O.ok = e.ok;
      O.r = r;
      O.ac = ac;
      return O;
    }
    r *= 1.5;
    if (r > 3) break;
  }
  return O;
}
