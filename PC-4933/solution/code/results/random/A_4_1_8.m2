load "random_tests.m2"
n = 4; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {2,-2,-2}), (1-(1)*m {0,2,2})*(1-(1)*m {1,-2,0}), {{{-8,0,0},{0,-8,-8}},{{0,-4,4},{-4,4,4}}}, "seed=1 case=8");
