"""Independent recomputation: cut, first-law integration (own scheme, global least squares of the offsets of all runs), S* (own root finding), ratios, maxima.
Uses only the *.jsonl files.  usage: python3 -I own.py DATA_DIR OUT.json"""
import json,glob,os,re,sys,numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
from scipy.optimize import brentq
pi=np.pi; D=sys.argv[1]
def load(t): return [json.loads(l) for l in open(os.path.join(D,t+'.jsonl'))]
tags=sorted(os.path.basename(f)[:-6] for f in glob.glob(D+'/*.jsonl'))
LIM=[t for t in tags if re.match(r'(LT|Y\d|Z0|Z1[0-9][hij]?$|Z11|LB|M3|QT)',t)]
STR=[t for t in tags if t.startswith('STR')]
SAT=[t for t in tags if re.match(r'(S[1-9]$|S1[01]$|S2[01]$|SA|T\d|TS|TK|QS)',t)]
RING=[t for t in tags if t not in LIM+STR+SAT]
# repeats used only for resolution.py according to README: Q*, W*, ZA*
def z(r): return r['xi2']*min(1,r['S']**(2/3))
def cut(L,zmax=.1):
    M=[]
    # leading records outside the cut: skipped
    i=0
    while i<len(L) and not ok(L[i],zmax): i+=1
    for r in L[i:]:
        if not ok(r,zmax): break
        M.append(r)
    return M
def ok(r,zmax): return r['kerr']<1e-3 and z(r)<zmax and max(r.get('axes',[0]))<5e-3
def x(r): return np.array([np.log(r['kap']),np.log(r['O1']-1),r['O2']])
def integ(L):
    """Phi along the run from 0: on each straight stretch a cubic spline in arclength of log S, log J1, J2 with 16-point Gauss; parameter along the run = chord length, components of path interpolated linearly"""
    X=np.array([x(r) for r in L]); n=len(L); ph=np.zeros(n); i=0
    g,w=np.polynomial.legendre.leggauss(12)
    while i<n-1:
        j=i+1; d=(X[j]-X[i]); ln=np.linalg.norm(d)
        if ln<1e-9: ph[j]=ph[i]; i=j; continue
        d/=ln
        while j+1<n:
            e=X[j+1]-X[j]; l=np.linalg.norm(e)
            if l<1e-9 or np.abs(e/l-d).max()>1e-4: break
            j+=1
        s=np.array([np.linalg.norm(X[k]-X[i]) for k in range(i,j+1)])
        Y=np.array([[np.log(r['S']),np.log(abs(r['J1'])),r['J2']] for r in L[i:j+1]])
        f=CubicSpline(s,Y) if len(s)>=4 else (CubicSpline(s,Y,bc_type='natural') if len(s)==3 else (lambda q,Y=Y,s=s:Y[0]+np.outer(np.asarray(q)/s[1],Y[1]-Y[0])))
        for k in range(len(s)-1):
            h=s[k+1]-s[k]; q=s[k]+h*(g+1)/2; v=f(q); P=X[i]+np.outer(q,d); kap=np.exp(P[:,0]); om=np.exp(P[:,1])
            I=-(np.exp(v[:,0])*kap*d[0]/(2*pi)+np.exp(v[:,1])*om*d[1]+v[:,2]*d[2]); ph[i+k+1]=ph[i+k]+h/2*(w*I).sum()
        i=j
    return ph
def flatring(w):
    """exact balanced Emparan-Reall ring (hep-th/0608012), scaled to Omega=1, kappa/Omega=w"""
    nu=1/np.sqrt(1+4*w*w); la=2*nu/(1+nu*nu); R=np.sqrt((la-nu)/(la*(1+la)))
    J=pi*R**3/2*np.sqrt(la*(la-nu)*(1+la))/(1-nu)**2; A=8*pi**2*R**3*nu**1.5*np.sqrt(la*(1-la*la))/((1-nu)**2*(1+nu)); return A/4,J
def seed(r):
    O=r['O1']; w=r['kap']/O; s,j=flatring(w); e=1/O**2; cs=(r['S']*O**3/s-1)/e; cj=(r['J1']*O**3/j-1)/e
    return s*w/(2*pi)*(e/2+cs*e*e/4)+j*(e/2+cj*e*e/4)
