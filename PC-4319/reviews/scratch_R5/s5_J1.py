"""R5 script 5: J_1 = int <E, eta_a T_a> dv for the glued metric (C^infty cut-off), compared with -16 pi B M_* gamma/A."""
import numpy as np, sys
from glue import *
def quad_sphere(nt,npf):
    x,w=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*np.arange(npf)/npf
    ct=np.repeat(x,npf); st=np.sqrt(1-ct**2); p=np.tile(ph,nt)
    return np.stack([st*np.cos(p),st*np.sin(p),ct],1).astype(LD), (np.repeat(w,npf)*2*np.pi/npf).astype(LD)
def frame(p):
    p=np.array(p,float); a=np.array([1,0,0.]) if abs(p[0])<0.9 else np.array([0,1.,0]); e1=np.cross(p,a); e1/=np.linalg.norm(e1); e2=np.cross(p,e1)
    return np.stack([e1,e2,p])
def J1(P,m,s,a=0,nt=14,npf=28,nrA=120,nrB=200):
    S=Glue(P,m,s)
    om,wo=quad_sphere(nt,npf); om=(om@frame(S.P[a]).astype(LD))
    gx,gw=np.polynomial.legendre.leggauss(nrA)
    parts=[]
    def integ(r,wr):
        tot=LD(0); totE=LD(0)
        for ri,wi in zip(r,wr):
            x=S.q[a]+ri*om; X=coord(x)
            N2,U=S.metric(X); Et,E=ein3(N2,U); Tt,T=Ta(S,X,a)
            eta,_,_=chi_fun(np.array([2*ri/(S.beta*S.D)],dtype=LD))
            ip=Et*Tt/N2.v**2+(E*T).sum((1,2))/U.v**2
            dv=np.sqrt(N2.v)*U.v**LD(1.5)*ri**2
            tot+=wi*(ip*dv*wo).sum()*eta[0]
        return tot
    r=S.r1*(1+(gx+1)/2); jA=integ(r.astype(LD),(gw*S.r1/2).astype(LD))
    # rest: log variable, split
    gx2,gw2=np.polynomial.legendre.leggauss(nrB)
    l0,l1=np.log(2*S.r1),np.log(S.beta*S.D)
    t=l0+(gx2+1)/2*(l1-l0); r=np.exp(t); jB=integ(r.astype(LD),(gw2*(l1-l0)/2*r).astype(LD))
    pred=-16*np.pi*S.B*S.Ms*S.gamma/S.A
    return S,jA,jB,pred
if __name__=='__main__':
    C=configs()
    for name in ['3-gon','4-gon','tetra','octa','icosa']:
        for s in (0.5,0.8,1.0,2.0):
            row=[]
            for m in (1e-9,1e-11,1e-13):
                S,jA,jB,pred=J1(C[name],m,s)
                row.append('%.0e: J1/pred=%.6f |J1-pred|/m^1.5=%.3f (annulus part %.3f, outer part %.3f)'%(m,float((jA+jB)/pred),float(abs(jA+jB-pred)/S.m**1.5),float((jA-pred)/S.m**1.5),float(jB/S.m**1.5)))
            print(name,'s=%.1f'%s,'a=0', ' | '.join(row),flush=True)
        # second hole, to test a-independence
        S,jA,jB,pred=J1(C[name],1e-10,0.7,a=1); S0,jA0,jB0,pred0=J1(C[name],1e-10,0.7,a=0)
        print(name,'hole1/hole0 J1 ratio',float((jA+jB)/(jA0+jB0)))
