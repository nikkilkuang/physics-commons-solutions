load "random_tests.m2"
n = 4; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {0,1,1}), (1-(1)*m {2,-2,-2})*(1-(1)*m {0,1,-1}), {{{-4,0,0},{0,-4,-4}},{{0,-4,0},{0,0,-4}}}, "seed=1 case=13");
