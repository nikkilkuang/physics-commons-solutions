#!/usr/bin/env python3
"""Check B1 (high-precision numerics): the vacuum Newman-Penrose Bianchi identities used in the scri^+ transport argument, and the
EXACT nonlinear Teukolsky identity for Psi_0,
   [ D1 A - B1 C - 3 Psi2 ] Psi0 = N ,
   A = Delta-4gamma+mu, C = delb-4alpha+pi, D1 = D-3eps+epsb-4rho-rhob, B1 = del+pib-alphab-3beta-4tau,
   N = (D1 B - B1 DD) Psi1 + 3 sigma ( delb Psi1 + 2(pi-alpha)Psi1 - lambda Psi0 ) - 3 kappa ( Delta Psi1 - 2(gamma-mu)Psi1 - nu Psi0 ),
   B = del-4tau-2beta, DD = D-4rho-2eps,
and its compact form
   [ D1 A - B1 C - 3 Psi2 + 3(sigma lambda - kappa nu) ] Psi0 = 4 sigma delb Psi1 - 4 kappa Delta Psi1
        + [ 4 delb sigma - 4 Delta kappa + 4 kappa(5gamma+gammab-mub) - 4 sigma(5alpha-betab+taub) - 10 Psi1 ] Psi1 .
In particular: in any null frame with Psi1 = 0 the EXACT vacuum equations give the homogeneous equation [..] Psi0 = 0.
Test metric: Kasner, exponents (-2/7,3/7,6/7) (exact vacuum, algebraically general), in a generic position-dependent null tetrad
(all 12 spin coefficients and all five Weyl scalars nonzero).  Signature (+,-,-,-), standard NP conventions."""
import mpmath as mp, sympy as sp, itertools, sys
mp.mp.dps=70
Q=sp.Rational
P=[Q(-2,7),Q(3,7),Q(6,7)]
T,x,y,z=sp.symbols('T x y z',positive=True); X=[T,x,y,z]
g=sp.diag(1,*[-T**(2*p) for p in P]); gi=g.inv()
Gam=[[[sp.simplify(sum(gi[l,s]*(sp.diff(g[s,m],X[n])+sp.diff(g[s,n],X[m])-sp.diff(g[m,n],X[s])) for s in range(4))/2) for n in range(4)] for m in range(4)] for l in range(4)]
def Rup(r,s,m,n):
    e=sp.diff(Gam[r][n][s],X[m])-sp.diff(Gam[r][m][s],X[n])
    e+=sum(Gam[r][m][l]*Gam[l][n][s]-Gam[r][n][l]*Gam[l][m][s] for l in range(4)); return sp.simplify(e)
Riem={}
for r,s,m,n in itertools.product(range(4),repeat=4):
    v=sp.simplify(g[r,r]*Rup(r,s,m,n))
    if v!=0: Riem[(r,s,m,n)]=v
Ric=[[sp.simplify(sum(Rup(l,m,l,n) for l in range(4))) for n in range(4)] for m in range(4)]
assert all(e==0 for r in Ric for e in r), "not vacuum"
Rf={k:sp.lambdify(T,v,'mpmath') for k,v in Riem.items()}
Gf={(l,m,n):sp.lambdify(T,Gam[l][m][n],'mpmath') for l in range(4) for m in range(4) for n in range(4) if Gam[l][m][n]!=0}
gd=lambda p:[mp.mpf(1)]+[-p[0]**(2*mp.mpf(q.p)/q.q) for q in P]
def tetrad(p):
    t_,x_,y_,z_=p
    e=[[mp.mpf(0)]*4 for _ in range(4)]; e[0][0]=mp.mpf(1)
    for i,q in enumerate(P): e[i+1][i+1]=t_**(-mp.mpf(q.p)/q.q)
    s2=mp.sqrt(2)
    l=[(e[0][k]+e[1][k])/s2 for k in range(4)]; n=[(e[0][k]-e[1][k])/s2 for k in range(4)]
    m=[(e[2][k]+1j*e[3][k])/s2 for k in range(4)]
    a=(mp.mpf(3)/10+x_/5-y_*z_/7)+1j*(z_/4-t_*x_/6); b=(mp.mpf(1)/5-y_/6+t_/9)+1j*(x_*y_/5+mp.mpf(1)/7)
    A=mp.exp(x_/5-z_/7+t_*y_/9); th=(y_/3+x_*z_/8)
    cj=mp.conj
    # class I (about l): m->m+a l, n->n+ab m + a mb + a ab l
    n=[n[k]+cj(a)*m[k]+a*cj(m[k])+a*cj(a)*l[k] for k in range(4)]; m=[m[k]+a*l[k] for k in range(4)]
    # class II (about n): m->m+b n, l->l+bb m+b mb+b bb n
    l=[l[k]+cj(b)*m[k]+b*cj(m[k])+b*cj(b)*n[k] for k in range(4)]; m=[m[k]+b*n[k] for k in range(4)]
    l=[A*c for c in l]; n=[c/A for c in n]; m=[mp.expj(th)*c for c in m]
    return l,n,m,[cj(c) for c in m]
