# how the order of the choices depends on the form of the bound of rho-bar: exponents in (6.4), err_R with rho-bar <= C R^s, R=4 e^{1/eps2} R_3
import sympy as sp
s,th=sp.symbols('s vartheta',positive=True)
# (6.4): factor (1/R3)^2 * (1/R3)^2 * [int_{R3/2<r<R3} Y dV = 2pi int rho dA_q <= C R^s R3^2]  -> power of R3 (R ~ R3)
p64=sp.simplify(-2-2+s+2)
# err_R: oint Y |tr K|^2/H dA <= R^{-2 th} R * int rho-bar dl <= R^{-2th} R R^s R
perr=sp.simplify(-2*th+1+s+1)
print('power of R_3 in the inhomogeneous part of (6.4): ',p64,' -> tends to 0 iff s<2 ; s=1:',p64.subs(s,1))
print('power of R in err_R: ',perr,'; s=1:',sp.simplify(perr.subs(s,1)),' (<0 since 2 vartheta>3)')
