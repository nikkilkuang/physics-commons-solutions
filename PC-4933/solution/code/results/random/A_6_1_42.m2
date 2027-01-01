load "random_tests.m2"
n = 6; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {1,1,-1})*(1-(1)*m {2,-2,0}), (1-(1)*m {1,2,0}), {{{0,-2,-2},{-2,-2,2}},{{-12,0,0},{0,-12,0}}}, "seed=1 case=42");
