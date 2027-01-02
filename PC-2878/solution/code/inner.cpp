// inner.cpp -- solution.md sections 7 and 8.  For all D in [D0,D1], p in [p0,p1] with C>C_L1 it encloses B, checks |u_B|<0.03k, |u_B'|<0.1k and
// (T) delta_T<=CT p^6, and proves (I) F_g>0, G_g>0 for |u|<=t1 k and (A) min(F_W,F_g)>cost, min(G_W,G_g)>cost for t1 k<=|u|<=t2 k.
// usage: inner ND NP nthreads [D0 D1 p0 p1]                   prints PROVED or FAILED and the box counts
#include "orbit.hpp"
#include <atomic>
#include <mutex>
#include <thread>

// fields at the point of L with coordinates (theta, uh): re2+i im2 = rho^2 (b+l a+i e), a2=|uh|^2
struct Fld { I rho, l, a2, re2, im2; Tide T; I hfR; bool ok; };
static inline Fld fld(const Par &P, I p2, I P3, I C, I S, I u1, I u2, I rho0, bool der) {
  Pt q = solve_rho(P, p2, P3, C, S, u1, u2, rho0, der ? 3 : 4, der);
  Fld f;
  f.rho = q.rho; f.l = q.l; f.a2 = sqr(u1) + sqr(u2); f.T = q.T; f.hfR = q.hfR; f.ok = q.ok;
  I r2 = sqr(q.rho);
  f.re2 = r2 * (q.T.hR + q.l * q.T.h);
  f.im2 = r2 * q.T.hf;
  return f;
}

