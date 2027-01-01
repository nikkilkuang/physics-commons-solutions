"""M_IV = P(s,t) A(s,t) - 4 [ s^2 V(s/2,t) + t^2 V(s,t/2) ],  A = V(s,t) 2F1(-s,-t;1-s-t;-1)  (residue at s=n: n a_n(t), a_n(t)=[v^n]((1+v)/(1-v))^t >0 for t>0),
P = c s^2t^2+c1(s^2t+st^2)+c0(s^2+t^2)+e1 st+e2(s+t)+e3, leading coefficient in s: p(t)=1-2 ln2 (t-3/2)+c(t-3/2)^2, c=2."""
import os; os.environ["OMP_NUM_THREADS"]="1"
from flint import acb,arb,ctx
import math
ctx.dps=50
def consts(e=(20,4,4)):
    L2=acb(2).log(); C=acb(2); return C,-2*L2-3*C,1+3*L2+9*C/4,acb(4),acb(e[0]),acb(e[1]),acb(e[2])
CT=consts()
def P(s,t):
    C,C1,C0,Q0,E1,E2,E3=CT; return C*s*s*t*t+C1*(s*s*t+s*t*t)+C0*(s*s+t*t)+E1*s*t+E2*(s+t)+E3
M1=acb(-1)
def gr(s): return acb(2)**s*acb.pi().sqrt()*((1-s)/2).rgamma()        # Gamma(1-s/2)/Gamma(1-s), entire
def NA(s,t): return M1.hypgeom_2f1(-s,-t,1-s-t,regularized=True)
def N(s,t):
    return P(s,t)*NA(s,t)-4*(s*s*gr(s)*(1-s/2-t).rgamma()+t*t*gr(t)*(1-s-t/2).rgamma())
def Fn(s,t): return N(s,t)*(s+t).rgamma()*acb.pi()/(s*s)
