"""CHECK 3b.  Symbolic version (no random numbers) of the identities of Sections 3 and 6 and of the statement on J_i in Section 9.
Metric gam = d sigma^2/tau + lam_ij dx^i dx^j, tau=det lam; everything is a rational function of the values, first and second sigma-derivatives of
lam_ij, Gam, psi_i (independent symbols) and of e, b_i, c_i; D is the derivation d/d sigma.  xi=1, F_0=-1."""
from sympy.polys.fields import field
from sympy import QQ
import time; t0=time.time()
names='a,b,c,G,p,q,a1,b1,c1,G1,p1,q1,a2,b2,c2,G2,p2,q2,e,bn,B1,B2,ca,cb'.split(',')
K,*S=field(names,QQ); s=dict(zip(names,S)); Z=K(0); I=K(1)
chain=[(s[x],s[x+'1']) for x in 'abcGpq']+[(s[x+'1'],s[x+'2']) for x in 'abcGpq']
def D(f):
    f=K(f); r=Z
    for x,dx in chain:
        d=f.diff(x)
        if d!=0: r=r+d*dx
    return r
lam=[[s['a'],s['b']],[s['b'],s['c']]]; G=s['G']; e=s['e']; psi=[s['p'],s['q']]
tau=lam[0][0]*lam[1][1]-lam[0][1]**2; Q=G*tau; R3=range(3); R2=range(2)
g=[[1/tau,Z,Z],[Z,lam[0][0],lam[0][1]],[Z,lam[0][1],lam[1][1]]]
li=[[lam[1][1]/tau,-lam[0][1]/tau],[-lam[0][1]/tau,lam[0][0]/tau]]; gi=[[tau,Z,Z],[Z,li[0][0],li[0][1]],[Z,li[1][0],li[1][1]]]
d=lambda f,i: D(f) if i==0 else Z
Ga=[[[sum((gi[i][m]*(d(g[m][j],k)+d(g[m][k],j)-d(g[j][k],m)) for m in R3),Z)/2 for k in R3] for j in R3] for i in R3]
Ric=[[sum((d(Ga[i][j][k],i)-d(Ga[i][j][i],k)+sum((Ga[i][i][m]*Ga[m][j][k]-Ga[i][k][m]*Ga[m][j][i] for m in R3),Z) for i in R3),Z) for k in R3] for j in R3]
Hs=[[d(d(G,j),i)-Ga[0][i][j]*D(G) for j in R3] for i in R3]; dG=[D(G),Z,Z]
tr=lambda T: sum((gi[i][j]*T[i][j] for i in R3 for j in R3),Z)
ok=[]
def rep(n,c): ok.append(bool(c)); print('%-86s %s'%(n,bool(c)))
mm=lambda A,B:[[sum((A[i][k]*B[k][j] for k in R2),Z) for j in R2] for i in R2]
pr=lambda f:Q*D(f)
# formula for the torus components
L=mm(li,[[D(x) for x in r] for r in lam]); mix=[[sum((li[i][k]*Ric[1+k][1+j] for k in R2),Z) for j in R2] for i in R2]
rep('R^i_j = -(1/2) d/dsigma( tau lam^-1 lam_sigma )^i_j',all(mix[i][j]==-D(tau*L[i][j])/2 for i in R2 for j in R2))
# --- (3.0): b=(bn-part, B1, B2) arbitrary: b=b_s dsigma+B_i dx^i, b_n^2=tau b_s^2
bv=[s['bn'],s['B1'],s['B2']]; bb=sum((gi[i][j]*bv[i]*bv[j] for i in R3 for j in R3),Z)
E16=[[Ric[i][j]-(Hs[i][j]/G-dG[i]*dG[j]/(2*G**2)+(e**2/(2*G**2)+bb)*g[i][j]-QQ(3,2)*bv[i]*bv[j]) for j in R3] for i in R3]
E15=tr(Hs)+2-2*e**2/G-G*bb; T16=sum((li[i][j]*E16[1+i][1+j] for i in R2 for j in R2),Z)
rep('(3.0): Q_ss + 2 + 3 Gam b_n^2 = (1.5) - 2 Gam tr_T(1.6)',D(D(Q))+2+3*G*tau*bv[0]**2==E15-2*G*T16)
# --- e != 0: A=psi_i dx^i
eps=[[Z,I],[-I,Z]]; le=mm(lam,eps); dpsi=[2*e*(le[i][0]*psi[0]+le[i][1]*psi[1]) for i in R2]        # rhs of (3.2)
# (1.7) with sqrt(det gam)=1:  psi_i,s = (2e/Gam)(*A)_{si},  *A=dsigma^(A^2 dx1-A^1 dx2)
up=[li[i][0]*psi[0]+li[i][1]*psi[1] for i in R2]; starA=[up[1],-up[0]]
rep('(1.7) <=> (3.2):  Q (2e/Gam)(*A)_{s i} = 2e lam eps psi',all(Q*(2*e/G)*starA[i]==dpsi[i] for i in R2))
u=up[0]*psi[0]+up[1]*psi[1]; A=[Z,psi[0],psi[1]]
E19=[[Ric[i][j]-(Hs[i][j]/G-dG[i]*dG[j]/(2*G**2)+e**2/(2*G**2)*(1+8*u)*g[i][j]-6*e**2/G**2*A[i]*A[j]) for j in R3] for i in R3]; E18=tr(Hs)+2-2*e**2/G*(1+2*u)
pp=[[dpsi[i]*dpsi[j] for j in R2] for i in R2]; X=sum((li[i][j]*pp[i][j] for i in R2 for j in R2),Z); lpp=mm(li,pp)
M=mm(li,[[pr(x) for x in r] for r in lam])                                   # lam^-1 lam'
r33=[[pr(M[i][j])+3*lpp[i][j]+((e**2*tau-X) if i==j else Z) for j in R2] for i in R2]
m19=[[sum((li[i][k]*E19[1+k][1+j] for k in R2),Z) for j in R2] for i in R2]
rep('(3.3) residual = -2 Q Gam * torus part of (1.9)',all(r33[i][j]==-2*Q*G*m19[i][j] for i in R2 for j in R2))
r34=pr(Q*D(G)/G)-(Q*(-2+2*e**2/G)+X); rep('(3.4) residual = Q * (1.8)',r34==Q*E18)
rep('psi\'^T lam^-1 psi\' = 4 e^2 tau u',X==4*e**2*tau*u)
trr=r33[0][0]+r33[1][1]; rep('Q_ss=-2:  Q(Q_ss+2) = tr(3.3)+(3.4)',Q*(D(D(Q))+2)==trr+r34)
P=pr(tau)/tau; psps=[[psi[i]*psi[j] for j in R2] for i in R2]; ep=mm(eps,psps)
Kc=[[M[i][j]-(P/2 if i==j else Z)+3*e*ep[i][j] for j in R2] for i in R2]
# K' with psi' eliminated by (3.2)
dps=[[dpsi[i]*psi[j]+psi[i]*dpsi[j] for j in R2] for i in R2]; dep=mm(eps,dps)
Kp=[[pr(M[i][j])-(pr(P)/2 if i==j else Z)+3*e*dep[i][j] for j in R2] for i in R2]
rep('(3.6): K\' = (3.3) - (1/2) tr (3.3), tr K = 0',all(Kp[i][j]==r33[i][j]-(trr/2 if i==j else Z) for i in R2 for j in R2) and Kc[0][0]+Kc[1][1]==0)
lK=mm(lam,Kc); rep('(3.7): lam K - K^T lam = 3 e tau u eps',lK[0][1]-lK[1][0]==3*e*tau*u)
rep('(3.7): p\' + 2e^2 tau(1+2u) = tr(3.3)',pr(P)+2*e**2*tau*(1+2*u)==trr)
K2=mm(Kc,Kc); Kep=mm(Kc,eps); pKep=sum((psi[i]*Kep[i][j]*psi[j] for i in R2 for j in R2),Z); kk=D(Q)**2+4*Q
con=-2*kk+QQ(3,2)*P**2+6*e**2*tau*(1+4*u)+K2[0][0]+K2[1][1]-6*e*pKep
rest=con+4*Q**2*E19[0][0]; al=be=None
for al_,be_ in ((x,y) for x in (-6,-4,-3,-2,-1,0,1,2,3,4,6) for y in (-6,-4,-3,-2,-1,0,1,2,3,4,6)):
    if rest==al_*r34+be_*Q*(D(D(Q))+2): al,be=al_,be_
