load "safe.m2"
n = 9; R = laurent n; use R; m = v -> mono(R, v); t0 = cpuTime();
W = matrix{{1_R*(1-(8)*m {-1,0,0})*(1-(1)*m {-1,-2,0})*(1-(1)*m {0,1,-1}), 1_R*(1-(1)*m {-2,0,1}), 1_R*(1-(1)*m {-1,-2,0})*(1-(1)*m {0,1,-1}), 1_R*(1-(8)*m {-1,0,0})*(1-(1)*m {0,1,-1}), 1_R*(1-(8)*m {-1,0,0})*(1-(1)*m {-1,-2,0})}};
C = hc(dsum {matrix{{1_R*(1-(8)*m {-1,0,0}), 1_R*(1-(1)*m {-2,0,1})}}, matrix{{1_R*(1-(1)*m {-1,-2,0}), 1_R*(1-(1)*m {-2,0,1})}}, matrix{{1_R*(1-(1)*m {0,1,-1}), 1_R*(1-(1)*m {-2,0,1})}}}, onTop toList(3 : Id(R, 1)));
gW = groupTypeP(F0 W, n); gC = groupTypeP(C, n);
<< "A_9_1_18 planes=3 C= " << show2 gC << " W1= " << show2 gW << " match=" << (gC == gW) << " [" << round(1, cpuTime() - t0) << " s]" << endl << flush;
