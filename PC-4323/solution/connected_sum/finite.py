"""Rigorous part of the finite-dimensional estimate at a=a0 (Section 11.7): bounds of tau_1=|(L R_N-1)Pi|, |R_N|_X, |r_h|_Y, |h_r|_X.
Matrix products in double precision with a-priori rounding error bounds; quadrature errors from bounds on Bernstein ellipses.   usage: finite.py n1 n2 procs"""
import sys,time,json,io,numpy as np
from trial import *
U=2.**-53
def gam(n): return n*U/(1-n*U)
def norm2_sym(S,errS):      # rigorous upper bound of the 2-norm of the symmetric matrix S (error of the entries: Frobenius norm <= errS)
    S=(S+S.T)/2; lam,Q=np.linalg.eigh(S); n=len(lam); m=abs(lam).max(); QL=Q*lam; r=np.linalg.norm(S-QL@Q.T)*1.01+gam(n+4)*n*m*1.1; q=np.linalg.norm(Q.T@Q-np.eye(n))*1.01+gam(n+4)*n*1.1; return m*(1+q)+r+errS+1e-15*m
def col(M,Mb,V,extra=None):   # M V (- extra) with a bound for the Frobenius norm of the error
    P=M@V; k=M.shape[1]; e=(40*U+gam(k+2)*1.01)*np.linalg.norm(Mb@abs(V))*1.01
    if extra is not None: P=P-extra; e+=12*U*np.linalg.norm(extra)*1.01
    return P,e+2*U*np.linalg.norm(P)*1.01
def majorants(sp,cv,a):
    """D[j]: bound of (sum_i |w_i (L t_j)_i|^2)^(1/2) and of the components of the X-norm density on the complexified domain; g[k]: the same for the test functions"""
    ctx.prec=256; rho=arb(cv['rho']); L=(rho+1/rho)/2; Z=(L+1)/2; m=max(sp.deg(),2*max(sp.ni,sp.nj)+4); T=FF.Leg(m).at(Z,3); b={k:arb(max(d[k] for d in cv['data'])) for k in ('B','c','er','z')}; b['c']=arb(max(1,float(b['c'].upper()))); c1=fmpq(103,100)*Z; e0=abs(FF.sol(FF.load('ubar.json')).e0); Cb=Z*(3+Z*Z)/2
    def f(kind,j,d):
        s=arb(scale(j))
        if kind=='N': return s*(T[d][2*j+2]+T[d][2*j]*fmpq((2*j+2)*(2*j+3),(2*j)*(2*j+1))) if j else s*(1 if d==0 else 0)
        if kind=='T': return s*(T[d][2*j+3]+T[d][2*j+1]*fmpq((2*j+3)*(2*j+4),(2*j+1)*(2*j+2)))
        return s*(T[d][2*j+2]+T[d][2*j])
    def oy(kind,j):      # |f'/(1-Y^2)|
        s=arb(scale(j)); return (s*T[2][2*j+1]*fmpq(4*j+3,2*j*(2*j+1)) if j else arb(0)) if kind=='N' else s*T[2][2*j+2]*fmpq(4*j+5,(2*j+1)*(2*j+2))
    ec=b['er']*(1+Cb); sq=arb(3).sqrt(); D=[]
    for nm in sp.names:
        for i,j in sp.I[nm]:
            if nm in 'TPD':
                X0,X1,X2=[f('N',i,d) for d in (0,1,2)]
                if nm=='T': Y0,Y1=f('T',j,0),f('T',j,1); Y2=f('T',j,2)+2*(1+Z)*oy('T',j); t=T_1=f('T',j,0); dl=2*c1*X1*t; dO_=2*X0*t; ext=2*X2*t/a**2; g=b['B']*(X1*Y0/a+X0*Y1)+b['c']*X0*Y0
                elif nm=='P': Y0,Y1=f('N',j,0),f('N',j,1); Y2=f('N',j,2)+2*Z*oy('N',j); dl=3*c1*(X1*Y0+X0*Y1); dO_=3*X0*Y0; ext=arb(0); g=b['B']*(X1*Y0/a+X0*Y1)+b['c']*X0*Y0
                else: Y0,Y1,Y2=[f('D',j,d) for d in (0,1,2)]; dl=c1*(X1*Y0+X0*Y1); dO_=X0*Y0; ext=arb(0); g=arb(0)
                v=X2*Y0/a**2+X0*Y2+ext+g+ec*dl+e0*b['z']*dO_
            else:        # rho eta q
                o=1+Z*Z; r=Z*(1+a*a).sqrt()*max(1,1); w0=r*o**4; ex=4*Z/a*o**3; eY=4*Z*o**3; Le=(4*o+8*Z*Z)*(1+1/a**2)*o**2; cr=c1*(a if a.lower()>1 else arb(1)); wx=cr*o**4+r*ex; wY=cr*o**4+r*eY; l=2*(cr*ex+cr*eY)+r*Le; wYy=(1+Z)*o**2*(cr*o+4*Z*r); woy=r*o**3*(1+Z)
                x0,x1,x2=[T[d][2*i] for d in (0,1,2)]; y0,y1,y2=[T[d][2*j] for d in (0,1,2)]
                if nm=='QT': y0,y1,y2=Z*y0,y0+Z*y1,2*y1+Z*y2; qr=c1*(x1*y0+x0*y1); q0=x0*y0
                else: qr=c1*(x1*y0+x0*y1); q0=2*x0*y0
                # |eta q/rho|<=o^4 qr ; principal parts P1, P2 and Laplacian together ; gradient ; ee*v*q
                v=o**4*qr+l*q0+2*(1+Z)*wYy*q0+2*wx*x1*y0/a+(2*wY+2*(1+Z)*woy)*x0*y1+w0*(x2*y0/a**2+x0*y2)+b['B']*((wx+wY)*q0+w0*(x1*y0/a+x0*y1))+b['c']*w0*q0+3*ec*o**4*q0
            D.append(float((sq*v).upper()))
    g=[float(((arb(fmpq((2*i+1)*(2*j+3)*(j+2),4*(j+1)))/a).sqrt()*T[0][i]*fmpq(2,j+2)*T[1][j+1]).upper()) for c,i,j in sp.test]; r2=Z*Z*(1+a*a); h=float((sq*(e0*b['z']+ec*8*r2.sqrt()*(8*r2).exp())).upper()); wt=float(((1+Z*Z)*a*Z).upper()); ctx.prec=128; return np.array(D),np.array(g),h,wt,float(rho.upper())