h=mp.mpf(10)**(-14)
def partial(F,p,k):
    q1=list(p);q2=list(p);q3=list(p);q4=list(p); q1[k]+=h;q2[k]-=h;q3[k]+=2*h;q4[k]-=2*h
    f1,f2,f3,f4=F(q1),F(q2),F(q3),F(q4)
    if isinstance(f1,(list,tuple)): return [(8*(a-b)-(c-d))/(12*h) for a,b,c,d in zip(f1,f2,f3,f4)]
    return (8*(f1-f2)-(f3-f4))/(12*h)
def dird(v,F,p):
    vv=tetrad(p)[v]; return sum(vv[k]*partial(F,p,k) for k in range(4))
L,N,M,MB=0,1,2,3
def lower(i): return lambda p:[a*b for a,b in zip(gd(p),tetrad(p)[i])]
def covd(i,p):    # nabla_b (e_i)_a -> matrix [a][b]
    w=lower(i)(p); D=[partial(lower(i),p,k) for k in range(4)]
    G=[[mp.mpf(0)]*4 for _ in range(4)]
    for a in range(4):
        for b in range(4):
            G[a][b]=D[b][a]-sum(Gf[(s,b,a)](p[0])*w[s] for s in range(4) if (s,b,a) in Gf)
    return G
def spin(p):
    p=tuple(p)
    if p in spin.c: return spin.c[p]
    e=tetrad(p); dl,dn,dm=covd(0,p),covd(1,p),covd(2,p)
    c=lambda Mx,u,v: sum(Mx[a][b]*e[u][a]*e[v][b] for a in range(4) for b in range(4))
    S=dict(kappa=c(dl,M,L),sigma=c(dl,M,M),rho=c(dl,M,MB),tau=c(dl,M,N),pi=-c(dn,MB,L),lam=-c(dn,MB,MB),mu=-c(dn,MB,M),nu=-c(dn,MB,N),
      eps=(c(dl,N,L)-c(dm,MB,L))/2,alpha=(c(dl,N,MB)-c(dm,MB,MB))/2,beta=(c(dl,N,M)-c(dm,MB,M))/2,gamma=(c(dl,N,N)-c(dm,MB,N))/2)
    spin.c[p]=S; return S
spin.c={}
def psi(p):
    e=tetrad(p); R={k:f(p[0]) for k,f in Rf.items()}
    C=lambda a,b,c,d: sum(v*e[a][k[0]]*e[b][k[1]]*e[c][k[2]]*e[d][k[3]] for k,v in R.items())
    return [-C(L,M,L,M),-C(L,N,L,M),-C(L,M,MB,N),-C(L,N,MB,N),-C(N,MB,N,MB)]