rep('(3.8) = -4Q^2 (1.9)_ss + (%s)*(3.4) + (%s)*Q(Q_ss+2)'%(al,be),al is not None)
# J_i: 2 e^2 tau (3+4u) psi = [p psi - 2 psi' + 2 K^T psi]' modulo (3.2),(3.3),(3.7): all derivatives by the equations
lp=mm(lam,M); dle=mm([[lp[i][j] for j in R2] for i in R2],eps)
psi2=[2*e*sum((dle[i][k]*psi[k]+le[i][k]*dpsi[k] for k in R2),Z) for i in R2]   # psi''
Y=[(-2*e**2*tau*(1+2*u))*psi[i]+P*dpsi[i]-2*psi2[i]+2*sum((Kc[k][i]*dpsi[k] for k in R2),Z) for i in R2]
rep('2e^2 tau(3+4u) psi = [p psi - 2psi\' + 2K^T psi]\'',all(Y[i]==2*e**2*tau*(3+4*u)*psi[i] for i in R2))
# --- (6.1): e=0, zeta=c_i dx^i, b=zeta/Gam
zt=[s['ca'],s['cb']]; bz=[Z,zt[0]/G,zt[1]/G]; b2z=sum((gi[i][j]*bz[i]*bz[j] for i in R3 for j in R3),Z)
E0=[[Ric[i][j]-(Hs[i][j]/G-dG[i]*dG[j]/(2*G**2)+b2z*g[i][j]-QQ(3,2)*bz[i]*bz[j]) for j in R3] for i in R3]; m0=[[sum((li[i][k]*E0[1+k][1+j] for k in R2),Z) for j in R2] for i in R2]
w=sum((zt[i]*li[i][j]*zt[j] for i in R2 for j in R2),Z)
r6=[[pr(M[i][j])-3*tau*sum((li[i][k]*zt[k] for k in R2),Z)*zt[j]+(2*tau*w if i==j else Z) for j in R2] for i in R2]
rep('Sect. 6: (lam^-1 lam\')\' = 3 tau lam^-1 zeta zeta^T - 2 tau (zeta^T lam^-1 zeta) 1',all(r6[i][j]==-2*Q*G*m0[i][j] for i in R2 for j in R2))
print('ALL OK' if all(ok) else 'FAILED',sum(ok),'of',len(ok),' time %.1fs'%(time.time()-t0))
raise SystemExit(0 if all(ok) else 1)