// one box: cells j0..j1-1 of s, uh=uh_B+t e^{i chi} with t, (sc,cc)=(sin,cos)chi.  returns 1 proved, 2 outside |uh|<=t2, 0 undecided
static int evalbox(const Par &P, I p2, I P3, const Orb &O, int j0, int j1, I C, I S, I t, I sc, I cc, double &slack) {
  const I o(1);
  slack = -1e9;
  I b1 = O.b1[j0], b2 = O.b2[j0], d1 = O.d1[j0], d2 = O.d2[j0];
  for (int j = j0 + 1; j < j1; j++) { b1 = hull(b1, O.b1[j]); b2 = hull(b2, O.b2[j]); d1 = hull(d1, O.d1[j]); d2 = hull(d2, O.d2[j]); }
  I w1 = P3 * b1, w2 = P3 * b2, u1 = w1 + t * cc, u2 = w2 + t * sc, a2 = sqr(u1) + sqr(u2);
  if (a2.lo > up(T2CUT * T2CUT)) return 2;
  a2.hi = std::min(a2.hi, up(T2CUT * T2CUT));  // only points with |uh|<=t2 matter
  const double c2 = T2CUT * 1.0000001;
  u2 = cut(u2, -c2, c2);
  u1 = cut(u1, -c2, c2);
  I rho0 = rho_apriori(P, p2);
  Fld f = fld(P, p2, P3, C, S, u1, u2, rho0, false);
  if (!f.ok) return 0;
  f.a2 = a2;
  // difference quotients DQ[rho], DQ[rho l |uh|^2], DQ[Re,Im rho^2 hh] as means of the derivatives (5.8) over m parts of the segment
  int m = t.hi <= 0.08 ? 1 : (t.hi <= 0.2 ? 2 : 4);
  I q0(0), q1(0), qr(0), qi(0);
  for (int i = 0; i < m; i++) {
    I ta = I((double)i / m, (double)(i + 1) / m) * t, x1 = w1 + ta * cc, x2 = w2 + ta * sc;
    Fld g = fld(P, p2, P3, C, S, x1, x2, rho0, true);
    if (!g.ok) return 0;
    I ue = x1 * cc + x2 * sc, rP = g.rho * P3 * g.l;
    I L = o - x2 + I(0.5) * sqr(g.l) * g.a2 + I(4) * sqr(g.rho * P3) * g.l * (g.T.h + g.T.hR - I(2) * rP * g.T.h);
    if (!(L.lo > 0)) return 0;
    I re = g.rho * (sc - g.l * ue) / L, c = re * g.rho;  // d rho/d tau
    q0 = q0 + re;
    q1 = q1 + sqr(g.l) * g.a2 * re + I(2) * g.rho * g.l * ue;
    qr = qr + c * (-g.T.Q2 + g.l * g.T.hR - I(2) * rP * g.l * g.T.h);
    qi = qi + c * g.hfR;
  }
  I im(m);
  q0 = q0 / im; q1 = q1 / im; qr = qr / im; qi = qi / im;
  if (t.lo > 0.05) {  // intersect with the direct quotients
    Fld g = fld(P, p2, P3, C, S, w1, w2, rho0, false);
    if (g.ok) {
      q0 = cut(q0, (f.rho - g.rho) / t);
      q1 = cut(q1, (f.rho * f.l * f.a2 - g.rho * g.l * g.a2) / t);
      qr = cut(qr, (f.re2 - g.re2) / t);
      qi = cut(qi, (f.im2 - g.im2) / t);
    }
  }
  const Tide &T = f.T;
  I r = f.rho, r2 = sqr(r), r3 = r2 * r, P2 = sqr(P3), w = o - I(CT) * P2;  // w=1-delta
  I com = I(0.5) - r2 * f.l * a2 * (w / I(128) - I(0.25) * P3)
        + P3 * (I(-CT / 32) - I(CT / 16) * P3 * r + w * r3 * T.hR / I(32) - I(0.5) * P3 * r3 * (I(2) * T.h + T.hR)
                - w * P3 * sqr(r2) * f.l * T.h / I(16) + I(2) * P2 * sqr(r2) * f.l * T.h);
  I gcom = o + I(2) * r * P3 - I(16) * P3 - I(8) * sqr(r * P3) * f.l * a2 - I(64) * sqr(P2) * sqr(r2) * f.l * T.h + I(16) * P2 * P3 * r3 * (I(2) * T.h + T.hR);
  I tw = (cc * d2 - sc * d1) * (I(2) * P3 * q0 - sc), hq = cc * qi - sc * qr;
  I Fi = com + b2 / I(32) + sc * q1 / I(16) + I(0.25) * P3 * hq + tw / I(32);      // F_g/(8p^2), (5.5)
  I Gi = gcom - P3 * b2 - I(2) * P3 * sc * q1 - I(8) * P2 * hq - P3 * tw;          // (4/k)G_g, (5.6)
#ifdef PROBE  // only for probe.cpp: export the enclosures
  probe_out[0] = Fi; probe_out[1] = Gi;
#endif
  if (a2.hi < dn(T1CUT * T1CUT)) { slack = std::min(Fi.lo, Gi.lo); return Fi.lo > 0 && Gi.lo > 0; }
  // the box meets the annulus |uh|>=t1: compare with the outer forms (5.7) and pay the cost of the cut-off
  I aa(std::max(a2.lo, dn(T1CUT * T1CUT)), a2.hi);
  I hh = (f.im2 * u1 - f.re2 * u2) / aa;
  I Fo = com + u2 * r * f.l / I(16) + I(0.25) * P3 * hh;                           // F_W/(8p^2)
  I Go = gcom - I(2) * P3 * u2 * r * f.l - I(8) * P2 * hh;                         // (4/k)G_W
  I Re = I(-0.25) * u1 + I(0.5) * r * P3 * f.l * u1 - I(2) * P2 * (f.re2 * u1 + f.im2 * u2) / aa;  // Re(Xu/(k u))
  double bm = up(std::sqrt(up(up(mag(b1) * mag(b1)) + up(mag(b2) * mag(b2))))), sa = dn(std::sqrt(aa.lo)), z = up(up(P3.hi * bm) / sa);
  if (z > 0.5) return 0;
  double fz = up(up(bm / sa) / dn(std::sqrt(dn(1 - up(z * z))))), cost = up(up(fz * 1.5149) * up(mag(Re) / 8));
#ifdef PROBE
  probe_out[2] = Fo; probe_out[3] = Go; probe_out[4] = Re; probe_out[5] = I(cost);
#endif
  double costG = up(up(32 * P3.hi) * cost);
  slack = std::min(dn(std::min(Fi.lo, Fo.lo) - cost), dn(std::min(Gi.lo, Go.lo) - costG));
  return dn(Fi.lo - cost) > 0 && dn(Fo.lo - cost) > 0 && dn(Gi.lo - costG) > 0 && dn(Go.lo - costG) > 0;
}