P_=lambda i: (lambda p: psi(p)[i])
S_=lambda n: (lambda p: spin(p)[n])
def main():
    p0=[mp.mpf(13)/10,mp.mpf(2)/5,mp.mpf(-3)/7,mp.mpf(5)/9]
    s=spin(p0); W=psi(p0); cj=mp.conj
    print("min |spin coeff| = %s, min |Psi_i| = %s"%(mp.nstr(min(abs(v) for v in s.values()),4),mp.nstr(min(abs(v) for v in W),4)))
    D=lambda i:dird(L,P_(i),p0); De=lambda i:dird(N,P_(i),p0); d=lambda i:dird(M,P_(i),p0); db=lambda i:dird(MB,P_(i),p0)
    k,sg,rh,ta,pi,la,mu,nu,ep,al,be,ga=[s[n] for n in ('kappa','sigma','rho','tau','pi','lam','mu','nu','eps','alpha','beta','gamma')]
    eqs={'(1) D Psi1 - delb Psi0':-db(0)+D(1)+(4*al-pi)*W[0]-2*(2*rh+ep)*W[1]+3*k*W[2],
    '(2) D Psi2 - delb Psi1':-db(1)+D(2)+la*W[0]-2*(pi-al)*W[1]-3*rh*W[2]+2*k*W[3],
    '(3) D Psi3 - delb Psi2':-db(2)+D(3)+2*la*W[1]-3*pi*W[2]-2*(rh-ep)*W[3]+k*W[4],
    '(4) D Psi4 - delb Psi3':-db(3)+D(4)+3*la*W[2]-2*(2*pi+al)*W[3]-(rh-4*ep)*W[4],
    '(5) Del Psi0 - del Psi1':-De(0)+d(1)+(4*ga-mu)*W[0]-2*(2*ta+be)*W[1]+3*sg*W[2],
    '(6) Del Psi1 - del Psi2':-De(1)+d(2)+nu*W[0]+2*(ga-mu)*W[1]-3*ta*W[2]+2*sg*W[3],
    '(7) Del Psi2 - del Psi3':-De(2)+d(3)+2*nu*W[1]-3*mu*W[2]+2*(be-ta)*W[3]+sg*W[4],
    '(8) Del Psi3 - del Psi4':-De(3)+d(4)+3*nu*W[2]-2*(ga+2*mu)*W[3]+(4*be-ta)*W[4]}
    ok=True
    for n_,v in eqs.items():
        good=abs(v)<mp.mpf(10)**-35; ok&=good; print("Bianchi %-26s residual %s %s"%(n_,mp.nstr(abs(v),3),"OK" if good else "FAIL"))
    # exact nonlinear Teukolsky identity
    def op(v,coef,F):      # (e_v + coef) F  as a function of p
        return lambda p: dird(v,F,p)+coef(spin(p))*F(p)
    A=op(N,lambda s:-4*s['gamma']+s['mu'],P_(0)); C=op(MB,lambda s:-4*s['alpha']+s['pi'],P_(0))
    D1c=lambda s:-3*s['eps']+cj(s['eps'])-4*s['rho']-cj(s['rho']); B1c=lambda s:cj(s['pi'])-cj(s['alpha'])-3*s['beta']-4*s['tau']
    lhs=op(L,D1c,A)(p0)-op(M,B1c,C)(p0)-3*W[2]*W[0]
    Bp=op(M,lambda s:-4*s['tau']-2*s['beta'],P_(1)); DDp=op(L,lambda s:-4*s['rho']-2*s['eps'],P_(1))
    comm=op(L,D1c,Bp)(p0)-op(M,B1c,DDp)(p0)
    N_=comm+3*sg*(db(1)+2*(pi-al)*W[1]-la*W[0])-3*k*(De(1)-2*(ga-mu)*W[1]-nu*W[0])
    v=abs(lhs-N_); good=v<mp.mpf(10)**-22; ok&=good
    print("exact nonlinear Teukolsky identity residual %s  (|lhs|=%s) %s"%(mp.nstr(v,3),mp.nstr(abs(lhs),4),"OK" if good else "FAIL"))
    # structure of the commutator term: (D1 B - B1 DD) Psi1 = sigma delb Psi1 - kappa Delta Psi1 + Z Psi1 with
    #   Z = -4 Delta kappa + 4 delb sigma + kappa(14 gamma+4 gammab+6 mu-4 mub) - sigma(4 taub+6 pi+14 alpha-4 betab) - 10 Psi1
    Dk=lambda v,n_: dird(v,S_(n_),p0)
    Z=-4*Dk(N,'kappa')+4*Dk(MB,'sigma')+k*(14*ga+4*cj(ga)+6*mu-4*cj(mu))-sg*(4*cj(ta)+6*pi+14*al-4*cj(be))-10*W[1]
    v=abs(comm-(sg*db(1)-k*De(1)+Z*W[1])); good=v<mp.mpf(10)**-22; ok&=good
    print("commutator identity residual %s %s"%(mp.nstr(v,3),"OK" if good else "FAIL"))
    # final compact form: [D1 A - B1 C - 3Psi2 + 3(sigma lam - kappa nu)] Psi0
    #   = 4 sigma delb Psi1 - 4 kappa Delta Psi1 + [4 delb sigma - 4 Delta kappa + 4 kappa(5gamma+gammab-mub) - 4 sigma(5alpha-betab+taub) - 10 Psi1] Psi1
    rhs=4*sg*db(1)-4*k*De(1)+(4*Dk(MB,'sigma')-4*Dk(N,'kappa')+4*k*(5*ga+cj(ga)-cj(mu))-4*sg*(5*al-cj(be)+cj(ta))-10*W[1])*W[1]
    v=abs(lhs+3*(sg*la-k*nu)*W[0]-rhs); good=v<mp.mpf(10)**-22; ok&=good
    print("compact exact identity (rhs has a factor Psi1 in every term) residual %s %s"%(mp.nstr(v,3),"OK" if good else "FAIL"))
    print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
if __name__=='__main__': main()
