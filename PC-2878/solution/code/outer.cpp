// outer.cpp -- proves F_W>0 and G_W>0 on the outer region |u|>=t1*k of L for all D in [D0,D1], p in [p0,p1] with C>C_L1 (solution.md section 6).
// usage: outer ND NP nthreads maxdepth [D0 D1 p0 p1]          prints PROVED or FAILED and the box counts
#include "model.hpp"
#include <atomic>
#include <mutex>
#include <thread>
#include <vector>

struct Box { double a[5], b[5]; int depth; };  // variables: D, p, x=k sqrt(R), phi, psi
struct Stat { long n[4] = {0, 0, 0, 0}, split = 0; double mn = 1e9; };
static int maxdepth = 60;
static std::atomic<bool> fail(false);
static std::mutex mt;

static int ev(const double *a, const double *b, double *sl) {
  Par P = params(I(a[0], b[0]));
  I C, S, co, si;
  isincos(I(a[3], b[3]), S, C);
  isincos(I(a[4], b[4]), si, co);
  S.lo = std::max(S.lo, 0.0);  // 0<=phi<=pi
  return outer_box(P, I(a[1], b[1]), I(a[2], b[2]), C, S, co, si, sl);
}
// splitting rule (heuristic, irrelevant for correctness): relative improvement of the inequality that is still open
static double gain(const double *t, const double *s) {
  int i = (s[0] > 0 || s[1] > 0) ? 2 : 0;
  double g = std::max((t[i] - s[i]) / (1e-9 + std::fabs(s[i])), (t[i + 1] - s[i + 1]) / (1e-9 + std::fabs(s[i + 1])));
  return g >= 0 ? std::min(g, 1.0) : 0;
}

static bool run(Box B0, Stat &st) {  // true: B0 is completely divided into finished boxes
  std::vector<Box> stk{B0};
  while (!stk.empty() && !fail) {
    Box B = stk.back();
    stk.pop_back();
    double s[4];
    int r = ev(B.a, B.b, s);
    st.n[r]++;
    if (r == 1) st.mn = std::min(st.mn, std::min(s[0], s[2]));
    if (r) continue;  // box finished
    st.split++;
    if (B.depth >= maxdepth) {
      std::lock_guard<std::mutex> g(mt);
      if (!fail) {
        fail = true;
        printf("FAIL at depth %d: D[%.9g,%.9g] p[%.9g,%.9g] x[%.9g,%.9g] phi[%.9g,%.9g] psi[%.9g,%.9g] slacks %g %g %g %g\n", B.depth, B.a[0], B.b[0],
               B.a[1], B.b[1], B.a[2], B.b[2], B.a[3], B.b[3], B.a[4], B.b[4], s[0], s[1], s[2], s[3]);
      }
      return false;
    }
    // bisect the variable whose collapse to its midpoint helps most, with a preference for wide variables
    static const double full[5] = {1, 0.25, 4, 3.15, 6.3};
    double wm = 0, best = -1;
    int j = 0;
    for (int i = 0; i < 5; i++) wm = std::max(wm, (B.b[i] - B.a[i]) / full[i]);
    for (int i = 0; i < 5; i++) {
      double q[5], h[5], t[4];
      std::copy(B.a, B.a + 5, q);
      std::copy(B.b, B.b + 5, h);
      q[i] = h[i] = 0.5 * (B.a[i] + B.b[i]);
      int r2 = ev(q, h, t);
      double g = (r2 ? 1 : gain(t, s)) + 0.5 * std::sqrt((B.b[i] - B.a[i]) / full[i] / wm);
      if (g > best) { best = g; j = i; }
    }
    double c = 0.5 * (B.a[j] + B.b[j]);
    Box L = B, H = B;
    L.b[j] = c;
    H.a[j] = c;
    L.depth = H.depth = B.depth + 1;
    stk.push_back(L);
    stk.push_back(H);
  }
  return stk.empty();
}

int main(int ac, char **av) {
  if (ac < 5) { printf("usage: outer ND NP nthreads maxdepth [D0 D1 p0 p1]\n"); return 2; }
  int ND = atoi(av[1]), NP = atoi(av[2]), nt = atoi(av[3]);
  maxdepth = atoi(av[4]);
  double D0 = 0, D1 = 1, p0 = 0, p1 = 0.25;
  if (ac > 8) { D0 = atof(av[5]); D1 = atof(av[6]); p0 = atof(av[7]); p1 = atof(av[8]); }
  if (ND < 1 || NP < 1 || nt < 1 || !(0 <= D0 && D0 < D1 && D1 <= 1 && 0 <= p0 && p0 < p1 && p1 <= 0.25)) { printf("bad arguments\n"); return 2; }
  std::vector<Box> jobs;
  for (int i = 0; i < ND; i++)
    for (int j = 0; j < NP; j++)
      for (int l = 0; l < 4; l++) {  // x in [0,4], phi in [0,pi], psi in [0,2 pi] (the last two rounded up)
        Box B = {{grid(D0, D1, i, ND), grid(p0, p1, j, NP), (double)l, 0, 0},
                 {grid(D0, D1, i + 1, ND), grid(p0, p1, j + 1, NP), l + 1.0, 3.1415926535897936, 6.2831853071795872}, 0};
        jobs.push_back(B);
      }
  std::atomic<size_t> nx(0), done(0);
  std::vector<Stat> S(nt);
  std::vector<std::thread> th;
  for (int t = 0; t < nt; t++)
    th.emplace_back([&, t] { size_t i; while ((i = nx++) < jobs.size() && !fail) if (run(jobs[i], S[t])) done++; });
  for (auto &t : th) t.join();
  Stat T;
  for (auto &s : S) {
    for (int i = 0; i < 4; i++) T.n[i] += s.n[i];
    T.split += s.split;
    T.mn = std::min(T.mn, s.mn);
  }
  bool ok = !fail && done == jobs.size();
  printf("%s D[%.17g,%.17g] p[%.17g,%.17g] jobs %zu: direct %ld, empty %ld, neck %ld, split %ld, min certified bound %.3g\n", ok ? "PROVED" : "FAILED", D0, D1, p0, p1, jobs.size(), T.n[1], T.n[2], T.n[3], T.split, T.mn);
  return !ok;
}
