"""Own S*_K (independent implementation): candidates of Prop. 3, nested brentq in scaled variables."""
import numpy as np
from scipy.optimize import brentq
pi=np.pi
def ch(r,ea,eb):
    a,b=1-ea,1-eb; Xa,Xb=ea*(2-ea),eb*(2-eb); m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
    d=pi*m*(3+a+b-a*b)/(4*Xa*Xb*(1+a)*(1+b))     # E-J1-J2
    J1=pi*a*m/(2*Xa**2*Xb); J2=pi*b*m/(2*Xa*Xb**2); S=pi**2*(r*r+a*a)*(r*r+b*b)/(2*r*Xa*Xb)
    T=(r*(1+r*r)*(1/(r*r+a*a)+1/(r*r+b*b))-1/r)/(2*pi); return d,J1,J2,S,T,a*(1+r*r)/(r*r+a*a),b*(1+r*r)/(r*r+b*b)
def bisect(f,lo,hi,n=200):
    flo=f(lo)
    for _ in range(n):
        mid=(lo+hi)/2
        if (f(mid)>0)==(flo>0): lo=mid
        else: hi=mid
        if hi-lo<1e-15*max(1,abs(lo)): break
    return (lo+hi)/2
def rank2(d,J2):
    """hole with r^2=a, angular momentum J2, E-J1-J2=d : returns (a-state, charges)"""
    def ebof(ea):
        if J2<=0: return 1.
        r=np.sqrt(1-ea); g=lambda L:np.log(max(ch(r,ea,np.exp(L))[2],1e-300)/J2); return np.exp(bisect(g,-60.,-1e-15))
    def g(L):
        ea=-np.expm1(L) if False else np.exp(L); return ch(np.sqrt(1-ea),ea,ebof(ea))[0]-d
    L=bisect(g,-40.,-1e-13); ea=np.exp(L); eb=ebof(ea); return ch(np.sqrt(1-ea),ea,eb),ea,eb
def rank4(d):
    g=lambda L:ch(np.sqrt(1-np.exp(L)),np.exp(L),np.exp(L))[0]-d; e=np.exp(bisect(g,-40.,-1e-13)); return ch(np.sqrt(1-e),e,e),e
def sstar(d,J1,J2):
    J1,J2=sorted((abs(J1),abs(J2)),reverse=True); c,e=rank4(d)
    if c[1]<=J2: return c[3],4
    c,ea,eb=rank2(d,J2)
    if c[1]<=J1 and c[6]<=1+1e-9: return c[3],2
    return np.nan,0     # bare hole region: not needed for the rings (reported separately)
if __name__=='__main__':
    import json,sys
    D='scratch/review5/solution/data/'; 
    for fn in('rows_rings.json','rows_saturns.json'):
        R=json.load(open(D+fn))['rows']; w=0; n=0; nb=0; mx=(0,); ph={}
        for t in R:
            for r in R[t]:
                s,p=sstar(r['delta'],r['J1'],r['J2']); ph[p]=ph.get(p,0)+1
                if p==0: nb+=1; continue
                w=max(w,abs(s/r['Sst']-1)); n+=1; q=r['S']/s
                if q>mx[0]: mx=(q,r['kap'],r['O1'],r['O2'],r['delta']+r['J1']+r['J2'])
        print(fn,'n=',n,'bare-hole region:',nb,'phases',ph,' max rel diff of S* to the stored value %.1e'%w,' largest S/S* =%.4f at kappa=%.4f O1=%.4f O2=%.2f E=%.4g'%mx)
