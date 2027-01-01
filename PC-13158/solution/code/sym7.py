"""Exact symmetries on the separatrix of the flow: test of the coefficients of order g^2, g^3, g^4 and determination of k5 (term k5 g^5 in dg/dt).   usage: sym7.py  -> ../data/record7/sym.json, sym.txt (standard output)
Theory with V only (gam=0), y=x_p (Potts side), 1/(16 x_p) (KT side), w=16y-2:
   e_j = X_j(w) + C_j(w) g + D_j(w) g^2 + F_j(w) g^3 + H_j(w) g^4,     dw/dt = -2g^2+2g^4,  dg/dt = -w g-(3/2)g^3+k5 g^5.
The separatrix w = sqrt2 g + a2 g^2 + a3 g^3 + a4 g^4 is carried into itself by the flow; this gives a2=-1/2, a3=-sqrt2/8, a4=k5/5+1/20 (computer algebra, below).
On this line the symmetry is larger: KT point SU(2): x_p (S^z=+-1) is degenerate with the lower member of the x_plaq pair (S^z=0), x_h(w,g)=x_res(w,-g);   Potts point S4: x_p = x_sigma.
Solving each condition order by order for a2, a3, a4 tests the tables (a2, a3) and gives k5=5 a4-1/4.  The tables have a pole-free form and are interpolated to w=0 by polynomials of different degree and range."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math,numpy as np,sympy as sp,theory as th
from atdata import DATA
R2=math.sqrt(2)
def invariance():
    g,k5,a2,a3,a4=sp.symbols('g k5 a2 a3 a4'); w=sp.sqrt(2)*g+a2*g**2+a3*g**3+a4*g**4; eq=sp.expand(sp.diff(w,g)*(-w*g-sp.Rational(3,2)*g**3+k5*g**5)+2*g**2-2*g**4); s={}
    assert sp.simplify(eq.coeff(g,2))==0
    for n,a in ((3,a2),(4,a3),(5,a4)): s[a]=sp.simplify(sp.solve(eq.coeff(g,n).subs(s),a)[0])
    return s[a2],s[a3],s[a4]
def taylor(x,y,deg,n=4):
    """Taylor coefficients 0...n at w=0 of the polynomial of degree deg fitted to the table, and the rms deviation"""
    c=np.polynomial.polynomial.polyfit(x,y,deg); r=np.sqrt(np.mean((np.array(y)-np.polynomial.polynomial.polyval(np.array(x),c))**2)); c=list(c[:n+1]); return c+[0.]*(n+1-len(c)),float(r)
def of(f,x,deg): return taylor(x,[float(f(v)) for v in x],deg)
def on_line(c,a,k):
    """g^k sum_i c_i w(g)^i, truncated at g^4"""
    o=np.zeros(5); p=np.array([1.,0,0,0,0]); W=np.array(a)
    for ci in c: o+=ci*p; p=np.convolve(p,W)[:5]
    return np.r_[np.zeros(k),o[:5-k]]
def solve(E1,E2):
    """E = (X,C,D,F,H), Taylor coefficients;  E1=E2 order by order for a2,a3,a4;  also the mismatch at order g"""
    a=[0.,R2,0.,0.,0.]; d=lambda a:sum(on_line(c,a,k)-on_line(q,a,k) for k,(c,q) in enumerate(zip(E1,E2))); r=float(d(a)[1])
    for n in (2,3,4): q=d(a)[n]; b=list(a); b[n]+=1.; a[n]=-q/(d(b)[n]-q)
    return a[2:],r
if __name__=='__main__':
    s=invariance(); print('separatrix: a2 =',s[0],', a3 =',s[1],', a4 =',s[2]); wd=[-.05,-.029,.011,.03,.05,.07,.09,.11,.13,.151]; L4=-math.log(4); o={'KT':[],'Potts':[]}
    D={n:of(lambda v:th.Dv(n,v),wd,6)[0] for n in ('h','t','p')}; D['s']=of(lambda v:th.Dv('s',v),[.02,.07,.12,.17,.22,.27,.32,.37],6)[0]
    Xh=[.5*(-.5)**k for k in range(5)]; Xt=[.5,.25]; Cs=[R2/16*L4**k/math.factorial(k) for k in range(5)]; Z=[0.]; vw=list(th._vw); sw=list(th._sw); hs=[v for v in sw if v>.1]
    for top in (.2,.3,.5):
        x=[v for v in vw if v<top]; F,rf=of(th._Fs,x,3)
        for dg in (1,2,3):
            if dg>len(x)-3: continue
            H,rh=taylor(x,[float(th._Hs['h'](v)-th._Hs['t'](v)) for v in x],dg); a,r=solve((Xh,Z,D['h'],Z,H),(Xt,[-1/R2],D['t'],[-v for v in F],Z)); o['KT'].append(dict(range=[x[0],x[-1]],deg=dg,a=a,k5=5*a[2]-.25,rms=rh,first=r))
    for top in (.5,.6,.8,1.0):
        for dg in (2,3,4):
            x=[v for v in sw if v<.5]; F,rf=of(th._FS,x,4); q=[v for v in hs if v<top]
            if dg>len(q)-3: continue
            H,rh=of(th._HS,q,dg); P,rp=of(th._Hs['p'],[v for v in vw if v<.5],3); a,r=solve(([.125,1/16],Z,D['p'],Z,P),([.125],Cs,D['s'],F,H)); o['Potts'].append(dict(range=[q[0],q[-1]],deg=dg,a=a,k5=5*a[2]-.25,rms=rh,rmsp=rp,first=r))
    for k in o:
        for q in o[k]: print(f"{k:5s} g^4 table w={q['range'][0]:+.2f}...{q['range'][1]:.2f}, degree {q['deg']} (rms {q['rms']:.1e}): a2 = {q['a'][0]:+.6f}  a3 = {q['a'][1]:+.6f} (exact {-R2/8:+.6f})  a4 = {q['a'][2]:+.4f}  k5 = {q['k5']:+.3f}")
    json.dump(o,open(os.path.join(DATA,'record7/sym.json'),'w'))
