load "safe.m2"
n = 8; R = laurent n; use R; m = v -> mono(R, v); t0 = cpuTime();
W = matrix{{1_R*(1-(3)*m {-1,1,0})*(1-(1)*m {-1,0,1})*(1-(1)*m {0,-2,0}), 1_R*(1-(1)*m {-1,0,-2}), 1_R*(1-(1)*m {-1,0,1})*(1-(1)*m {0,-2,0}), 1_R*(1-(3)*m {-1,1,0})*(1-(1)*m {0,-2,0}), 1_R*(1-(3)*m {-1,1,0})*(1-(1)*m {-1,0,1})}};
C = hc(dsum {matrix{{1_R*(1-(3)*m {-1,1,0}), 1_R*(1-(1)*m {-1,0,-2})}}, matrix{{1_R*(1-(1)*m {-1,0,1}), 1_R*(1-(1)*m {-1,0,-2})}}, matrix{{1_R*(1-(1)*m {0,-2,0}), 1_R*(1-(1)*m {-1,0,-2})}}}, onTop toList(3 : Id(R, 1)));
gW = groupTypeP(F0 W, n); gC = groupTypeP(C, n);
<< "A_8_1_10 planes=3 C= " << show2 gC << " W1= " << show2 gW << " match=" << (gC == gW) << " [" << round(1, cpuTime() - t0) << " s]" << endl << flush;
