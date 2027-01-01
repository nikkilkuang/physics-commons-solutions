load "random_tests.m2"
n = 4; R = laurent n; use R; m = v -> mono(R, v);
testA(n, (1-(1)*m {0,1,0}), (1-(3)*m {1,0,-1})*(1-(1)*m {1,0,1}), {{{0,-2,0},{-2,0,2}},{{0,-2,0},{-2,0,-2}}}, "seed=1 case=14");
