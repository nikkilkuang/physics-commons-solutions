load "random_tests.m2"
n = 6; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {1,0,0}), (1-(5)*m {0,2,2})*(1-(5)*m {0,0,1}), {{{-4,0,0},{0,-4,-4}},{{-2,0,0},{0,0,-2}}}, "seed=1 case=28");
