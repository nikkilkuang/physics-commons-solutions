load "random_tests.m2"
n = 8; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {1,-1,-1})*(1-(3)*m {1,1,-1}), (1-(7)*m {1,-2,0}), {{{0,-2,2},{-2,2,2}},{{-2,-2,2},{-2,4,0}}}, "seed=1 case=50");
