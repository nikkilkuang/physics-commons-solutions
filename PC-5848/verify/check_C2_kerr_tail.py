#!/usr/bin/env python3
"""Check C2: late-time solution of the s=+2 Teukolsky equation on Kerr (Millet arXiv:2302.06946 eq. (3)), with coupled l-modes, against the
ABSOLUTE prediction of Theorem B(b):   Psi_{l=2}(tau,r) -> kappa_2(z) Q_{2m} R_m(r) tau^(-2-z),   R_m the static profile (check C1).

Slices: tau = v - H(r), h=H' = 2+4M/r+(8M^2-c)/r^2: horizon penetrating, and tau = u+O(1/r) at scri+.  Unknown phi = r^(z-2)(r^2+a^2)^2 Psi
~ r^(2+z) Psi.  phi|_{scri+} = Q is conserved (conservation law of Section 5, linear case).  Data: phi = Q delta_{l,l0}, Q=1, phi_tau = 0.
For z>3 (Sections 11, 12; use z=7/2 or 4): Psi ~ r^-5 G(tau,omega) + Q r^(-2-z)+..., G radiative, Q conserved.  Then phi = r (r^2+a^2)^2 Psi, data phi = Q r^(3-z),
phi_tau=0, and at scri+ (row p=0) the condition d phi/d xi = 0, which holds since phi = G + O(xi^2); the prediction is the same formula, kappa_2(z)<0.
Method: Laplace transform in tau; for each lambda the radial system (nl coupled modes) is solved by Chebyshev collocation in xi,
1/r = xi^4/r_in, r_in < r_+ (no condition is needed at either end; z=3/2, 7/4 or 5/2, so expansions at scri+ are in powers of 1/r and r^(z-2),
both smooth in xi; z=2 has logarithms and is NOT resolved by this script, see check B5 for z=2); then the
inverse transform along the parabolic contour of Trefethen-Weideman-Schmelzer around the negative real axis (NT nodes).  This gives the solution up to the
quasinormal contributions exp(-omega_I tau), omega_I >~ 0.05/M, negligible for tau >= 400.  Multiprecision (python-flint).  Nothing is fitted.
usage: check_C2_kerr_tail.py a m l0 [N] [nl] [tau1] [ntau] [NT] [z] ["full": no use of the conjugation symmetry]   (default z=3/2; times tau1, 2 tau1, 4 tau1, ...)        needs: pip install python-flint
With "horizon" as last argument (all others given) the radii are r_+-0.1(r_+-r_-) (inside the black hole), r_+ and 4 (Section 13.6): for a m != 0 the same comparison;
for m=0 the profile vanishes at r_+, and the script tests that Psi decays there faster by one power, tau^(-3-z)."""
import sys, time
import flint
from flint import arb, acb, acb_mat, arb_mat
flint.ctx.prec=PREC=200
a=arb(sys.argv[1]); m=int(sys.argv[2]); l0=int(sys.argv[3])
N=int(sys.argv[4]) if len(sys.argv)>4 else 104; nl=int(sys.argv[5]) if len(sys.argv)>5 else 2; tau1=int(sys.argv[6]) if len(sys.argv)>6 else 400; ntau=int(sys.argv[7]) if len(sys.argv)>7 else 2; taus=[tau1*2**k for k in range(ntau)]
import math
NT=int(sys.argv[8]) if len(sys.argv)>8 else 2*int(10+1.2*math.log(taus[-1]))   # quadrature error 2.85^-NT of the analytic part must be << tau^-2.5
t0=time.time(); M=arb(1); s=2; z=arb(sys.argv[9] if len(sys.argv)>9 else '1.5'); big=float(z)>3; q=arb(-1) if big else 2-z; c=arb(4); I=acb(0,1); EX=4
rp=M+(M*M-a*a).sqrt(); rm=M-(M*M-a*a).sqrt(); rin=rp-arb("0.15")*(rp-rm)
lmin=max(2,abs(m)); ls=[lmin+i for i in range(nl)]; n=N+1; G=n*nl
def coup(L):              # <l m s| cos(theta) |l' m s>
    K=len(L); C=[[arb(0)]*K for _ in L]
    for i,l in enumerate(L):
        C[i][i]=arb(-m*s)/(l*(l+1))
        if i+1<K:
            v=(arb((l+1)**2-m*m)*((l+1)**2-s*s)/((2*l+1)*(2*l+3))).sqrt()/(l+1); C[i][i+1]=v; C[i+1][i]=v
    return C
