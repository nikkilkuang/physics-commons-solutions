"""R3b: all rotationally symmetric (LCF) solutions of (4.1) on S^3 with two tips of possibly different depth, at given coupling M.
g = dt^2+a^2 gamma, L = log u (lambda = mu = 2 for M = 4).  From a pole with L(0) = phi the solution is integrated to the first maximum of a; Q(phi) = (L, L') there.
A solution on S^3 with poles phi1, phi2 is a pair with Q(phi1) = (L,p), Q(phi2) = (L,-p) (a has one maximum); phi1 = phi2 iff p = 0.  All intersections of the curve Q with its mirror image are located on a fine grid and refined.
usage: lcf_unequal.py M1 M2 ...      phi from -9 to 0.6"""
import sys, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
def Q(phi,M):
    cM=24/M-4; e0=np.exp(-2*phi)
    def rhs(s,y): a,ap,L,Lp=y; q=np.exp(-2*L); Lpp=M/2*(q-1)-2*Lp**2-2*ap/a*Lp; return [ap,-a/2*(2*Lpp+cM*Lp**2+(M-4)*q+6-M),Lp,Lpp]
    L2=M/6*(e0-1); a3=-(2*L2+(M-4)*e0+6-M)/12; h=1e-3*np.exp(min(phi,0.)); ev=lambda t,y:y[1]; ev.terminal=True; ev.direction=-1
    sol=solve_ivp(rhs,(h,50.),[h+a3*h**3,1+3*a3*h*h,phi+L2*h*h/2,L2*h],rtol=1e-11,atol=1e-13,method='DOP853',events=ev); y=sol.y_events[0][0]; return np.array([y[2],y[3]*y[0]])          # (L, a L') is scale-free
def scan(M,lo=-9.,hi=0.6,n=1600):
    ph=np.linspace(lo,hi,n); X=np.array([Q(p,M) for p in ph]); Y=X*np.array([1,-1]); out=[]
    for i in range(n-1):                              # segment i of the curve against all segments j >= i of the mirror curve
        a,b=X[i],X[i+1]; c,d=Y[i:-1],Y[i+1:]; r=b-a; s=d-c; den=r[0]*s[:,1]-r[1]*s[:,0]; w=c-a
        with np.errstate(all='ignore'): t=(w[:,0]*s[:,1]-w[:,1]*s[:,0])/den; u=(w[:,0]*r[1]-w[:,1]*r[0])/den
        for k in np.where((t>=0)&(t<1)&(u>=0)&(u<1))[0]: out.append((ph[i]+t[k]*(ph[1]-ph[0]),ph[i+k]+u[k]*(ph[1]-ph[0])))
    res=[]
    for p1,p2 in out:
        if abs(p1-p2)<2*(ph[1]-ph[0]):
            try: f=fsolve(lambda v:[Q(v[0],M)[1]],[p1],xtol=1e-11)[0]; z=(f,f)
            except Exception: continue
        else:
            f=fsolve(lambda v:Q(v[0],M)-Q(v[1],M)*np.array([1,-1]),[p1,p2],xtol=1e-11); z=tuple(sorted(f))
        e=np.abs(Q(z[0],M)-Q(z[1],M)*np.array([1,-1])).max()
        if e<1e-8 and all(max(abs(z[0]-q[0]),abs(z[1]-q[1]))>1e-5 for q in res): res.append(z)
    return sorted(res)
if __name__=='__main__':
    for a in sys.argv[1:]:
        M=float(a); r=scan(M); print('M %.4f: '%M+'  '.join('(%.5f, %.5f)%s'%(p,q,'' if abs(p-q)<1e-6 else ' UNEQUAL') for p,q in r if not (abs(p)<1e-4 and abs(q)<1e-4)),flush=True)
