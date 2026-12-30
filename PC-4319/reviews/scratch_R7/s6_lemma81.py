# Own numerical test of Lemma 8.1: all affine static k, NON-radial cut-off eta, random Psi singular at 0.
import numpy as np
from glue import Jet,coords,chi012,sphere_quad
rng=np.random.default_rng(1)
B=0.83; giv=np.array([1/B**2,1,1,1])
def dEin_flat(T):  # T: 4x4 nested list of Jets (or None) -> values of D Ein_fl(T); derivative index 0 = 0
    n=T[0][0].v.size; H=np.zeros((4,4,4,4,n))  # H[a,b,c,e]=d_c d_e T_ab
    for a in range(4):
        for b in range(4): H[a,b,1:,1:]=T[a][b].h
    tr2=np.einsum('a,aace n->cen'.replace(' ',''),giv,H)
    lap=np.einsum('c,abccn->abn',giv,H); mix=np.einsum('l,bllan->abn',giv,H)
    R=0.5*(-lap-tr2+mix+mix.transpose(1,0,2))
    s=np.einsum('a,aan->n',giv,R); return R-0.5*s*np.diag([B**2,1,1,1])[:,:,None]
def test(kc,Mq,psi_par,p,nr=60,nt=30,nph=60):
    om,W=sphere_quad(nt,nph,np.array([0,0,1.])); g,w=np.polynomial.legendre.leggauss(nr); tot=0
    ev=np.linalg.eigvalsh(Mq); lo=1/np.sqrt(ev.max()); hi=2/np.sqrt(ev.min())
    for seg in np.array_split(np.linspace(lo,hi,9),1)[0][:-1]:
        h=(hi-lo)/8
        for gg,ww in zip(g,w):
            rh=seg+h/2*(1+gg); x=rh*om; X=coords(x); n=x.shape[1]
            q=sum(Mq[i,j]*X[i]*X[j] for i in range(3) for j in range(3)).pw(.5); eta=q.f(*chi012(q.v))
            Z=Jet.const(0,n); T=[[Z]*4 for _ in range(4)]
            for (a,b),co in kc.items():
                f=Jet.const(co[0],n)+co[1]*X[0]+co[2]*X[1]+co[3]*X[2]; T[a][b]=eta*f; T[b][a]=T[a][b]
            E=dEin_flat(T)
            r2=X[0]*X[0]+X[1]*X[1]+X[2]*X[2]; ri=r2.pw(-.5)
            dw=2*(p[0]*ri.g[0]+p[1]*ri.g[1]+p[2]*ri.g[2])          # d_parallel (2/|Y|)
            S=np.zeros((4,4,n)); S[0,0]=-B**2*dw
            for i in range(1,4): S[i,i]=dw
            a0,B0,k0=psi_par
            Psi=[a0[i]*ri+sum(B0[i,j]*X[j] for j in range(3))*ri*r2.inv()+k0[i]*(X[(i+1)%3]*X[i])*ri for i in range(3)]
            for i in range(3):
                for j in range(3): S[i+1,j+1]+=Psi[j].g[i]+Psi[i].g[j]
            tot+=(W*np.einsum('a,b,abn,abn->n',giv,giv,E,S)).sum()*rh**2*ww*h/2*B
    return -tot
p=np.array([1.,2,-2])/3
Q=rng.normal(size=(3,3)); Mq=np.eye(3)+0.12*(Q@Q.T); par=(rng.normal(size=3),rng.normal(size=(3,3)),rng.normal(size=3))
print('general affine k, all components at once:')
kc={(a,b):rng.normal(size=4) for a in range(1,4) for b in range(a,4)}; kc[(0,0)]=rng.normal(size=4)
v=test(kc,Mq,par,p); print('  LHS',v,'  RHS',-8*np.pi/B*np.dot(p,kc[(0,0)][1:]))
v=test({(0,0):np.array([.7,.3,-.4,1.1])},Mq,par,p); print('only k_tautau: LHS',v,' RHS',-8*np.pi/B*np.dot(p,[.3,-.4,1.1]))
kc={(a,b):rng.normal(size=4) for a in range(1,4) for b in range(a,4)}
v=test(kc,Mq,par,p); print('only spatial k (RHS=0): LHS',v)
