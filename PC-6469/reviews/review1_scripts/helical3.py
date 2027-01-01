# Helical strings phi_i=n_i sigma at fixed (R1,R2) in AdS5.  F=sqrt(-det h)|K|/(8T), K=d_t+O1 d_1+O2 d_2, zeta=n1 d_1+n2 d_2.
import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import sympy as sp, numpy as np, warnings; warnings.filterwarnings('ignore')
from math import gcd
from gg_entropy import sstar_d
x1,x2,O1,O2,W=sp.symbols('x1 x2 O1 O2 W',positive=True); n1,n2=sp.symbols('n1 n2',positive=True)
N=1+x1*(1-O1**2)+x2*(1-O2**2); Q=n1**2*x1+n2**2*x2; KZ=n1*O1*x1+n2*O2*x2; D2=N*Q+KZ**2
al={O1:n1*W,O2:n2*W}
e1,e2=[sp.simplify((sp.diff(sp.log(D2*N),v)).subs(al)) for v in (x1,x2)]
print('aligned K=d_t+W zeta: eq1-eq2 =',sp.factor(sp.together(e1-e2)))
Nn=1+x1+x2-W**2*Q; print('check eq_i = 1/(1+B)+n_i^2/Q+(1-W^2 n_i^2)/N:',sp.simplify(e1-(1/(1+x1+x2)+n1**2/Q+(1-W**2*n1**2)/Nn)),'-> eq1=eq2=0 needs N=W^2 Q, then eq_i = 1/(1+B)+1/N > 0: no solution for n1!=n2')
# general K: Newton for (O1,O2) from the aligned guess, continuing in the size of the ring
L=sp.log(D2*N)/2; E=[sp.diff(L,x1),sp.diff(L,x2)]; a=(x1,x2,O1,O2,n1,n2)
f=sp.lambdify(a,E+[sp.diff(e,v) for e in E for v in (O1,O2)]+[D2,N,sp.diff(L,O1),sp.diff(L,O2)],'numpy')
rng=np.random.default_rng(5); n=60000; a1=rng.integers(1,6,n); a2=rng.integers(1,6,n); k=np.array([gcd(int(p),int(q))==1 for p,q in zip(a1,a2)]); a1,a2=a1[k].astype(float),a2[k].astype(float); n=len(a1)
lx=rng.uniform(-2,2,(2,n))*np.log(10)*2; steps=60; lam0=-14.
o=None
for s in np.linspace(0,1,steps):
    sh=(1-s)*np.minimum(lam0-np.maximum(lx[0],lx[1]),0); X1,X2=np.exp(lx[0]+sh),np.exp(lx[1]+sh); B=X1+X2; q=a1**2*X1+a2**2*X2
    if o is None: w=np.sqrt((1+B)*(1+3*B)/(q*(2+3*B))); o=np.array([a1*w,a2*w])
    else: o=o*np.sqrt((1+B)*(1+3*B)/(q*(2+3*B)))/wold
    wold=np.sqrt((1+B)*(1+3*B)/(q*(2+3*B)))
    for _ in range(8):
        r=f(X1,X2,o[0],o[1],a1,a2); g1,g2,j11,j12,j21,j22=r[:6]; dt=j11*j22-j12*j21; st=np.array([(g1*j22-g2*j12)/dt,(g2*j11-g1*j21)/dt]); st=np.clip(st,-.3*np.abs(o),.3*np.abs(o)); o=o-st
r=f(X1,X2,o[0],o[1],a1,a2); D2_,N_,l1,l2=r[6:]; res=np.maximum(np.abs(r[0]*X1),np.abs(r[1]*X2)); ok=(res<1e-9)&(D2_>0)&(N_>0)&np.isfinite(o).all(0)
print('samples %d, converged equilibria %d; min of max|Omega_i|-1 = %.3e; misalignment |O1/n1-O2/n2|/(O1/n1): median %.2e max %.2e (n1=n2: %.1e)'%(n,ok.sum(),(np.abs(o).max(0)-1)[ok].min(),np.median(np.abs(o[0]/a1-o[1]/a2)[ok]/(o[0]/a1)[ok]),(np.abs(o[0]/a1-o[1]/a2)/(np.abs(o[0])/a1))[ok].max(),(np.abs(o[0]-o[1])/o[0])[ok&(a1==a2)].max()))
R1,R2=np.sqrt(X1),np.sqrt(X2); q=a1**2*X1+a2**2*X2; rc=q/np.sqrt(a1**4*X1+a2**4*X2); s1=np.where(a1>1,2*R2*np.sin(np.pi/np.maximum(a1,2)),np.inf); s2=np.where(a2>1,2*R1*np.sin(np.pi/np.maximum(a2,2)),np.inf); LL=np.minimum(np.minimum(rc/np.sqrt(1+rc**2),1),np.minimum(s1,s2))
for eps in (.03,.1,.2,.3):
    r0=eps*LL; T=np.sqrt(N_)/(4*np.pi*r0); F=np.sqrt(D2_*N_)/(8*T); S=F/T; J1,J2=-F*l1,-F*l2; M=2*F+o[0]*J1+o[1]*J2; d=M-np.abs(J1)-np.abs(J2); k=ok&(d>1e-9*M); g=np.full(n,np.nan); g[k]=S[k]/sstar_d(d[k],J1[k],J2[k]); j=np.nanargmax(g)
    print('eps=%.2f: max S/S* = %.4f at n=(%d,%d) R=(%.3g,%.3g) O=(%.4f,%.4f); d<=0: %d; nan %d'%(eps,g[j],a1[j],a2[j],R1[j],R2[j],o[0][j],o[1][j],(ok&~(d>0)).sum(),np.isnan(g[k]).sum()))
