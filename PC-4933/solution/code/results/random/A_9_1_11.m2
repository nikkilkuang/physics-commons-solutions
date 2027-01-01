load "random_tests.m2"
n = 9; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {2,-2,-2})*(1-(1)*m {1,1,0}), (1-(1)*m {1,1,2}), {{{-4,4,4},{-8,0,-4}},{{0,0,-4},{-4,-4,0}}}, "seed=1 case=11");
