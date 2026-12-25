#!/usr/bin/env python3
"""Check H7 (Section 12): Newman-Penrose constants.
 (a) algebra behind (12.6) (Step 1 of Section 12.3): if Psi_i=r^(i-5)(P_i-r^-1 d P_(i-1)) (i=1..4), d a derivation, P_0=Psi_0^0, and b=b0/r+b1/r^2 solves Psi1+3b Psi2+3b^2 Psi3+b^3 Psi4=0, then the
     r^-6 coefficient of 6b^2 Psi2+8b^3 Psi3+3b^4 Psi4 is  4 b0 d psi^0 + d(10 b0^3 P2+15 b0^4 P3+6 b0^5 P4),   psi^0=P_0-(6b0^2P2+8b0^3P3+3b0^4P4).  (sympy)
 (b) nonlinear vacuum metric near scri+ with radiation (Bondi-Sachs series, exact rational polynomials in u and cos theta): the l=2 projection of the r^-6 coefficient
     of Psi_0 is exactly constant in u, its l=3 projection and the l=2 projection of the r^-5 coefficient are not.
 (c) on the same metric, pointwise: (12.5)  d_u Psi_0^[6] = -(1/2) ethb eth Psi_0^0 - 4 d(sigma^0 Psi_1^0),  d=2^(-1/2) ethb.
 (d) exact boosted and displaced Kerr metric (outgoing Kerr-Schild form, boost and displacement along the axis): the r^-6 coefficient of Psi_0 in the tetrad adapted to
     the flat metric is not zero, but its l=2 projection vanishes at every retarded time."""
import sys, functools
print=functools.partial(print,flush=True); ok=True; parts=sys.argv[1] if len(sys.argv)>1 else 'abcd'
if 'a' in parts:
    import sympy as sp
    b0,b1,P2,P3,P4,s0,x=sp.symbols('b0 b1 P2 P3 P4 psi0 x'); Dv={v:sp.Symbol('d'+v.name) for v in (b0,P2,P3,P4,s0)}
    d=lambda f: sum(sp.diff(f,v)*dv for v,dv in Dv.items())
    P1=-(3*b0*P2+3*b0**2*P3+b0**3*P4); P0=s0+6*b0**2*P2+8*b0**3*P3+3*b0**4*P4
    Ps={1:x**4*(P1-x*d(P0)),2:x**3*(P2-x*d(P1)),3:x**2*(P3-x*d(P2)),4:x*(P4-x*d(P3))}; b=x*b0+x**2*b1
    eq=sp.expand(Ps[1]+3*b*Ps[2]+3*b**2*Ps[3]+b**3*Ps[4]); B1=sp.solve(eq.coeff(x,5),b1)[0]
    Xi=sp.expand(6*b**2*Ps[2]+8*b**3*Ps[3]+3*b**4*Ps[4]).coeff(x,6).subs(b1,B1)
    r0=sp.simplify(eq.coeff(x,4)); r1=sp.simplify(Xi-4*b0*Dv[s0]-d(10*b0**3*P2+15*b0**4*P3+6*b0**5*P4)); ok&=(r0==0 and r1==0); print("(a) difference of the two sides of the identity in Step 1 of Section 12.3:",r1)
if 'b' in parts or 'c' in parts:
    from bondi_series import *
    # Psi_0 in the tetrad l=e^(-2 beta) d_r: -(gamma_rr+(2/r) gamma_r-2 beta_r gamma_r) e^(-4 beta)  [validated in (c) against the full curvature tensor]
    gam=sc(G,S2); gr=dr(gam); P=mul(add(dr(gr),sc(gr,q(2),2),sc(mul(dr(B),gr),q(-2))),expo(sc(B,q(-4)))); P={k:v*(-1) for k,v in P.items()}
    proj=lambda f,w: {i:v for i,v in sorted(functools.reduce(lambda I,t: (I.__setitem__(t[0][0],I.get(t[0][0],QQ(0))+t[1]*QQ(2,t[0][1]+1)) or I) if t[0][1]%2==0 else I,(S2*w*f).terms(),{}).items()) if v!=0}
    np2=proj(P[12],R(1)); np3=proj(P[12],y); r5=proj(P[10],R(1))
    print("(b) l=2 projection of the r^-6 coefficient (coefficients of u^k):",{k:str(v) for k,v in np2.items()}," l=3 projection: powers of u",sorted(np3)," l=2 projection of the r^-5 coefficient: powers of u",sorted(r5))
    ok&=list(np2)==[0] and max(np3)>0 and max(r5)>0
