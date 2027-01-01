load "random_tests.m2"
n = 8; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(7)*m {1,1,1})*(1-(1)*m {0,2,-2}), (1-(1)*m {0,1,1}), {{{-2,0,0},{0,-2,-2}},{{0,-8,0},{0,0,-8}}}, "seed=1 case=28");
