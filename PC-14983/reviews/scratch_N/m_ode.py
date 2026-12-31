# ODE level test (own integrator: DOP853 tableau in numba): nine gaps, their independence, hidden pair of Prop. 5, non integrable field.
import numpy as np, numba as nb, sys, time
from scipy.integrate._ivp import dop853_coefficients as dc
A=np.array(dc.A[:12,:12]); B=np.array(dc.B); E3=np.array(dc.E3); E5=np.array(dc.E5)
# monomials: P: x^a y^b list, Q: x^a y^b list up to a<=7,b<=3 stored in arrays
@nb.njit(cache=True)
def fld(cp,cq,x,y):
    p=0.0;q=0.0
    for b in range(3,-1,-1):
        sp=0.0;sq=0.0
        for a in range(7,-1,-1):
            sp=sp*x+cp[a,b]; sq=sq*x+cq[a,b]
        p=p*y+sp; q=q*y+sq
    return p,q
@nb.njit(cache=True)
def rk(cp,cq,A,B,E3,E5,x,y,h,sg):
    kx=np.zeros(13);ky=np.zeros(13)
    for s in range(12):
        dx=0.0;dy=0.0
        for j in range(s): dx+=A[s,j]*kx[j]; dy+=A[s,j]*ky[j]
        p,q=fld(cp,cq,x+h*dx,y+h*dy); kx[s]=sg*p; ky[s]=sg*q
    dx=0.0;dy=0.0
    for j in range(12): dx+=B[j]*kx[j]; dy+=B[j]*ky[j]
    xn=x+h*dx; yn=y+h*dy
    p,q=fld(cp,cq,xn,yn); kx[12]=sg*p;ky[12]=sg*q
    e5=0.0;e3=0.0;e5y=0.0;e3y=0.0
    for j in range(13): e5+=E5[j]*kx[j]; e3+=E3[j]*kx[j]; e5y+=E5[j]*ky[j]; e3y+=E3[j]*ky[j]
    n5=e5*e5+e5y*e5y; n3=e3*e3+e3y*e3y
    err=0.0
    if n5>0: err=abs(h)*n5/np.sqrt(n5+0.01*n3)
    return xn,yn,err
@nb.njit(cache=True)
def follow(cp,cq,A,B,E3,E5,x,y,sg,xs,ylo,yhi,tol,Rmax,nmax,skip):
    # follow the orbit until it crosses one of the sections x=xs[k], ylo[k]<y<yhi[k]; returns (k,y); skip: ignore crossings of section 'skip' at the very start
    h=1e-3; k=-1
    for it in range(nmax):
        xn,yn,err=rk(cp,cq,A,B,E3,E5,x,y,h,sg)
        if err>tol: h*=max(0.2,0.9*(tol/err)**(1/8)); continue
        for j in range(xs.shape[0]):
            if (x-xs[j])*(xn-xs[j])<0 and not (it==0 and j==skip):
                # Newton for the step
                hh=h*(xs[j]-x)/(xn-x)
                for _ in range(12):
                    xm,ym,e=rk(cp,cq,A,B,E3,E5,x,y,hh,sg); p,q=fld(cp,cq,xm,ym)
                    dh=(xs[j]-xm)/(sg*p); hh+=dh
                    if abs(dh)<1e-17: break
                if ylo[j]<ym<yhi[j]: return j,ym
        if x*x+y*y>Rmax*Rmax: return -1,0.0
        x=xn;y=yn
        h*=min(4.0,0.9*(tol/(err+1e-30))**(1/8))
    return -2,0.0