Cb=coup([lmin+i for i in range(nl+2)])
S=[[(1 if i==k else 0)-sum((Cb[i][p]*Cb[p][k] for p in range(nl+2)),arb(0)) for k in range(nl)] for i in range(nl)]     # sin^2(theta)
Aang=[l*(l+1)-s*s+s for l in ls]
y=[(1-(arb.pi()*j/N).cos())/2 for j in range(n)]; y[0]=arb(0); y[N]=arb(1)
w=[arb((2 if j in(0,N) else 1)*(-1)**j) for j in range(n)]
Dy=[[(w[i]/w[j]/(y[i]-y[j]) if i!=j else arb(0)) for j in range(n)] for i in range(n)]
for i in range(n): Dy[i][i]=-sum((Dy[i][j] for j in range(n) if j!=i),arb(0))
Dm=arb_mat(Dy); D2=Dm*Dm; X_=1/rin
# Gm phi_tt = L phi + K phi_t   (rows p>0);   row p=0: phi_t = 0 (z<3), d phi/d xi = 0 (z>3)
Gm=acb_mat(G,G); Lo=acb_mat(G,G); Ko=acb_mat(G,G)
for p in range(1,n):
    yy=y[p]; x=X_*yy**EX; x1=EX*X_*yy**(EX-1); x2=EX*(EX-1)*X_*yy**(EX-2); r=1/x; De=r*r-2*M*r+a*a; R2=r*r+a*a
    h=2+4*M*x+(8*M*M-c)*x*x; hp=-(4*M*x**2+2*(8*M*M-c)*x**3)
    co=2*R2-2*De*h; k1=2*(s-1)*(r-M)-2*I*a*m; k2=De*hp-2*(s-1)*(r-M)*h+2*I*a*m*(h-1)-2*(1-2*s)*r
    for j in range(n):
        e=1 if j==p else 0
        dx=Dm[p,j]/x1; dxx=D2[p,j]/x1**2-Dm[p,j]*x2/x1**3; dr=-x**2*dx; drr=x**4*dxx+2*x**3*dx
        phi=De*(drr+2*q*x*dr+q*(q-1)*x*x*e)-k1*(dr+q*x*e); pi=co*(dr+q*x*e)-k2*e
        for i in range(nl): Lo[p*nl+i,j*nl+i]=phi-Aang[i]*e; Ko[p*nl+i,j*nl+i]=acb(pi)
    for i in range(nl):
        for k in range(nl):
            Gm[p*nl+i,p*nl+k]=acb(h*(2*R2-De*h)*(1 if i==k else 0)-a*a*S[i][k]); Ko[p*nl+i,p*nl+k]+=-2*I*a*s*Cb[i][k]
mid=lambda X: acb_mat(X.nrows(),X.ncols(),[e.mid() for e in X.entries()])
Gm,Lo,Ko=mid(Gm),mid(Lo),mid(Ko)
u0=acb_mat(G,1)
for j in range(n): u0[j*nl+(l0-lmin),0]=acb((X_*y[j]**EX)**(z-3) if j>0 else 0) if big else acb(1)
Gu=Gm*u0; Ku=Ko*u0
def resolvent(lam):
    A=Gm*(lam*lam)-Ko*lam-Lo; b=Gu*lam-Ku
    for i in range(nl):
        if big:
            for j in range(n): A[i,j*nl+i]=acb(Dm[0,j])
            b[i,0]=acb(0)
        else: A[i,i]=lam; b[i,0]=u0[i,0]
    return A.solve(b,algorithm="approx")
def Rm(r):       # static profile, normalised to 1 at infinity
    if m==0 or a==0: return acb(((r*r-2*M*r+a*a)/(r*r+a*a))**2)
    d=rp-rm; cc=-1+2*I*a*m/d; co_=[acb(1)]
    for k in range(4): co_.append(co_[-1]*((-4+k)*(1+k))/((cc+k)*(k+1)))
    y_=(rp-r)/d; H_=acb(0)
    for k in range(4,-1,-1): H_=H_*y_+co_[k]       # Horner (0**0 is not defined for balls)
    return H_/(co_[4]/d**4)/(r*r+a*a)**2
def interp(U,i,r0):
    t=(1/(r0*X_)).root(EX); b=[1/(w[j]*(t-y[j])) for j in range(n)]
    return sum((b[j]*U[j*nl+i,0] for j in range(n)),acb(0))/sum(b,arb(0))*r0**q/(r0*r0+a*a)**2
nodes=[]
for k in range(NT):
    th=arb.pi()*(2*k+1-NT)/NT; zk=NT*(arb("0.1309")-arb("0.1194")*th*th+arb("0.25")*I*th); dz=NT*(-arb("0.2388")*th+arb("0.25")*I); nodes.append((zk,zk.exp()*dz/(I*NT)))
