"""R5 script 10b: Lemma 8.1 by quadrature with exact jets, all 28 affine static k, two cut-offs, random unit p, random B, two Psi."""
import numpy as np
from glue import Jet, coord, chi_fun, LD
rng=np.random.default_rng(7)
B=1.37; gi=np.array([1/B**2,1,1,1]); g=np.array([B**2,1,1,1])
p=rng.normal(size=3); p/=np.linalg.norm(p)
def quad(nr=60,nt=24,npf=48):
    x,w=np.polynomial.legendre.leggauss(nr); r=1+(x+1)/2; wr=w/2
    c,wc=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*np.arange(npf)/npf
    R,C,F=np.meshgrid(r,c,ph,indexing='ij'); W=wr[:,None,None]*wc[None,:,None]*(2*np.pi/npf)*R**2
    S=np.sqrt(1-C**2); return np.stack([R*S*np.cos(F),R*S*np.sin(F),R*C],-1).reshape(-1,3), W.ravel()
Y,W=quad(); X=coord(Y); n=len(Y); zero=Jet.const(0,n)
R2=X[0]*X[0]+X[1]*X[1]+X[2]*X[2]; Rj=R2.pow(LD(.5)); Ri=R2.pow(LD(-.5))
eta=Rj.fn(*chi_fun(Rj.v))
def DEin(k):   # k: dict of jets (i,j), returns array [4,4,n]
    K=np.zeros((4,4,n)); H=np.zeros((4,4,4,4,n))   # H[a,b,c,d]=d_a d_b k_cd
    for (i,j),J in k.items():
        h=np.zeros((4,4,n)); h[1:,1:]=np.moveaxis(J.h,0,-1).astype(float); H[:,:,i,j]=h; H[:,:,j,i]=h
    lap=np.einsum('a,aacdn->cdn',gi,H); tr2=np.einsum('c,abccn->abn',gi,H); dv=np.einsum('a,abacn->bcn',gi,H) # d_b div_c
    dd=np.einsum('b,bbn->n',gi,dv); DR=-np.einsum('a,aan->n',gi,tr2)+dd
    M=0.5*(-lap-tr2+dv+np.swapaxes(dv,0,1))
    for i in range(4): M[i,i]-=0.5*DR*g[i]
    return M
# d_p hhat
dr=-(Y@p)/np.linalg.norm(Y,axis=1)**3
S=np.zeros((4,4,n)); S[0,0]=-B**2*2*dr
for i in range(1,4): S[i,i]=2*dr
def lie(Psi):
    L=np.zeros((4,4,n))
    for i in range(3):
        for j in range(3): L[1+i,1+j]=(Psi[j].g[:,i]+Psi[i].g[:,j]).astype(float)
    return L
Ps=[[X[0]*X[1]*Ri*Ri*Ri+X[2]*Ri, X[2]*X[2]*R2.pow(-2)+Ri, X[0]*Ri*R2.inv()-X[1]*X[2]*R2.inv()],[X[2]*R2.pow(-3),X[0]*X[0]-X[1],X[1]*Ri]]
worst=0
for q in range(2):
    T=S+lie(Ps[q])*(1.0 if q==0 else 3.0)
    for (i,j) in [(0,0)]+[(a,b) for a in range(1,4) for b in range(a,4)]:
        for c in range(4):
            aff=Jet.const(1,n) if c==0 else X[c-1]
            E=DEin({(i,j):eta*aff}); lhs=-B*(np.einsum('a,b,abn,abn->n',gi,gi,E,T)*W).sum()
            rhs=-8*np.pi/B*(p[c-1] if (i,j)==(0,0) and c>0 else 0); worst=max(worst,abs(lhs-rhs))
            if (i,j)==(0,0) and c>0: print('Psi',q,'k_tautau=Y%d'%c,'lhs %.12f rhs %.12f'%(lhs,rhs))
print('28 affine tensors x 2 Psi: worst |lhs-rhs| = %.2e'%worst)
