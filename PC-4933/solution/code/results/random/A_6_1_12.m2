load "random_tests.m2"
n = 6; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(5)*m {2,-2,-2}), (1-(1)*m {2,-2,0})*(1-(1)*m {0,1,1}), {{{0,0,-8},{-8,8,0}},{{-4,0,0},{0,-4,-4}}}, "seed=1 case=12");
