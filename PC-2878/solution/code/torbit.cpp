// torbit.cpp -- prints the enclosure of B for one parameter box.   usage: torbit D0 D1 p0 p1
#include "orbit.hpp"
int main(int ac, char **av) {
  if (ac < 5) return 2;
  I D(atof(av[1]), atof(av[2])), p(atof(av[3]), atof(av[4]));
  Orb O = orbit(D, p);
  if (!O.ok) { printf("no enclosure\n"); return 1; }
  I P3 = cube(p), T = I(8) * PI * p * (I(1) + O.dT * sqr(P3)), al(dn(O.ac - O.r), up(O.ac + O.r)), u0 = P3 * al;
  double w = 0;
  for (int c = 0; c < NC; c++) w = std::max(w, std::max(O.b1[c].hi - O.b1[c].lo, O.b2[c].hi - O.b2[c].lo));
  printf("alpha in [%.8g,%.8g] Im u_B(0)/k in [%.10g,%.10g] T_B in [%.17g,%.17g] delta_T/p^6 in [%.6g,%.6g] max|u_B|/k<=%.6g max|u_B'|/k<=%.6g widest cell of b_B %.3g\n",
         al.lo, al.hi, u0.lo, u0.hi, T.lo, T.hi, O.dT.lo, O.dT.hi, ubound(O, P3, false), ubound(O, P3, true), w);
}
