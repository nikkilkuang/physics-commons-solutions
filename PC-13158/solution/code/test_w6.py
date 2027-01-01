"""Zero modes of the dimension-6 operators of the vacuum family (at7.W6), three checks.
 1. exact: L_1 annihilates J_{-1}^3|0>, J_{-1}^5|0>, (4 J_{-3}J_{-1}^2-3 J_{-2}^2 J_{-1})|0>, and these are all Z2-odd quasi-primaries of weight 3 and 5 (rational linear algebra)
 2. residue of the second-order coefficient of V at w=2 (V*V -> dimension 6, spin 0) = (4/9) k_L(k_L^2-1/4) k_R(k_R^2-1/4) for the levels p, t, plaq, (0,1/2)
 3. residues of the g^2 b coefficients at w=1 = combination of the two spin-4 zero modes: two numbers for four levels"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import theory as th, at7, numpy as np
from fractions import Fraction as F
def parts(n,m=None):
    m=m or n
    if n==0: yield (); return
    for k in range(min(n,m),0,-1):
        for p in parts(n-k,k): yield (k,)+p
def L1(p):        # L_1=sum_{k>=1} J_{1-k-... }: [L_1,J_{-k}]=k J_{1-k}, J_0=0 on the vacuum
    o={}
    for i,k in enumerate(p):
        if k==1: continue
        q=tuple(sorted(p[:i]+(k-1,)+p[i+1:],reverse=True)); o[q]=o.get(q,0)+F(k)
    return o
for n in range(1,7):
    for odd in (1,0):
        S=[p for p in parts(n) if len(p)%2==odd]; T=[p for p in parts(n-1) if len(p)%2==odd] if n>1 else []
        M=np.array([[float(L1(p).get(t,0)) for p in S] for t in T]) if T and S else np.zeros((0,len(S))); r=np.linalg.matrix_rank(M) if M.size else 0
        if len(S)-r: print(f'weight {n}, {"odd" if odd else "even"} under J->-J: {len(S)-r} quasi-primary field(s)',end='; ')
        if n in (3,5) and odd:
            for v in ({(1,)*n:1},{(3,1,1):4,(2,2,1):-3} if n==5 else {}):
                t={}
                for p,c in v.items():
                    for q,a in L1(p).items(): t[q]=t.get(q,0)+c*a
                if v: print('L_1',v,'=',{q:a for q,a in t.items() if a} or 0,end='; ')
print()
Z=lambda k:k*(k*k-.25); y=.25; lv=lambda y:{'p':(y**.5,1),'t':(2*y**.5,1),'pl':(.5*y**-.5,-1),'h':(.25*y**-.5,-1)}
for k,(a,s) in lv(y).items(): print(f'g^2 coefficient, residue at w=2, level {k:2}: {float(th._D[k](2.0)):+.5f}   (4/9) Z(kL)Z(kR) = {4/9*Z(a)*Z(s*a):+.5f}')
print('                                 sigma, ground state:',round(float(th._D['s'](2.0)),6),round(float(th._D['0'](2.0)),6))
y=3/16
for b,nm in ((0,'T^2'),(1,'W4')):
    r=np.array([at7.QVR1[k,b] for k in lv(y)]); A=np.array([[s*(a**6-5/6*a**4),s*a*a] for a,s in lv(y).values()]); c=np.linalg.lstsq(A,r,rcond=None)[0]
    print(f'g^2 x {nm:3}: residues at w=1 (p,t,plaq,h)',np.round(r,6),' two-parameter fit',np.round(A@c,6),' coefficients',np.round(c,5),' sigma, ground state %.1e %.1e'%(at7.QVR1['s',b],at7.QVR1['0',b]))
print('at7.W6(k,x) at x=.3:',{k:tuple(round(z,6) for z in at7.W6(k,.3)) for k in ('p','t','pl','s')})