// subdivision of the phase variables for one parameter box; gives up after cap evaluations
struct B3 { int j0, j1; double t0, t1, c0, c1; };
static bool inner(const Par &P, I p2, I P3, const Orb &O, long cap, long &nb, double &mn) {
  std::vector<B3> st;
  for (int i = 0; i < 8; i++) st.push_back({i * NC / 8, (i + 1) * NC / 8, 0, T2CUT + 0.1, 0, 6.2831853071795872});  // |uh_B|<0.03, so t<=0.7 covers |uh|<=t2
  long cnt = 0;
  auto ev = [&](const B3 &b, double &s) {
    I si, co, S2, C2;
    isincos(I(b.c0, b.c1), si, co);
    I a = PI * I(b.j0) / I(2.0 * NC), e = PI * I(b.j1) / I(2.0 * NC);
    isincos(I(dn(2 * a.lo), up(2 * e.hi)), S2, C2);
    cnt++;
    return evalbox(P, p2, P3, O, b.j0, b.j1, C2, -S2, I(b.t0, b.t1), si, co, s);
  };
  while (!st.empty()) {
    B3 b = st.back();
    st.pop_back();
    double s;
    int r = ev(b, s);
    if (r) { nb++; if (r == 1) mn = std::min(mn, s); continue; }
    if (cnt > cap) return false;
    // splitting rule as in outer.cpp
    double best = -1, wj = (b.j1 - b.j0) / 8.0, wt = (b.t1 - b.t0) / 0.7, wc = (b.c1 - b.c0) / 6.3;
    int k = -1;
    for (int i = 0; i < 3; i++) {
      B3 q = b;
      if (i == 0) { if (b.j1 - b.j0 < 2) continue; q.j0 = (b.j0 + b.j1) / 2; q.j1 = q.j0 + 1; }
      if (i == 1) q.t0 = q.t1 = 0.5 * (b.t0 + b.t1);
      if (i == 2) q.c0 = q.c1 = 0.5 * (b.c0 + b.c1);
      double s2;
      int r2 = ev(q, s2);
      double g = r2 ? 1 : std::min(1.0, (s2 - s) / (1e-9 + std::fabs(s)));
      if (!(g >= 0)) g = 0;
      g += 0.4 * (i == 0 ? wj : i == 1 ? wt : wc) / std::max(wj, std::max(wt, wc));
      if (g > best) { best = g; k = i; }
    }
    B3 l = b, h = b;
    if (k == 0) l.j1 = h.j0 = (b.j0 + b.j1) / 2;
    else if (k == 1) l.t1 = h.t0 = 0.5 * (b.t0 + b.t1);
    else l.c1 = h.c0 = 0.5 * (b.c0 + b.c1);
    st.push_back(l);
    st.push_back(h);
  }
  return true;
}