if 'c' in parts:
    from sympy import QQ as _Q
    th0=mp.mpf('1.07'); u0=mp.mpf('0.7'); val=lambda p,uu,th: mp.fsum([mp.mpf(int(cf.numerator))/int(cf.denominator)*uu**i*mp.cos(th)**j for (i,j),cf in p.terms()])
    xs=[mp.mpf(j)*mp.mpf(10)**-5 for j in (2,3,4,5,6,7)]; VM=mp.matrix([[x**k for k in range(6)] for x in xs]); h=mp.mpf(10)**-3
    def coeffs(th):      # r^-5,r^-6 coefficients of Psi_0 and r^-4 coefficient of Psi_1 from the full curvature tensor
        res=[point(u0,1/x**2,0,th) for x in xs]
        a=mp.lu_solve(VM,mp.matrix([(p[0]/x**10).real for p,x in zip(res,xs)])); c1=mp.lu_solve(VM,mp.matrix([(p[1]/x**8).real for p,x in zip(res,xs)])); return a[0],a[2],c1[0]
    C={k:coeffs(th0+k*h) for k in (-1,0,1)}
    dv=max(abs(C[0][0]/val(P[10],u0,th0)-1),abs(C[0][1]/val(P[12],u0,th0)-1)); ok&=dv<mp.mpf(10)**-15; print("(c) closed form of Psi_0 against the curvature tensor: relative deviation",mp.nstr(dv,2))
    s0=lambda th: mp.sin(th)**2*val(c,u0,th); cot=mp.cos(th0)/mp.sin(th0)
    F=lambda th: val(P[10],u0,th); D1=mp.diff(F,th0); D2=mp.diff(F,th0,2); s_=mp.sin(th0)
    ebe=D2-2*(cot*D1-F(th0)/s_**2)+3*cot*(D1-2*cot*F(th0))                                   # (d_th+3cot)(d_th-2cot) Psi_0^0
    X={k:s0(th0+k*h)*C[k][2] for k in C}; dX=((X[1]-X[-1])/(2*h)+3*cot*X[0])/mp.sqrt(2)
    lhs=val(P[12].diff(u),u0,th0); rhs=-ebe/2-4*dX; ok&=abs(lhs/rhs-1)<mp.mpf(10)**-5; print("    (12.5) at u=0.7, theta=1.07: left %s, right %s (finite difference in theta, h=1e-3)"%(mp.nstr(lhs,10),mp.nstr(rhs,10)))
if 'd' in parts:
    from jets import *; mp.mp.dps=60
    M,a,v,z0=mp.mpf(1),mp.mpf('0.8'),mp.mpf('0.4'),mp.mpf('0.7'); gm=1/mp.sqrt(1-v*v); half=mp.mpf(1)/2; one=J(mp.mpf(1)); z=J(mp.mpf(0))
    def metric(X):
        T,x,y_,Z=(X[0]-X[3]*v)*gm,X[1],X[2],(X[3]-X[0]*v)*gm-z0
        R2=x*x+y_*y_+Z*Z-a*a; r2=(R2+sqrt(R2*R2+Z*Z*(4*a*a)))*half; r=sqrt(r2); H=r*r2*M/(r2*r2+Z*Z*(a*a)); den=1/(r2+a*a)
        k=[one,(r*x-y_*a)*den*(-1),(r*y_+x*a)*den*(-1),Z/r*(-1)]                             # rest frame, outgoing: k = dt - ...
        K=[(k[0]-k[3]*v)*gm,k[1],k[2],(k[3]-k[0]*v)*gm]                                      # pull-back under the boost
        et=(-1,1,1,1); return [[H*2*K[i]*K[j]+(et[i] if i==j else 0) for j in range(4)] for i in range(4)]
    def psi(us,R0,th):
        X=[J.var(us+R0,0),J.var(R0*mp.sin(th),1),J.var(mp.mpf(0),2),J.var(R0*mp.cos(th),3)]; g=metric(X); x=X[1:]; r=sqrt(x[0]*x[0]+x[1]*x[1]+x[2]*x[2]); rh=sqrt(x[0]*x[0]+x[1]*x[1]); n_=[c/r for c in x]
        E=[[one*half]+[c*half for c in n_],[one*half]+[c*(-half) for c in n_],[z,x[0]*x[2]/(r*rh),x[1]*x[2]/(r*rh),-rh/r],[z,-x[1]/rh,x[0]/rh,z]]; et=(-1,1,1,1)
        K=[[sum((E[i][m]*E[j][n]*(g[m][n]-(et[m] if m==n else 0)) for m in range(4) for n in range(4)),z) for j in range(4)] for i in range(4)]
        toc=lambda w:[sum((cx(w[q_])*E[q_][m] for q_ in range(4)),z) for m in range(4)]
        l,n,m=[[c.v for c in toc(w)] for w in adapted(K)]; Rm,_,gi=riemann(g)
        return contract(Rm,l,m,l,m), max(abs(mp.fsum([gi[p,q_]*Rm[p][b][q_][d] for p in range(4) for q_ in range(4)])) for b in range(4) for d in range(4))
    nodes=mp.polyroots(mp.taylor(lambda t: mp.legendre(18,t),0,18)[::-1],maxsteps=200,extraprec=200); wt=[2/((1-t*t)*mp.diff(lambda s: mp.legendre(18,s),t)**2) for t in nodes]
    xs=[mp.mpf(j)*mp.mpf(10)**-6 for j in (2,3,4,5)]; VM=mp.matrix([[x**k for k in range(4)] for x in xs]); worst=0
    for us in ('-3','2.5'):
        I5=I6=mp.mpc(0); mx=mp.mpf(0); rc=mp.mpf(0)
        for t,w_ in zip(nodes,wt):
            th=mp.acos(t); val_=[psi(mp.mpf(us),1/x,th) for x in xs]; co=mp.lu_solve(VM,mp.matrix([p[0]/x**5 for p,x in zip(val_,xs)])); rc=max(rc,max(p[1] for p in val_))
            I5+=w_*(1-t*t)*co[0]; I6+=w_*(1-t*t)*co[1]; mx=max(mx,abs(co[1]))
        worst=max(worst,abs(I6)/mx); print("(d) boosted, displaced Kerr, a=0.8, v=0.4, t_*=%s: max|r^-6 coefficient| = %s, its l=2 projection = %s;  l=2 projection of the r^-5 coefficient = %s  (Ricci residual %s)"%(us,mp.nstr(mx,6),mp.nstr(abs(I6),2),mp.nstr(abs(I5),6),mp.nstr(rc,2)))
    ok&=worst<mp.mpf(10)**-9
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
