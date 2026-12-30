"""Fast exact check of linear operator identities on Kerr, |a| = M = 1.
Functions are f = e^{-i w t + i m phi} * F(r, theta); every operator used is t- and phi-invariant, so this loses nothing.
F and its derivatives are treated as independent symbols, sin^2 is reduced to 1 - cos^2, and the numerator of the residual is
checked to vanish as a polynomial."""
import sympy as sp
r,w,m,C,Sn=sp.symbols('r omega m C S')          # C = cos(theta), S = sin(theta)
I=sp.I
class Fn:
    """A finite sum  sum_{i,j} coef[i,j](r,C,S) * d_r^i d_theta^j F."""
    def __init__(self,c): self.c={k:v for k,v in c.items() if v!=0}
    def __add__(self,o):
        o=o if isinstance(o,Fn) else Fn({}) if o==0 else NotImplemented
        c=dict(self.c)
        for k,v in o.c.items(): c[k]=c.get(k,0)+v
        return Fn(c)
    __radd__=__add__
    def __mul__(self,q): return Fn({k:v*q for k,v in self.c.items()})
    __rmul__=__mul__
    def __neg__(self): return self*(-1)
    def __sub__(self,o): return self+(-o)
    def __truediv__(self,q): return self*(1/sp.sympify(q))
def dth_coef(v): return sp.diff(v,C)*(-Sn)+sp.diff(v,Sn)*C
def dr(f):
    o={}
    for (i,j),v in f.c.items():
        o[(i,j)]=o.get((i,j),0)+sp.diff(v,r); o[(i+1,j)]=o.get((i+1,j),0)+v
    return Fn(o)
def dth(f):
    o={}
    for (i,j),v in f.c.items():
        o[(i,j)]=o.get((i,j),0)+dth_coef(v); o[(i,j+1)]=o.get((i,j+1),0)+v
    return Fn(o)
def dt(f): return f*(-I*w)
def dph(f): return f*(I*m)
F=Fn({(0,0):sp.Integer(1)})
def iszero(v):
    n,_=sp.fraction(sp.together(v))
    p=sp.Poly(sp.expand(n),Sn)
    e=0
    for (k,),co in p.terms(): e+=co*(1-C**2)**(k//2)*Sn**(k%2)
    return sp.expand(e)==0
OK=[True]
def chk(name,f):
    if isinstance(f,Fn): good=all(iszero(v) for v in f.c.values())
    else: good=iszero(f)
    OK[0]&=good; print(('PASS ' if good else 'FAIL ')+name,flush=True); return good
Dl=(r-1)**2; Sg=r**2+C**2; kap=r-I*C; kapb=r+I*C
e4=lambda f:((r**2+1)*dt(f)+Dl*dr(f)+dph(f))/Sg
e3=lambda f:dt(f)*((r**2+1)/Dl)-dr(f)+dph(f)/Dl
e1=lambda f:(dt(f)*(Sn*C)+dth(f)*r+dph(f)*(C/Sn))/Sg
e2=lambda f:(dt(f)*(r*Sn)-dth(f)*C+dph(f)*(r/Sn))/Sg
Ep=lambda f:e1(f)+e2(f)*I
Em=lambda f:e1(f)-e2(f)*I
Dp=lambda f:dth(f)+(dt(f)*Sn+dph(f)/Sn)*I
Dm=lambda f:dth(f)-(dt(f)*Sn+dph(f)/Sn)*I
def box_times_Sigma(f):
    """Sigma * box_g f from the inverse Kerr metric in Boyer-Lindquist coordinates (checked against (2.7) in part A)."""
    A=(r**2+1)**2-Dl*Sn**2
    g_tt=-A/Dl; g_tp=-((r**2+1)-Dl)/Dl; g_pp=(Dl-Sn**2)/(Dl*Sn**2)
    return dt(dt(f))*g_tt+dt(dph(f))*(2*g_tp)+dph(dph(f))*g_pp+dr(dr(f)*Dl)+dth(dth(f)*Sn)/Sn
def teuk(s,f):
    """Sigma * (3.27), with the lower-order terms of (3.27) carrying Sigma^-1 (the printed Sigma^-2 is dimensionally off)."""
    return box_times_Sigma(f)+dr(f)*(2*s*(r-1))+dph(f)*(2*s*((r-1)/Dl+I*C/Sn**2))\
        +dt(f)*(2*s*((r**2-1)/Dl-r-I*C))+f*(s-C**2/Sn**2)