# ---------- S* --------------------------------------------------------------
def sstar(d,J1,J2):
    """own: candidates rank 4, rank 2 (gas in J1), bare hole; d=E-J1-J2, J1>=J2>=0"""
    J1,J2=abs(J1),abs(J2); sw=J2>J1
    if sw: J1,J2=J2,J1
    # rank 4: pi a(3-a)/(8(1-a)^2)=d
    a=brentq(lambda a:pi*a*(3-a)/8-d*(1-a)**2,0,1); Jh=pi*a*a/4/(1-a)**3
    if J2>=Jh: return pi**2*a**1.5/2/(1-a)**2,2
    # rank 2: r^2=a, unknown a,b : J2=pi b m/(2 Xa Xb^2), m=(1+a)^2(a+b^2)/2 ; d=pi m(3+a+b-ab)/(4 Xa Xb (1+a)(1+b))
    def b_of(a):
        if J2==0: return 0.
        m=lambda b:(1+a)**2*(a+b*b)/2
        return brentq(lambda b:pi*b*m(b)-J2*2*(1-a*a)*(1-b*b)**2,0,1,xtol=1e-15,rtol=1e-14)
    def dd(a):
        b=b_of(a); m=(1+a)**2*(a+b*b)/2; return pi*m*(3+a+b-a*b)-d*4*(1-a*a)*(1-b*b)*(1+a)*(1+b)
    a=brentq(dd,1e-12,1-1e-12,xtol=1e-15,rtol=1e-14); b=b_of(a); m=(1+a)**2*(a+b*b)/2; Xa,Xb=1-a*a,1-b*b
    Ja=pi*a*m/(2*Xa**2*Xb)
    if J1>=Ja: return pi**2*(a+a*a)*(a+b*b)/(2*np.sqrt(a)*Xa*Xb),1
    return np.nan,0      # bare hole: handled by brute force below
def brute(d,J1,J2,n=6):
    """independent maximisation over Kerr-AdS5 seeds (r,a,b) with E-E_h >= |J1-J1h|+|J2-J2h|: for given (a,b) the largest admissible r by scan+bisection, then Nelder-Mead in (a,b)"""
    from scipy.optimize import minimize
    E=d+J1+J2
    def slack(r,ea,eb):
        a,b=1-ea,1-eb; Xa,Xb=ea*(2-ea),eb*(2-eb); m=(r*r+a*a)*(r*r+b*b)*(1+r*r)/(2*r*r)
        Eh=pi*m*(2*Xa+2*Xb-Xa*Xb)/(4*Xa**2*Xb**2); j1=pi*a*m/(2*Xa**2*Xb); j2=pi*b*m/(2*Xa*Xb**2)
        dh=pi*m*(3+a+b-a*b)/(4*Xa*Xb*(1+a)*(1+b)); g1,g2=J1-j1,J2-j2
        return d-dh-(np.abs(g1)-g1)-(np.abs(g2)-g2),pi**2*(r*r+a*a)*(r*r+b*b)/(2*r*Xa*Xb)
    def best(p):
        ea=1/(1+np.exp(p[0])); eb=1/(1+np.exp(p[1])) if J2>0 else 1.
        r=np.geomspace(1e-3,50,600); s,S=slack(r,ea,eb); i=np.where(s>=0)[0]
        if not len(i): return 0.
        i=i[np.argmax(S[i])]
        if i==len(r)-1: return -S[i]
        lo,hi=r[i],r[i+1]
        for _ in range(50):
            m=(lo+hi)/2
            if slack(m,ea,eb)[0]>=0: lo=m
            else: hi=m
        return -slack(lo,ea,eb)[1]
    out=0
    for p0 in np.linspace(-1,7,n):
        for p1 in ((-1,0,1) if J2>0 else (0,)):
            o=minimize(best,[p0,p1],method='Nelder-Mead',options=dict(xatol=1e-9,fatol=1e-13,maxiter=2000)); out=max(out,-o.fun)
    return out
if __name__=='__main__':
    res={}
    for fam,T in (('ring',RING),('sat',SAT)):
        runs={}; 
        for t in T: runs[t]=dict(raw=load(t)); runs[t]['cut']=cut(runs[t]['raw'])
        res[fam]=runs
    print('rings runs',len(RING),'sat runs',len(SAT),'limit',len(LIM),'strut',len(STR))
    print('records rings',sum(len(v['raw']) for v in res['ring'].values()),'sat',sum(len(v['raw']) for v in res['sat'].values()))
