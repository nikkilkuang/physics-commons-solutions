load "random_tests.m2"
n = 4; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {2,-2,0}), (1-(3)*m {0,0,2})*(1-(1)*m {1,2,0}), {{{0,0,-8},{-8,8,0}},{{-12,0,0},{0,-12,0}}}, "seed=1 case=7");
