load "random_tests.m2"
n = 4; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {0,1,1})*(1-(1)*m {0,1,-1}), (1-(1)*m {1,-1,1}), {{{0,-2,-2},{-2,2,-2}},{{-2,0,0},{0,-2,2}}}, "seed=1 case=19");
