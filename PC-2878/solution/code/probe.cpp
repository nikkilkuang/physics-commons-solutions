// probe.cpp -- test only: evaluates the box functions of the verifiers on boxes given on stdin (see inclusion.py)
//  O D0 D1 p0 p1 x0 x1 phi0 phi1 psi0 psi1   : outer box -> return code, lower bounds of F_W/(8p^2) (direct, neck) and of (4/k)G_W (direct, neck)
//  I D0 D1 p0 p1 j0 j1 t0 t1 chi0 chi1       : inner box, cells j0..j1-1 of s -> return code, enclosures of Fi Gi Fo Go Re and the cost
//  T D0 D1 R/R_L: 2 numbers, phi0 phi1, 0 0 0 0 : tide -> enclosures of a, b, e of section 5 and of Q2
#include "iv.hpp"
static I probe_out[6];
#define PROBE
#include "inner.cpp"
#define main outer_main
#include "outer.cpp"
#undef main
int main() {
  char c;
  double a[5], b[5];
  while (scanf(" %c %lf %lf %lf %lf %lf %lf %lf %lf %lf %lf", &c, a, b, a + 1, b + 1, a + 2, b + 2, a + 3, b + 3, a + 4, b + 4) == 11) {
    if (c == 'O') {
      double sl[4];
      int r = ev(a, b, sl);  // the function used by the proof
      printf("O %d %.17g %.17g %.17g %.17g\n", r, sl[0], sl[1], sl[2], sl[3]);
    } else if (c == 'T') {
      Par P = params(I(a[0], b[0]));
      I C, S, R = I(a[1], b[1]) * P.RL;
      R.hi = std::min(R.hi, P.RL.hi);  // only R<=R_L is needed
      isincos(I(a[2], b[2]), S, C);
      Tide T = tide(P, R, C, S);
      printf("T 0 %.17g %.17g %.17g %.17g %.17g %.17g %.17g %.17g\n", T.h.lo, T.h.hi, T.hR.lo, T.hR.hi, T.hf.lo, T.hf.hi, T.Q2.lo, T.Q2.hi);
    } else {
      static double old[4] = {-1, -1, -1, -1};
      static Orb O;
      I D(a[0], b[0]), p(a[1], b[1]);
      if (old[0] != a[0] || old[1] != b[0] || old[2] != a[1] || old[3] != b[1]) { O = orbit(D, p); old[0] = a[0]; old[1] = b[0]; old[2] = a[1]; old[3] = b[1]; }
      int j0 = (int)a[2], j1 = (int)b[2];
      I si, co, S2, C2, l = PI * I(j0) / I(2.0 * NC), h = PI * I(j1) / I(2.0 * NC);  // as in function inner
      isincos(I(a[4], b[4]), si, co);
      isincos(I(dn(2 * l.lo), up(2 * h.hi)), S2, C2);
      for (auto &q : probe_out) q = I(-INF, INF);
      double sl;
      int r = O.ok ? evalbox(params(D), sqr(p), cube(p), O, j0, j1, C2, -S2, I(a[3], b[3]), si, co, sl) : -1;
      printf("I %d", r);
      for (auto &q : probe_out) printf(" %.17g %.17g", q.lo, q.hi);
      printf("\n");
    }
  }
}
