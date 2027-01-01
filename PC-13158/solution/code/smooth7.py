"""Quality of the largest row sizes without theory: every size is predicted from the five next smaller ones by a polynomial in 1/L; the errors must continue smoothly with L (a wrong eigenvalue would show up as a jump).
The same for the partner levels (odd N; -N ln|q|/pi, errors at N=17, 19, 21).
usage: smooth.py [xi,...]   -> table: error at L=20, 22, 24 for every level (c: difference of the free energies times 6L^2/pi)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from atdata import *
from at7 import ODDDATA
from fractions import Fraction as F
D=load_diag(); R=load_row(); XI=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else sorted({x for x,n in R if n==24})
def err(y,M,K):
    """data minus polynomial of degree 4 in 1/n through the five next smaller sizes, exact arithmetic"""
    ns=sorted(y); y0=y[ns[-1]]; o=[]
    for m in M:
        if m not in y: continue
        p=[n for n in ns if n<m][-5:]; v=F(0)
        for a in p:
            L=F(1)
            for b in p:
                if b!=a: L*=(F(1,m)-F(1,b))/(F(1,a)-F(1,b))
            v+=L*F(y[a]-y0)
        o.append(float(F(y[m]-y0)-v)*K(m))
    return ' '.join(f'{e:+.1e}' for e in o)
for xi in XI:
    ns=sizes(R,xi); T=json.load(open(os.path.join(DATA,f'record7/xi_{xi:g}.json')))['ref']['Tc']; t=[]
    for k in ('c','s','p','t','pl','sp'):
        y={n:float(fval(D,xi,R[(xi,n)],'row',T)[0] if k=='c' else val(R[(xi,n)],ROW[k],T)[0]) for n in ns}; t.append(f"{k}: "+err(y,(20,22,24),(lambda m:6*m*m/np.pi) if k=='c' else (lambda m:1)))
    for k in ('pb','tb','plb'):
        y={n:(o[k]+o['d'+k]*(T-o['T']))/n for (x,n),o in ODDDATA.items() if x==xi and k in o}; t.append(f"{k}: "+err(y,(17,19,21),lambda m:-m*m/np.pi))
    print(f'xi={xi:<4} '+' | '.join(t),flush=True)
