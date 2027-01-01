load "safe.m2"
n = 8; R = laurent n; use R; m = v -> mono(R, v); t0 = cpuTime();
W = matrix{{1_R*(1-(1)*m {-2,2,0})*(1-(1)*m {-2,-2,0})*(1-(1)*m {0,0,2}), 1_R*(1-(5)*m {0,-2,0})*(1-(1)*m {0,-2,0}), 1_R*(1-(1)*m {0,0,2}), 1_R*(1-(1)*m {-2,2,0})*(1-(1)*m {-2,-2,0})}};
C = hc(dsum {matrix{{1_R*(1-(1)*m {-2,2,0})*(1-(1)*m {-2,-2,0}), 1_R*(1-(5)*m {0,-2,0})*(1-(1)*m {0,-2,0})}}, matrix{{1_R*(1-(1)*m {0,0,2}), 1_R*(1-(5)*m {0,-2,0})*(1-(1)*m {0,-2,0})}}}, onTop toList(2 : Id(R, 1)));
gW = groupTypeP(F0 W, n); gC = groupTypeP(C, n);
<< "A_8_1_41 planes=2 C= " << show2 gC << " W1= " << show2 gW << " match=" << (gC == gW) << " [" << round(1, cpuTime() - t0) << " s]" << endl << flush;
