"""Symbolic PROOF of the conformal-gauge reduction (Proposition 2.1): the 2-jets of (rho,X,A,E=e^kappa) at a point are independent symbols
(A=0 at the point, which is no loss: shift phi by a multiple of t).  Works in the rational function field over Q in these 23 symbols.
 trace_K Ric, R_phiphi, R_tphi, R_ss+R_uu, R_ss-R_uu, R_su are compared with the stated combinations; the last block proves dbar C=0 mod (S1)-(S4)."""
import time
from sympy.polys.fields import field
from sympy import QQ
names=[f+k for f in ('r','X','A','E') for k in ('','_s','_u','_ss','_su','_uu')]; names.remove('A')
K,*g_=field(','.join(names),QQ); S=dict(zip(names,g_)); S['A']=K(0); q=lambda a,b=1:K(QQ(a,b)); R=range(4)
class T:                                                  # 2-jet in (s,u): v,s,u,ss,su,uu
    def __init__(o,c): o.c=c
    def __add__(o,p): return T([a+b for a,b in zip(o.c,p.c)])
    def __neg__(o): return T([-a for a in o.c])
    def __mul__(o,p):
        a,b=o.c,p.c; return T([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]])
    def inv(o): i=1/o.c[0]; a=o.c; f1=-i*i; f2=2*i**3; return T([i,f1*a[1],f1*a[2],f2*a[1]**2+f1*a[3],f2*a[1]*a[2]+f1*a[4],f2*a[2]**2+f1*a[5]])
    def log(o): i=1/o.c[0]; a=o.c; f2=-i*i; return T([K(0),i*a[1],i*a[2],f2*a[1]**2+i*a[3],f2*a[1]*a[2]+i*a[4],f2*a[2]**2+i*a[5]])   # value not needed
J=lambda f: T([S[f+k] for k in ('','_s','_u','_ss','_su','_uu')]); Z0=T([K(0)]*6)
def main():
    t=time.time(); rho,X,A,E=map(J,('r','X','A','E')); g=[[Z0]*4 for _ in R]; g[0][0]=-(rho*rho*X.inv())+X*A*A; g[0][1]=g[1][0]=-(X*A); g[1][1]=X; g[2][2]=g[3][3]=E
    G=[[g[a][b].c[0] for b in R] for a in R]; dg=[[[K(0),K(0),g[a][b].c[1],g[a][b].c[2]] for b in R] for a in R]
    dd=[[[[K(0)]*4,[K(0)]*4,[K(0),K(0),g[a][b].c[3],g[a][b].c[4]],[K(0),K(0),g[a][b].c[4],g[a][b].c[5]]] for b in R] for a in R]
    i=[1/G[a][a] for a in R]                               # metric diagonal at the point (A=0)
    lo=[[[(dg[e][b][c]+dg[e][c][b]-dg[b][c][e])/2 for c in R] for b in R] for e in R]; Gm=[[[i[a]*lo[a][b][c] for c in R] for b in R] for a in R]
    dgi=lambda a,e,c: -i[a]*dg[a][e][c]*i[e]; dG=lambda a,b,c,d: sum((dgi(a,e,d)*lo[e][b][c] for e in R),K(0))+i[a]*(dd[a][b][c][d]+dd[a][c][b][d]-dd[b][c][a][d])/2
    Ric=lambda b,c: sum((dG(a,b,c,a)-dG(a,b,a,c) for a in R),K(0))+sum((Gm[a][a][e]*Gm[e][b][c]-Gm[a][c][e]*Gm[e][b][a] for a in R for e in R),K(0))
    om,psi,kap=rho.log(),X.log(),E.log(); gr=lambda f,h: f.c[1]*h.c[1]+f.c[2]*h.c[2]; lap=lambda f: f.c[3]+f.c[5]; e0,X0,r0=E.c[0],X.c[0],rho.c[0]; YY=X0**2*gr(A,A)/r0**2
    ok=[-(lap(om)+gr(om,om))==e0*(i[0]*Ric(0,0)+i[1]*Ric(1,1)), -(lap(psi)+gr(om,psi)+YY)/2==e0*Ric(1,1)/X0]
    m=X*X*rho.inv(); tw=m.c[0]*lap(A)+gr(m,A); ok.append(tw*r0/(2*X0*e0)==Ric(0,1))
    ok.append(-(lap(kap)+lap(om)+gr(om,om)-gr(om,psi)+gr(psi,psi)/2-YY/2)==Ric(2,2)+Ric(3,3))
    re=lambda f,h:(f.c[1]*h.c[1]-f.c[2]*h.c[2])/4; im=lambda f,h:-(f.c[1]*h.c[2]+f.c[2]*h.c[1])/4; k2=psi+kap; w2=X0**2/r0**2
    ok.append(-2*((rho.c[3]-rho.c[5])/4-re(k2,rho)+r0/2*(re(psi,psi)-w2*re(A,A)))/r0==(Ric(2,2)-Ric(3,3))/2)
    ok.append(2*(-rho.c[4]/2-im(k2,rho)+r0/2*(im(psi,psi)-w2*im(A,A)))/r0==Ric(2,3))
    print('reduction (tr_K, phiphi, tphi, ss+uu, Re C, Im C) proved symbolically:',ok,'%.0fs'%(time.time()-t))
if __name__=='__main__':
    main(); from check_conformal_system import dbarC; print('dbar C modulo (S1)-(S4) =',dbarC())
