load "random_tests.m2"
n = 8; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {2,-2,-2}), (1-(3)*m {0,2,-2})*(1-(7)*m {1,0,-1}), {{{0,-8,8},{-8,8,8}},{{0,-4,0},{-4,0,4}}}, "seed=1 case=12");
