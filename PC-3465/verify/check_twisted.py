"""Twisted form of the field equation, regular at the AdS5 end nu=0.  nu=1/X_1, eta=X_2/X_1, g=X_1 ghat(nu,eta),
  ghat_{nu nu}=1/(nu(nu+s))+W_{nu nu}, ghat_{nu eta}=W_{nu eta}, ghat_{eta eta}=1/G+W_{eta eta},  H=(D^2 ghat)^{-1}, h11=H_11/nu, h12=H_12/nu,
  z=1-d_nu h11-d_eta h12 ,  Z=nu d_nu^2 h11+2 nu d_nu d_eta h12+d_eta^2 H_22-G''
  L=Z^2/(4nu)-Z z^2/(3h11)+nu z^4/(9h11^2)+T z^2/(3h11)-nu z^3/(9h11^2)      (S=int L dnu deta)
  Psi=Z/2-nu z^2/(3h11), Xi=dL/dz, Ups=dL/dh11, m11=Psi_{nn}+Xi_n+Ups, m12=2Psi_{ne}+Xi_e
  B11=h11^2 m11+h11 h12 m12+h12^2 Psi_{ee}, B12=nu h11 h12 m11+(h11 H22+nu h12^2)m12/2+h12 H22 Psi_{ee}, B22=nu^2 h12^2 m11+nu h12 H22 m12+H22^2 Psi_{ee}
  Claim:  E[g] = -nu^3 [ nu d_nu^2(nu B11)+2 nu d_nu d_eta B12+d_eta^2 B22 ].          Exact check at random rational jets, a!=b."""
import random, sys
from toric import *
F3=Fr(1,3); F9=Fr(1,9)
def pde(N,hess,G,n0,a,b):
    """hess: 2x2 series in (nu-n0,eta-e0) of order N"""
    nu=S(N,{(0,0):n0,(1,0):Fr(1)}); di=(hess[0][0]*hess[1][1]-hess[0][1]*hess[0][1]).inv(); ni=nu.inv()
    h11=hess[1][1]*di*ni; h12=-1*(hess[0][1]*di)*ni; H22=hess[0][0]*di; n=lambda u:u.d(0); e=lambda u:u.d(1)
    z=1-n(h11)-e(h12); G2=e(e(G)); T=1-G2; Z=nu*n(n(h11))+2*nu*n(e(h12))+e(e(H22))-G2; k=h11.inv(); z2=z*z; k2=k*k
    Psi=Z*Fr(1,2)-F3*(nu*z2*k); Xi=-2*F3*(Z*z*k)+4*F9*(nu*z2*z*k2)+2*F3*(T*z*k)-F3*(nu*z2*k2); Ups=F3*(Z*z2*k2)-2*F9*(nu*z2*z2*k2*k)-F3*(T*z2*k2)+2*F9*(nu*z2*z*k2*k)
    m11=n(n(Psi))+n(Xi)+Ups; m12=2*n(e(Psi))+e(Xi); Pe=e(e(Psi))
    B11=h11*h11*m11+h11*h12*m12+h12*h12*Pe; B12=nu*h11*h12*m11+Fr(1,2)*((h11*H22+nu*h12*h12)*m12)+h12*H22*Pe; B22=nu*nu*h12*h12*m11+nu*h12*H22*m12+H22*H22*Pe
    return nu*n(n(nu*B11))+2*(nu*n(e(B12)))+e(e(B22)),dict(z=z,Z=Z,h11=h11,Psi=Psi)
def background(N,a,b,s,n0,e0):
    nu=S(N,{(0,0):n0,(1,0):Fr(1)}); eta=S(N,{(0,0):e0,(0,1):Fr(1)}); G=(1-eta*eta)*((1+eta)*a+(1-eta)*b)*Fr(1,2); return nu,eta,(nu*(nu+s)).inv(),G
if __name__=='__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 3)
    for tr in range(4):
        a,b,s=Fr(random.randint(10,80),97),Fr(random.randint(10,80),97),Fr(random.randint(20,200),97); n0,e0=Fr(random.randint(40,150),97),Fr(random.randint(-60,60),97); N=6
        Wc={(i,d-i):Fr(random.randint(-9,9),60) for d in range(2,9) for i in range(d+1)}      # Taylor coefficients of W at (n0,e0)
        W=S(N+2,Wc); hn=[[W.d(0).d(0),W.d(0).d(1)],[W.d(0).d(1),W.d(1).d(1)]]; nu,eta,A,G=background(N+2,a,b,s,n0,e0); hs=[[A+hn[0][0],hn[0][1]],[hn[0][1],G.inv()+hn[1][1]]]
        val=pde(N,[[S(N,h.c) for h in r] for r in hs],G,n0,a,b)[0].v()
        # same metric in X coordinates: G^{ij}=X1 ghat_ab dnu^a/dX_i dnu^b/dX_j ; compose the series with nu=1/X1, eta=X2/X1
        X1,X2=XY(N,1/n0,e0/n0); i1=X1.inv(); dn=i1-n0; de=X2*i1-e0
        def comp(h):
            r=S(N,{(0,0):Fr(0)}); pn=[S(N,{(0,0):Fr(1)})]; pe=[S(N,{(0,0):Fr(1)})]
            for _ in range(N): pn.append(pn[-1]*dn); pe.append(pe[-1]*de)
            for (i,j),v in h.c.items():
                if i+j<=N: r=r+pn[i]*pe[j]*v
            return r
        K=[[comp(h) for h in r] for r in hs]; Jm=[[-1*(i1*i1),S(N,{(0,0):Fr(0)})],[-1*(X2*i1*i1),i1]]       # Jm[a][i]=d nu^a/dX_i
        GU=[[None]*2 for _ in range(2)]
        for i in (0,1):
            for j in (0,1):
                t=S(N,{(0,0):Fr(0)})
                for p in (0,1):
                    for q in (0,1): t=t+K[p][q]*Jm[p][i]*Jm[q][j]
                GU[i][j]=t*X1
        E=curvature(GU)['E'].v(); assert E==-n0**3*val,(E,-n0**3*val)
    print('E[g] = -nu^3 [ nu d_nu^2(nu B11)+2 nu d_nu d_eta B12+d_eta^2 B22 ] exactly at 4 random rational jets (a!=b): PASS')
