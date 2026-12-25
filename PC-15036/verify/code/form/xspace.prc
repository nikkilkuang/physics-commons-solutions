* x-space calculus with derivative operators D(k) acting to the right, up to a wall W.
* fields are products of non-commuting X(i) (=x_i), Y(i) (=E_ij x_j), RR(n) = r^(n(2-d)), R2(n)=(r^2)^n, EX(n)=(E_xx)^n
#procedure xderiv
repeat;
id once D(k?)*X(i?) = X(i)*D(k) + d_(k,i);
id once D(k?)*Y(i?) = Y(i)*D(k) + e2(k,i);
id once D(k?)*RR(n?) = RR(n)*D(k) + n*(2-d)*X(k)*R2(-1)*RR(n);
id once D(k?)*R2(n?) = R2(n)*D(k) + 2*n*X(k)*R2(n-1);
id once D(k?)*EX(n?) = EX(n)*D(k) + 2*n*Y(k)*EX(n-1);
id once D(k?)*W = 0;
endrepeat;
.sort
id W = 1;
id X(i?) = x(i);
id Y(i?) = y(i);
id RR(n?) = r^n;
id R2(n?) = r2^n;
id EX(n?) = Exx^n;
#call simp
#endprocedure
#procedure simp
repeat;
id e2(i?,i?) = 0;
id e2(i?,x) = y(i);
id e2(x,i?) = y(i);
id x.x = r2;
id x.y = Exx;
endrepeat;
#endprocedure
#procedure eavg
* average over rotations of the traceless symmetric tensor E (projects on the monopole)
id Exx^2 = e2(N1_?,N2_?)*e2(N3_?,N4_?)*x(N1_?)*x(N2_?)*x(N3_?)*x(N4_?);
#endprocedure
