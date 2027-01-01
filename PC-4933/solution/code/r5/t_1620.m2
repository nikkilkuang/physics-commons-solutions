load "r5_lib.m2"
-- the family of #1620 ("Generalization of the arithmetic check in 6"): one spin per vertex, k stacks with primitive heights h_i = (a_i,b_i) in two coordinates;
-- electric sector S = R_n/(prod (u_i - 1), z - 1), u_i = x^(-b_i) y^(a_i).  #1620: C_0 = Z_n^M, F = W_1(electric) = Z_n^M, M = sum_{i<j} |det(h_i,h_j)|.
n = value scriptCommandLine#1; hs = value scriptCommandLine#2;
k = #hs; M = sum flatten apply(k, i -> apply(i, j -> abs(hs#i#0*hs#j#1 - hs#i#1*hs#j#0)));
a = product(hs, h -> 1 - mon{-h#1, h#0, 0}); b = 1 - mon{0,0,1};
sig = matrix{{bar a, 0}, {bar b, 0}, {0, -b}, {0, a}};
<< "M = " << M << "  (#1620 gives W_1 = Z_n^(2M) = Z_n^" << 2*M << " for both sectors together)" << endl;
analyze("heights " | toString hs, n, sig, apply(hs, h -> {{-h#1, h#0, 0},{0,0,1}}), scriptCommandLine#3);
