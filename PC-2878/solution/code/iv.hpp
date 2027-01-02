// iv.hpp -- interval arithmetic in IEEE double precision, round-to-nearest, every result widened outwards.
//
// dn(x) <= t <= up(x) for every real t whose nearest double is x:  |t-x| <= ulp(x)/2, and |x|*2^-52 >= ulp(x) for normal x, so that
// x-(|x|*2^-52+2^-1070), even after rounding, is <= x-ulp(x).  The additive 2^-1070 covers the subnormal range.
// If the result is not a number (inf-inf, 0*inf), dn gives -inf and up gives +inf, so a NaN never gets into an interval.
// Must be compiled WITHOUT -ffast-math and with -ffp-contract=off.
#pragma once
#include <algorithm>
#include <cfloat>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <limits>
#if defined(__FAST_MATH__) || FLT_EVAL_METHOD != 0
#error "strict IEEE double arithmetic is needed: no -ffast-math, no extended precision"
#endif

static const double INF = std::numeric_limits<double>::infinity();
static inline double dn(double x) { double y = x - (std::fabs(x) * 0x1p-52 + 0x1p-1070); return y == y ? y : -INF; }
static inline double up(double x) { double y = x + (std::fabs(x) * 0x1p-52 + 0x1p-1070); return y == y ? y : INF; }

struct I {
  double lo, hi;
  I() : lo(0), hi(0) {}
  I(double a) : lo(a), hi(a) {}
  I(double a, double b) : lo(a), hi(b) {}
};

static inline I operator+(I a, I b) { return I(dn(a.lo + b.lo), up(a.hi + b.hi)); }
static inline I operator-(I a, I b) { return I(dn(a.lo - b.hi), up(a.hi - b.lo)); }
static inline I operator-(I a) { return I(-a.hi, -a.lo); }
// hull of four candidate end points; a NaN (0*inf) gives the whole line
static inline I hull4(double p, double q, double r, double s) {
  if (std::isnan(p) || std::isnan(q) || std::isnan(r) || std::isnan(s)) return I(-INF, INF);
  return I(dn(std::min(std::min(p, q), std::min(r, s))), up(std::max(std::max(p, q), std::max(r, s))));
}
static inline I operator*(I a, I b) { return hull4(a.lo * b.lo, a.lo * b.hi, a.hi * b.lo, a.hi * b.hi); }
static inline I operator/(I a, I b) {
  if (!(b.lo > 0 || b.hi < 0)) return I(-INF, INF);
  return hull4(a.lo / b.lo, a.lo / b.hi, a.hi / b.lo, a.hi / b.hi);
}
static inline I sqr(I a) {
  double l = std::fabs(a.lo), h = std::fabs(a.hi), m = std::max(l, h);
  double n = (a.lo <= 0 && a.hi >= 0) ? 0 : std::min(l, h);
  return I(std::max(0.0, dn(n * n)), up(m * m));
}
// square root of the part of a in [0,inf)
static inline I isqrt(I a) {
  return I(a.lo <= 0 ? 0 : std::max(0.0, dn(std::sqrt(a.lo))), a.hi <= 0 ? 0 : up(std::sqrt(a.hi)));
}
// x^3 is monotone: bounds for the cube of an end point
static inline double cube_dn(double x) { return x >= 0 ? std::max(0.0, dn(dn(x * x) * x)) : dn(up(x * x) * x); }
static inline double cube_up(double x) { return x >= 0 ? up(up(x * x) * x) : up(std::max(0.0, dn(x * x)) * x); }
static inline I cube(I a) { return I(cube_dn(a.lo), cube_up(a.hi)); }
// cube root of a nonnegative number, bracketed and verified by cubing
static inline double cbrt_dn(double x) {
  if (x <= 0) return 0;
  double y = std::cbrt(x);
  for (int i = 0; i < 60; i++) { if (up(up(y * y) * y) <= x) return y; y = dn(y); }
  abort();
}
static inline double cbrt_up(double x) {
  if (x <= 0) return 0;
  double y = std::cbrt(x);
  for (int i = 0; i < 60; i++) { if (dn(dn(y * y) * y) >= x) return y; y = up(y); }
  abort();
}
static inline I icbrt(I a) { return I(cbrt_dn(a.lo), cbrt_up(a.hi)); }

static inline I cut(I a, double l, double h) { return I(std::max(a.lo, l), std::min(a.hi, h)); }  // intersection
static inline I cut(I a, I b) { return I(std::max(a.lo, b.lo), std::min(a.hi, b.hi)); }           // intersection
static inline I hull(I a, I b) { return I(std::min(a.lo, b.lo), std::max(a.hi, b.hi)); }
static inline double mag(I a) { return std::max(std::fabs(a.lo), std::fabs(a.hi)); }              // max |x| over a
static inline bool empty(I a) { return !(a.lo <= a.hi); }

// sine and cosine of a number |x|<=8: Taylor polynomials at y=x/8 (exact division), |y|<=1, then three doublings.
// sin y = y(1-y^2/(2*3)(1-y^2/(4*5)(...))) and cos y likewise, up to degree 21 and 20; the remainders are < 1/22! < 1e-21.
static inline void sincos_pt(double x, I &s, I &c) {
  I y(x / 8), y2 = y * y, S(1), C(1);
  for (int j = 10; j >= 1; j--) {
    S = I(1) - y2 / I((2 * j) * (2 * j + 1.0)) * S;
    C = I(1) - y2 / I((2 * j - 1) * (2 * j * 1.0)) * C;
  }
  S = y * S + I(-1e-21, 1e-21);
  C = C + I(-1e-21, 1e-21);
  for (int i = 0; i < 3; i++) { I s2 = I(2) * S * C, c2 = I(1) - I(2) * sqr(S); S = s2; C = c2; }
  s = cut(S, -1, 1);
  c = cut(C, -1, 1);
}
static const double PIlo = 3.1415926535897931, PIhi = 3.1415926535897936;  // neighbouring doubles, PIlo < pi < PIhi
static const I PI(PIlo, PIhi);
// can [a,b] contain m*pi/2 ?
static inline bool hits(double a, double b, double m) {
  double l = m >= 0 ? dn(m * 0.5 * PIlo) : dn(m * 0.5 * PIhi), h = m >= 0 ? up(m * 0.5 * PIhi) : up(m * 0.5 * PIlo);
  return !(b < l || a > h);
}
// ranges of sine and cosine on x: for -8<=x<=8 the values at the end points, and +-1 if a critical point m*pi/2 can lie in x; else [-1,1]
static inline void isincos(I x, I &s, I &c) {
  if (!(x.lo >= -8 && x.hi <= 8)) { s = c = I(-1, 1); return; }
  I s0, c0, s1, c1;
  sincos_pt(x.lo, s0, c0);
  sincos_pt(x.hi, s1, c1);
  s = hull(s0, s1);
  c = hull(c0, c1);
  for (int m = -5; m <= 5; m++)
    if (hits(x.lo, x.hi, m)) {
      int r = ((m % 4) + 4) % 4;
      if (r == 0) c.hi = 1;
      if (r == 1) s.hi = 1;
      if (r == 2) c.lo = -1;
      if (r == 3) s.lo = -1;
    }
}