def main(n1,n2,procs):
    t0=time.time(); z=np.load(io.BytesIO(raw('finite.npz'))); RN,ch=z['RN'],z['ch']; af=fmpq(*FF.load('ubar.json')['a0_frac']); a=arb(af); sp=Spec(float(a.mid()),[float(v) for v in z['Rt']],int(z['mq']),[float(v) for v in z['R']]); assert RN.shape==(sp.dim,sp.nt) and np.isfinite(RN).all() and np.isfinite(ch).all()
    cv=fetch('cover_fields.json'); D,g,h,wt,rho=majorants(sp,cv,a); mE=(D@abs(RN)+g)*1.01; mh=(D@abs(ch)+h)*1.01; q=[4*rho**(-2*n)/(1-1/rho)*1.01 for n in (n1,n2)]; fac=2*(q[0]+q[1])*wt*1.01; QE=fac*(mE**2).sum()*1.01; Qh=fac*mh**2; dm=fac*np.sqrt((mE**2).sum())*1.21*1.01; dh=fac*mh*1.21*1.01; print('quadrature error bounds: matrices %.2e  h_r %.2e  mean values %.2e %.2e'%(QE,Qh,dm,dh)); sys.stdout.flush()
    b=build(sp,n1,n2,BET_,procs=procs,w=WEIGHTS); A,Ab,X,Xb,G,hh=[b[k] for k in ('A','Ab','X','Xb','G','h')]; print('matrices built',A.shape,'[%.0fs]'%(time.time()-t0)); sys.stdout.flush(); nr=A.shape[0]+1; last=lambda V:gam(nr+64)*np.linalg.norm(Xb[-1]@abs(V))*1.01       # rounding error of the sums over the nodes in the last row of X
    E,eE=col(A,Ab,RN,G); S=E.T@E; fE=np.linalg.norm(E)*1.01; t1=np.sqrt(norm2_sym(S,gam(nr)*fE**2*1.01))+eE; tau1=np.sqrt(t1**2+QE)*(1+1e-10)
    V,eV=col(X,Xb,RN); eV+=last(RN); fV=np.linalg.norm(V)*1.01; x1=np.sqrt(norm2_sym(V.T@V,gam(nr)*fV**2*1.01))+eV; RX=(np.sqrt(x1**2+QE)+dm)*(1+1e-10)       # dm, dh: quadrature errors of the last row (mean value of phi; |phi_j|<=D_j, mu^(-1/2)<=1.21)
    r,er=col(A,Ab,ch[:,None],hh[:,None]); rh=np.sqrt((np.linalg.norm(r)*(1+1e-10)+er)**2+Qh)*(1+1e-10); y,ey=col(X,Xb,ch[:,None]); ey+=last(ch[:,None]); hX=(np.sqrt((np.linalg.norm(y)*(1+1e-10)+ey)**2+Qh)+dh)*(1+1e-10)
    print('rounding error bounds: E %.2e  X %.2e'%(eE,eV)); out=dict(beta=BET_,w=WEIGHTS,tau1=float(tau1),RN_X=float(RX),rh=float(rh),hX=float(hX),n1=n1,n2=n2,tail=[[int(t.p),int(t.q)] for t in sp.tail]); store('finite.json','finite.py',**out); print('tau_1 <= %.6f   |R_N|_X <= %.6f   |r_h| <= %.3e   |h_r|_X <= %.6f'%(tau1,RX,rh,hX),'[%.0fs]'%(time.time()-t0))
if __name__=='__main__': main(*[int(v) for v in sys.argv[1:4]])
