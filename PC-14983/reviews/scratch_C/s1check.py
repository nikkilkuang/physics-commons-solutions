# (S1) on an explicit field: which of the ten singular points lie inside gamma, gamma' ?
import os
os.environ['NUMBA_NUM_THREADS']='1'
import numpy as np
from skel import *; from solve import *
def arc(par,z,sgn,zend,tol=3e-4,maxit=20000):
    X=np.zeros(ORD);Y=np.zeros(ORD);x,y=z;P=[(x,y)];best=1e9
    for _ in range(maxit):
        tcoef(x,y,par,sgn,X,Y);h=stepsize(X,Y,1e-17);sp=np.hypot(X[1],Y[1]);h=min(h,0.004/sp)
        x,y=horner(X,h),horner(Y,h);P.append((x,y))
        d=np.hypot(x-zend[0],y-zend[1])
        if d<tol: break
    return np.array(P),d
def wind(poly,z):
    v=poly-np.array(z);a=np.arctan2(v[:,1],v[:,0]);d=np.diff(np.append(a,a[0]));d=(d+np.pi)%(2*np.pi)-np.pi
    return int(round(d.sum()/(2*np.pi)))
def antis(S,par):
    out=[]
    for x0 in np.linspace(-0.4,1.4,37):
        for y0 in np.linspace(-0.5,0.5,41):
            z=np.array([x0,y0])
            for _ in range(60):
                try: dz=np.linalg.solve(S.jac(z,par),np.array(field(z[0],z[1],par)))
                except Exception: break
                n=np.hypot(*dz)
                if n>0.2: dz*=0.2/n
                z=z-dz
                if n<1e-14: break
            if n<1e-12 and np.linalg.det(S.jac(z,par))>1e-10 and not any(np.hypot(*(z-q))<1e-7 for q in out) and abs(z[0]-.5)<1.2 and abs(z[1])<1: out.append(z)
    return out
for l,eta in [((2,1,2.2),12.),((3,1,4),17.),((1.5,1,1.7),12.)]:
    S=Skel([-1,0,1],list(l),0.15,0.15);sol=Solver(S);X=.05;kap=.5
    x1=X*np.exp(-eta/l[0]);x2=X*np.exp(-eta/l[1]);y1=X*np.exp(-kap*eta/l[1]);z1=X*np.exp(-kap*eta/l[0])
    al,par,V,D,r=solve(sol,x1,x2,y1,z1,verbose=False,itmax=30)
    pt=lambda a: np.array((S.secx[AI[a]],S.secy[AI[a]]))
    def half(u,a_first,w): 
        z,_=S.manifold(V[u],par,'u',pt(a_first)); P,d=arc(par,z,1.0,V[w],tol=2e-3); return np.vstack([[V[u]],P,[V[w]]]),d
    E,d0=half('S2',('S2',"I'"),'S1');E1,d1=half('S1',('S1','M'),'M');E2,d2=half('M',('M','I'),'S2');E3,d3=half('S1',('S1',"I'"),"M'");E4,d4=half("M'",("M'",'S2'),'S2')
    g=np.vstack([E,E1,E2]);gp=np.vstack([E,E3,E4])
    A=antis(S,par)
    print('l',l,'eta',eta,'end distances',[float('%.1e'%d) for d in (d0,d1,d2,d3,d4)])
    print('   winding numbers of gamma : saddles',{n:wind(g,V[n]) for n in ['I',"I'","M'"]},' antisaddles',[(tuple(a.round(3)),wind(g,a)) for a in A])
    print('   winding numbers of gamma\': saddles',{n:wind(gp,V[n]) for n in ['I',"I'","M"]},' antisaddles',[(tuple(a.round(3)),wind(gp,a)) for a in A])