zf=float(z); zt=z if abs(zf-round(zf))>.01 else z+arb('0.5'); qt=complex(sum((wk*zk**(1+zt) for zk,wk in nodes),acb(0))*(-1-zt).gamma())-1      # test: inverse transform of lambda^(1+z)
kap=arb(2)**(2+z)*(3-z)/5; hor=sys.argv[-1]=="horizon"; rl=[rp-arb("0.1")*(rp-rm),rp,arb(4)] if hor else [rp*arb("1.25"),arb(4),arb(10)]; rows=[]
half=(m==0 or a==0) and NT%2==0 and not (len(sys.argv)>10 and sys.argv[10]=="full")
# m=0 or a=0: nodes k and NT-1-k give complex conjugate contributions, up to the sign (-1)^(l-l0) if a!=0 (the coupling l -> l+1 is then imaginary)
conjm=lambda X: acb_mat(X.nrows(),1,[e.conjugate()*((-1)**((p%nl)-(l0-lmin)) if a!=0 else 1) for p,e in enumerate(X.entries())])
for t in taus:
    P=acb_mat(G,1)
    for zk,wk in (nodes[NT//2:] if half else nodes): P=P+resolvent((zk/t).mid())*(wk/t)
    if half: P=P+conjm(P)
    P=mid(P); rows.append([[interp(P,i,r0) for r0 in rl] for i in range(nl)])
print("Kerr a=%s m=%d, data in l=%d, z=%g; N=%d, modes l=%s, NT=%d (quadrature test %.0e), %.0f s"%(sys.argv[1],m,l0,zf,N,ls,NT,abs(qt),time.time()-t0))
def ratio(k,i): return complex(rows[k][0][i]/(kap*Rm(rl[i])*arb(taus[k])**(-2-z)))
if hor:
    exps=[-math.log(abs(complex(rows[-1][0][i]))/abs(complex(rows[-2][0][i])),2) for i in range(3)]
    print(" p_m(r_+) = %s ; formula (2/3)am(am-2ik)(k^2+a^2m^2), k=(r_+-r_-)/2 : %s"%(complex(Rm(rp)*(rp*rp+a*a)**2),complex(acb(2)/3*a*m*(a*m-2*I*(rp-rm)/2)*(((rp-rm)/2)**2+a*a*m*m))))
    ok=True
    for k,t in enumerate(taus):
        print(" tau=%5d "%t+" ".join("  r=%.4f: Psi_2 = %.5e"%(float(rl[i]),abs(complex(rows[k][0][i])))+("" if m==0 and i==1 else ", ratio to kappa_2 R_m tau^(-2-z): %.5f%+.5fi"%(ratio(k,i).real,ratio(k,i).imag)) for i in range(3)))
    print(" local exponents between the last two times: "+" ".join("%.4f"%e for e in exps)+"   (expected 2+z = %g%s)"%(2+zf,", at r_+ 3+z = %g"%(3+zf) if m==0 else ""))
    dev=lambda k,i: abs(ratio(k if k>=0 else ntau+k,i)-1)
    for i in range(3):          # the deviations are O(1/tau): halving between tau and 2 tau (at r=4, z=1.5 the deviation changes its sign and is below 1%)
        if m==0 and i==1: ok&=abs(exps[i]-3-zf)<0.1
        else: ok&=dev(-1,i)<(400 if m==0 and i==0 else 100)/taus[-1] and (1.6<dev(-2,i)/dev(-1,i)<2.5 or (i==2 and dev(-1,i)<0.01))
elif lmin==2 and l0==2:
    f=[[ratio(k,i) for i in range(3)] for k in range(ntau)]
    for k,t in enumerate(taus):
        print(" tau=%5d  Psi_2/(kappa_2 R_m tau^(-2-z)) at r=1.25r_+,4,10: %s"%(t,"  ".join("%.5f%+.5fi"%(e.real,e.imag) for e in f[k]))+("   |Psi_3/Psi_2|(r=4)=%.1e"%abs(complex(rows[k][1][1]/rows[k][0][1])) if nl>1 else ""))
    d=lambda k,i: abs(f[k][i]-1) if -k<=ntau else 9
    tl=taus[-1]
    ok=d(-1,1)<0.02 and d(-1,2)<14*(2+zf)/tl and d(-1,0)<100/tl and (ntau==1 or d(-1,2)<d(-2,2)/1.8)   # deviations O(1/tau); a=0, r=10: 39/tau at 400, 28/tau at 3200, 18/tau at 12800
    if zf>3.6: ok=ntau>1 and all(1.7<d(-2,i)/d(-1,i)<2.4 for i in (1,2)) and d(-1,1)<60/tl                # larger constants in O(1/tau): test the halving
else:
    for k,t in enumerate(taus): print(" tau=%5d  |Psi_l| tau^(2+z) at r=4, l=%s : %s"%(t,ls," ".join("%.3e"%(abs(complex(rows[k][i][1]))*t**(2+zf)) for i in range(nl))))
    g=[abs(complex(rows[k][0][1]))*taus[k]**(2+zf) for k in range(ntau)]; ok=g[-1]<g[-2]/1.6
print("OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
