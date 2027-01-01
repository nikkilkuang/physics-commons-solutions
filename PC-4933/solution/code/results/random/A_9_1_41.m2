load "random_tests.m2"
n = 9; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(8)*m {2,1,1}), (1-(1)*m {0,2,0})*(1-(8)*m {1,2,0}), {{{0,-4,0},{-8,0,-4}},{{-2,2,-2},{-2,-4,0}}}, "seed=1 case=41");
