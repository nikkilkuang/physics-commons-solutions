load "random_tests.m2"
n = 8; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(5)*m {1,1,2}), (1-(1)*m {0,1,-1})*(1-(1)*m {2,-2,0}), {{{0,-2,2},{-2,-4,-2}},{{-8,0,-8},{-8,8,0}}}, "seed=1 case=29");
