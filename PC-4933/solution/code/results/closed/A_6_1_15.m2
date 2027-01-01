load "safe.m2"
n = 6; R = laurent n; use R; m = v -> mono(R, v); t0 = cpuTime();
W = matrix{{1_R*(1-(5)*m {0,0,-2})*(1-(1)*m {0,2,0})*(1-(5)*m {-3,2,0}), 1_R*(1-(5)*m {2,0,-4}), 1_R*(1-(1)*m {0,2,0})*(1-(5)*m {-3,2,0}), 1_R*(1-(5)*m {0,0,-2})*(1-(5)*m {-3,2,0}), 1_R*(1-(5)*m {0,0,-2})*(1-(1)*m {0,2,0})}};
C = hc(dsum {matrix{{1_R*(1-(5)*m {0,0,-2}), 1_R*(1-(5)*m {2,0,-4})}}, matrix{{1_R*(1-(1)*m {0,2,0}), 1_R*(1-(5)*m {2,0,-4})}}, matrix{{1_R*(1-(5)*m {-3,2,0}), 1_R*(1-(5)*m {2,0,-4})}}}, onTop toList(3 : Id(R, 1)));
gW = groupTypeP(F0 W, n); gC = groupTypeP(C, n);
<< "A_6_1_15 planes=3 C= " << show2 gC << " W1= " << show2 gW << " match=" << (gC == gW) << " [" << round(1, cpuTime() - t0) << " s]" << endl << flush;