class Field:
    def __init__(s,c,roots12,roots23,l,rpert,seed=1):
        import numpy.polynomial.polynomial as Pn
        s.l=l; c1,c2,c3=c
        g2=np.array([0,0,c2]); 
        g1=Pn.polyadd(g2,(c1-c2)*np.array([roots12[0]*roots12[1],-(roots12[0]+roots12[1]),1]))
        g3=Pn.polyadd(g2,(c3-c2)*np.array([roots23[0]*roots23[1],-(roots23[0]+roots23[1]),1]))
        s.g=[g1,g2,g3]
        P=np.zeros((8,4));Q=np.zeros((8,4))
        for i in range(3):
            j,k=[m for m in range(3) if m!=i]
            gj,gk=s.g[j],s.g[k]
            pr={2:np.array([1.0]),1:-Pn.polyadd(gj,gk),0:Pn.polymul(gj,gk)}
            dg=Pn.polyder(s.g[i])
            for b,po in pr.items():
                P[:len(po),b]+=l[i]*po; q=Pn.polymul(po,dg); Q[:len(q),b]+=l[i]*q
        s.P0=P.copy(); s.Q0=Q.copy()
        # perturbation of degree 4 (weights 1,2): x-comp weight 5: x^5,x^3y,xy^2 ; y-comp weight 6: x^6,x^4y,x^2y^2,y^3
        rng=np.random.default_rng(seed); 
        R1=np.zeros((8,4));R2=np.zeros((8,4))
        for (a,b),v in zip([(5,0),(3,1),(1,2)],rng.uniform(-1,1,3)): R1[a,b]=v
        for (a,b),v in zip([(6,0),(4,1),(2,2),(0,3)],rng.uniform(-1,1,4)): R2[a,b]=v
        s.P0+=rpert*R1; s.Q0+=rpert*R2
        r13=np.sort(Pn.polyroots(Pn.polysub(g1,g3)).real)
        ev=lambda g,x:Pn.polyval(x,g)
        s.guess={'M':(roots12[0],ev(g1,roots12[0])),'S1':(r13[0],ev(g1,r13[0])),'I':(roots23[0],ev(g2,roots23[0])),'Ip':(roots12[1],ev(g1,roots12[1])),'S2':(r13[1],ev(g1,r13[1])),'Mp':(roots23[1],ev(g2,roots23[1]))}
        # sections: arrow -> (x mid, parabola)
        X={k:v[0] for k,v in s.guess.items()}
        s.arr={'S1M':('S1','M',0),'MI':('M','I',1),'IS1':('I','S1',2),'IpI':('Ip','I',1),'S1Ip':('S1','Ip',0),'IS2':('I','S2',2),'S2Ip':('S2','Ip',0),'IpMp':('Ip','Mp',1),'MpS2':('Mp','S2',2)}
        s.names=list(s.arr); xs=[];lo=[];hi=[]
        for n in s.names:
            a,b,p=s.arr[n]; xm=0.5*(X[a]+X[b]); ys=ev(s.g[p],xm)
            oth=[ev(s.g[q],xm) for q in range(3) if q!=p]
            up=[o for o in oth if o>ys]; dn=[o for o in oth if o<ys]
            hi.append(0.5*(ys+min(up)) if up else ys+0.3); lo.append(0.5*(ys+max(dn)) if dn else ys-0.3); xs.append(xm)
        s.xs,s.lo,s.hi=map(np.array,(xs,lo,hi)); s.X=X
        s.mon=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
        s.set(np.zeros(9))
    def set(s,a):
        s.P=s.P0; Q=s.Q0.copy()
        for v,(i,j) in zip(a,s.mon): Q[i,j]+=v
        s.Q=Q; s.sad={}
        for n,(x,y) in s.guess.items():
            z=np.array([x,y])
            for _ in range(30):
                f=np.array(fld(s.P,s.Q,z[0],z[1])); J=s.jac(z); dz=np.linalg.solve(J,f); z=z-dz
                if np.abs(dz).max()<1e-16: break
            w,U=np.linalg.eig(s.jac(z)); s.sad[n]=(z,w.real,U.real)
    def jac(s,z):
        x,y=z; J=np.zeros((2,2))
        for r,C in enumerate((s.P,s.Q)):
            for a in range(8):
                for b in range(4):
                    if C[a,b]!=0:
                        if a: J[r,0]+=C[a,b]*a*x**(a-1)*y**b
                        if b: J[r,1]+=C[a,b]*b*x**a*y**(b-1)
        return J
    def lam(s,n):
        w=s.sad[n][1]; return -w.min()/w.max()
    def sep(s,n,out,to_x,delta=1e-6):
        z,w,U=s.sad[n]; k=np.argmax(w) if out else np.argmin(w); e=U[:,k]/np.linalg.norm(U[:,k])
        if (e[0]>0)!=(to_x>z[0]): e=-e
        return s.go(z[0]+delta*e[0],z[1]+delta*e[1],1.0 if out else -1.0)
    def go(s,x,y,sg,skip=-1,tol=1e-15):
        k,yy=follow(s.P,s.Q,A,B,E3,E5,x,y,sg,s.xs,s.lo,s.hi,tol,60.0,20000,skip)
        return (s.names[k] if k>=0 else k),yy
    def nxt(s,sec,y,sg=1.0):
        k=s.names.index(sec); return s.go(s.xs[k],y,sg,skip=k)
    def raw(s):
        # separatrix positions for each arrow: (u of start, s of end)
        o={}
        for n,(a,b,p) in s.arr.items():
            xm=s.xs[s.names.index(n)]
            r1=s.sep(a,True,xm); r2=s.sep(b,False,xm); assert r1[0]==n and r2[0]==n,(n,r1,r2)
            o[n]=(r1[1],r2[1])
        return o
