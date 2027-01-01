load "random_tests.m2"
n = 9; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {1,2,0})*(1-(1)*m {1,-1,0}), (1-(1)*m {2,1,1}), {{{-2,2,-2},{-2,-4,0}},{{-2,2,0},{-4,-2,-2}}}, "seed=1 case=28");
