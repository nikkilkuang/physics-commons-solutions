"""Rational enclosure for the first loss of timelikeness at angular ratio one million."""
from fractions import Fraction as F
from math import comb, lcm, prod
import sympy as sp
from verify_ring_frame import bernstein, convex_certificate, coords, local_box, metric_polynomial, u, t, x, j


def bounds(poly, box):
    coeff = bernstein(poly, box)
    scale = prod(lcm(lo.denominator,hi.denominator)**power*lcm(*(comb(power,i) for i in range(power+1)))
                 for power,(lo,hi) in zip(poly.degree_list(),box))
    return F(min(coeff.flat),scale), F(max(coeff.flat),scale)


def enclose_u(T):
    T = F(T)
    def sign(U):
        return (10**6*(1+T)*U)**2-T*(1+U**2)**2
    lo,hi = F(0),F(1,10**6)
    assert sign(lo)<0<sign(hi)
    for _ in range(105):
        mid = (lo+hi)/2
        if sign(mid)<0:
            lo = mid
        else:
            hi = mid
    return lo,hi


def at_point(expr,T):
    U,V = enclose_u(T)
    X,J = F('-0.000000496373185880046092'),F('0.695620617449341888')
    p = sp.Poly(expr.subs({t:T,x:X,j:J}),u)
    lo=hi=F(0)
    for (i,),c in p.terms():
        c=F(c)
        a,b=c*U**i,c*V**i
        lo+=min(a,b)
        hi+=max(a,b)
    return lo,hi


def check():
    f = metric_polynomial().as_expr()
    fl,fh = bounds(sp.Poly(f.diff(t),coords),local_box)
    ul,uh = bounds(sp.Poly(f.diff(u),coords),local_box)
    assert fh<-1 and max(-ul,uh)<1
    # At fixed d, 0 < du/dt < 1 on our thin interval; thus the minimum crosses only once.
    # verify_ring_frame gives B^T Hess f B >= 38 I, with ||B||_F^2=409.
    assert convex_certificate(sp.Poly(f,coords)) > 38
    assert F(38,409)>F(1,12)
    L, R = F('0.93756489708142034049'), F('0.93756489708142034051')
    fL = at_point(f,L)[0]
    dx,dj = [max(map(abs,at_point(f.diff(z),L))) for z in (x,j)]
    lower = fL-6*(dx**2+dj**2)
    upper = at_point(f,R)[1]
    assert lower>F(1,10**20) and upper < -F(1,10**20)
    print("First null-orbit shape, rigorous rational enclosure: 0.93756489708142034049 < t* < 0.93756489708142034051")


if __name__ == '__main__':
    check()