#ifndef PROBE
struct PB { double D0, D1, p0, p1; int d; };  // parameter box
struct Sum { long phase = 0, lost = 0, par = 0, below = 0, done = 0; double mn = 1e9, r = 0, dT = 0, u = 0, du = 0; };
int main(int ac, char **av) {
  if (ac < 4) { printf("usage: inner ND NP nthreads [D0 D1 p0 p1]\n"); return 2; }
  int ND = atoi(av[1]), NP = atoi(av[2]), nt = atoi(av[3]);
  double D0 = 0, D1 = 1, p0 = 0, p1 = 0.25;
  if (ac > 7) { D0 = atof(av[4]); D1 = atof(av[5]); p0 = atof(av[6]); p1 = atof(av[7]); }
  if (ND < 1 || NP < 1 || nt < 1 || !(0 <= D0 && D0 < D1 && D1 <= 1 && 0 <= p0 && p0 < p1 && p1 <= 0.25)) { printf("bad arguments\n"); return 2; }
  std::vector<PB> jobs;
  for (int i = 0; i < ND; i++)
    for (int j = 0; j < NP; j++) jobs.push_back({grid(D0, D1, i, ND), grid(D0, D1, i + 1, ND), grid(p0, p1, j, NP), grid(p0, p1, j + 1, NP), 0});
  std::atomic<size_t> nx(0);
  std::atomic<bool> fail(false);
  std::mutex mt;
  Sum A;
  tab();
  auto work = [&] {
    Sum a;
    size_t i;
    while ((i = nx++) < jobs.size() && !fail) {
      std::vector<PB> st{jobs[i]};
      while (!st.empty() && !fail) {
        PB b = st.back();
        st.pop_back();
        I D(b.D0, b.D1), p(b.p0, b.p1), P3 = cube(p);
        Par P = params(D);
        if (below_critical(P, p)) { a.below++; continue; }
        Orb O = orbit(D, p);
        double ub = O.ok ? ubound(O, P3, false) : 1, ud = O.ok ? ubound(O, P3, true) : 1, mn = 1e9;
        long nb = 0;
        if (O.ok && O.dT.hi <= CT && ub < 0.03 && ud < 0.1 && inner(P, sqr(p), P3, O, 20000, nb, mn)) {
          a.par++;
          a.phase += nb;
          a.mn = std::min(a.mn, mn);
          a.r = std::max(a.r, O.r);
          a.dT = std::max(a.dT, O.dT.hi);
          a.u = std::max(a.u, ub);
          a.du = std::max(a.du, ud);
          continue;
        }
        a.lost += nb;
        if (b.d > 24) {
          std::lock_guard<std::mutex> g(mt);
          if (!fail) {
            fail = true;
            printf("FAIL D[%.9g,%.9g] p[%.9g,%.9g] orbit ok=%d r=%g dT=%g\n", b.D0, b.D1, b.p0, b.p1, O.ok, O.r, O.dT.hi);
          }
          break;
        }
        PB l = b, h = b;
        l.d = h.d = b.d + 1;
        if ((b.D1 - b.D0) > 8 * (b.p1 - b.p0)) l.D1 = h.D0 = 0.5 * (b.D0 + b.D1);
        else l.p1 = h.p0 = 0.5 * (b.p0 + b.p1);
        st.push_back(l);
        st.push_back(h);
      }
      if (st.empty() && !fail) a.done++;
    }
    std::lock_guard<std::mutex> g(mt);
    A.phase += a.phase; A.lost += a.lost; A.done += a.done; A.par += a.par; A.below += a.below;
    A.mn = std::min(A.mn, a.mn); A.r = std::max(A.r, a.r); A.dT = std::max(A.dT, a.dT); A.u = std::max(A.u, a.u); A.du = std::max(A.du, a.du);
  };
  std::vector<std::thread> th;
  for (int t = 0; t < nt; t++) th.emplace_back(work);
  for (auto &t : th) t.join();
  bool ok = !fail && A.done == (long)jobs.size();
  printf("%s D[%.17g,%.17g] p[%.17g,%.17g] parameter boxes %ld (below C_L1: %ld), phase boxes %ld (and %ld in parameter boxes that were halved), min slack %.3g, max r %.3g, max delta_T/p^6 %.3f, max |u_B|/k %.5f, max |u_B'|/k %.5f\n",
         ok ? "PROVED" : "FAILED", D0, D1, p0, p1, A.par, A.below, A.phase, A.lost, A.mn, A.r, A.dT, A.u, A.du);
  return !ok;
}
#endif
