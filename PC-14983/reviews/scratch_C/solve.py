import numpy as np, sys
from skel import *
out=np.zeros((400,4));fin=np.zeros(4)
AI={a:k for k,a in enumerate(ARROWS)}
class Solver:
    def __init__(s,S): s.S=S
    def sepr(s,par,V,name,kind,arrow):
        """ordinate on the section of 'arrow' of the first hit of the separatrix"""
        S=s.S;k=AI[arrow]
        pt=np.array([S.secx[k],S.secy[k]])
        z,mu=S.manifold(V[name],par,kind,pt)
        n=flow_events(z[0],z[1],par,1.0 if kind=='u' else -1.0,S.secx[k:k+1],S.secy[k:k+1]-S.win[k],S.secy[k:k+1]+S.win[k],1,6000,5.0,out,fin)
        return out[0,1] if n else np.nan
    def raw(s,al):
        S=s.S;par=S.full(al);V=S.vertices(par)
        yu={};ys={}
        for (u,w) in ARROWS:
            yu[(u,w)]=s.sepr(par,V,u,'u',(u,w)); ys[(u,w)]=s.sepr(par,V,w,'s',(u,w))
        return par,V,yu,ys
    def image(s,par,a,y,b,sgn=1.0):
        """first hit on section b of the orbit starting on section a at ordinate y"""
        S=s.S;ka=AI[a];k=AI[b]
        n=flow_events(S.secx[ka],y,par,sgn,S.secx[k:k+1],S.secy[k:k+1]-S.win[k],S.secy[k:k+1]+S.win[k],1,6000,5.0,out,fin)
        return out[0,1] if n else np.nan
    def gaps(s,al):
        par,V,yu,ys=s.raw(al); return np.array([yu[a]-ys[a] for a in ARROWS])
    def jac(s,al,h=1e-5):
        J=np.zeros((9,15))
        for j in range(15):
            e=np.zeros(15);e[j]=h
            J[:,j]=(s.gaps(al+e)-s.gaps(al-e))/(2*h)
        return J
def targets(sol,al,x1,x2,y1,z1):
    par,V,yu,ys=sol.raw(al)
    T={}
    a=('S2',"I'"); T[a]=-x1
    b=("I'",'I'); yE=sol.image(par,a,ys[a]-x1,b); DI1=yu[b]-yE   # >0 : distance to W^u(I') on the f23 side (below)
    T[b]=x2+DI1            # yu - ys = (yE+DI1)-(yE-x2)
    c=('I','S1'); yE2=sol.image(par,b,ys[b]+x2,c); DI2=yE2-yu[c]; T[c]=-DI2  # yu-ys=-D_I(x2)
    T[('S1','M')]=0.0
    d=('M','I'); T[d]=-y1
    e=('I','S2'); yE3=sol.image(par,d,ys[d]-y1,e); DI3=yu[e]-yE3; T[e]=DI3      # ys = yu - D_I(y1)
    f=('S1',"I'"); T[f]=z1
    g=("I'","M'"); yE4=sol.image(par,f,ys[f]+z1,g); DI4=yE4-yu[g]; T[g]=-DI4     # ys=yu+D_I'(z1)
    T[("M'",'S2')]=0.0
    gp=np.array([yu[a]-ys[a] for a in ARROWS]); tg=np.array([T[a] for a in ARROWS])
    return gp,tg,par,V,(DI1,DI2,DI3,DI4)
def solve(sol,x1,x2,y1,z1,al=None,verbose=True,itmax=60,J=None):
    if al is None: al=np.zeros(15)
    if J is None: J=sol.jac(al)
    for it in range(itmax):
        gp,tg,par,V,D=targets(sol,al,x1,x2,y1,z1)
        r=gp-tg
        if verbose and it%5==0: print(it,'max residual',np.abs(r).max(),'D',D)
        if not np.all(np.isfinite(r)): print('nan',gp,tg); return None
        if np.abs(r).max()<3e-16: break
        al=al-np.linalg.pinv(J)@r
        if it%6==5: J=sol.jac(al)
    return al,par,V,D,np.abs(r).max()
if __name__=='__main__':
    S=Skel([-1,0,1],[2,1,2.2],0.15,0.15); sol=Solver(S)
    J=sol.jac(np.zeros(15)); print('singular values of d(9 gaps)/d(15 coefficients):',np.linalg.svd(J)[1])
