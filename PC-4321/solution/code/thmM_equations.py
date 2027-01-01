#!/usr/bin/env python3
"""Part M, equations (exact computer algebra).
  red : the reduced field equations for g=E(dr^2/r^2+dx^2/Q)+G_ab dy^a dy^b, A=A_a dy^a against the five-dimensional equations, rational arithmetic at random 2-jets
  lin : their linearisation of order n about a zero-dipole near-horizon geometry (Kaluza-Klein variables u=(P,Wt,W2,H0,Hx,H2,aa,B0,B2,N)); comparison with thmM_matrices.py
  pole: change of variables at the pole, vanishing coefficients there, equation for D, elimination of N, the tilt
  gen : writes thmM_matrices.py (only needed to regenerate that file)
Conventions:  E_mn = R_mn + l g_mn - 2(F_ma F_n^a - g_mn F^2/6) = 0,   M^n = nabla_m F^mn - (mu/4) eps^{nabcd} F_ab F_cd = 0,   mu=2 lambda/sqrt3, l=-Lambda,
              y=(t,phi1,phi2),  eps^{t r x phi1 phi2} < 0."""
import os,sys,time
import random
from fractions import Fraction as Fr
from itertools import permutations
if not __debug__: raise SystemExit('the assert statements of this program are part of the proof: do not run it with python -O')
HEIGHT=9
def rnd(h=None): h=h or HEIGHT; return Fr(random.randint(-h,h),random.randint(1,h))
def inv(M):
    n=len(M); A=[list(r)+[Fr(int(i==j)) for j in range(n)] for i,r in enumerate(M)]
    for c in range(n):
        p=next(i for i in range(c,n) if A[i][c]!=0); A[c],A[p]=A[p],A[c]; q=A[c][c]; A[c]=[z/q for z in A[c]]
        for i in range(n):
            if i!=c and A[i][c]!=0: f=A[i][c]; A[i]=[a-f*b for a,b in zip(A[i],A[c])]
    return [r[n:] for r in A]
mm=lambda A,B: [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def sign(p):
    s=1; p=list(p)
    for i in range(len(p)):
        for j in range(i): s*=(1 if p[j]<p[i] else -1)
    return s
def test5d(seed):
    random.seed(seed); r0=Fr(random.randint(1,5),random.randint(1,5)); jet=lambda: [rnd() for _ in range(6)]        # value, d_r, d_x, d_rr, d_rx, d_xx
    l=Fr(random.randint(1,5),3); mu=rnd(); q=Fr(random.randint(1,4),random.randint(1,4)); Q=[q*q,Fr(0),rnd(),Fr(0),Fr(0),rnd()]          # Q(x), sqrt Q = q
    E=jet(); E[0]=Fr(random.randint(1,9),4); L=[[Fr(1),Fr(0),Fr(0)],[rnd(4),Fr(1),Fr(0)],[rnd(4),rnd(4),Fr(1)]]; d=[Fr(random.randint(1,4),random.randint(1,3)) for _ in range(3)]
    G0=[[sum(L[a][k]*L[b][k]*d[k]**2*(-1 if k==0 else 1) for k in range(3)) for b in range(3)] for a in range(3)]; sdet=d[0]*d[1]*d[2]      # sqrt(-det G)
    G=[[None]*3 for _ in range(3)]
    for a in range(3):
        for b in range(a,3): J=jet(); J[0]=G0[a][b]; G[a][b]=G[b][a]=J
    A=[jet() for _ in range(3)]
    # ---- 5D: coordinates (r,x,t,phi1,phi2)
    def mul(f,g): return [f[0]*g[0],f[1]*g[0]+f[0]*g[1],f[2]*g[0]+f[0]*g[2],f[3]*g[0]+2*f[1]*g[1]+f[0]*g[3],f[4]*g[0]+f[1]*g[2]+f[2]*g[1]+f[0]*g[4],f[5]*g[0]+2*f[2]*g[2]+f[0]*g[5]]
    def rec(f): v=1/f[0]; return [v,-f[1]*v*v,-f[2]*v*v,2*f[1]**2*v**3-f[3]*v*v,2*f[1]*f[2]*v**3-f[4]*v*v,2*f[2]**2*v**3-f[5]*v*v]
    z=[Fr(0)]*6; r=[r0,Fr(1),Fr(0),Fr(0),Fr(0),Fr(0)]; g=[[z]*5 for _ in range(5)]; g[0][0]=mul(E,rec(mul(r,r))); g[1][1]=mul(E,rec(Q))
    for a in range(3):
        for b in range(3): g[a+2][b+2]=G[a][b]
    N=range(5); idx={(0,):1,(1,):2,(0,0):3,(0,1):4,(1,0):4,(1,1):5}
    dg=lambda m,a,b: g[a][b][idx[(m,)]] if m<2 else Fr(0); ddg=lambda m,n,a,b: g[a][b][idx[(m,n)]] if m<2 and n<2 else Fr(0)
    gi=inv([[g[a][b][0] for b in N] for a in N]); dgi=[[[-sum(gi[a][c]*dg(m,c,e)*gi[e][b] for c in N for e in N) for b in N] for a in N] for m in N]
    low=[[[ (dg(b,a,c)+dg(c,a,b)-dg(a,b,c))/2 for c in N] for b in N] for a in N]; Ga=[[[sum(gi[a][e]*low[e][b][c] for e in N) for c in N] for b in N] for a in N]
    dlow=lambda m,a,b,c: (ddg(m,b,a,c)+ddg(m,c,a,b)-ddg(m,a,b,c))/2
    dGa=[[[[sum(dgi[m][a][e]*low[e][b][c]+gi[a][e]*dlow(m,e,b,c) for e in N) for c in N] for b in N] for a in N] for m in N]
    Ric=[[sum(dGa[a][a][b][c]-dGa[c][a][b][a]+sum(Ga[a][a][e]*Ga[e][b][c]-Ga[a][c][e]*Ga[e][b][a] for e in N) for a in N) for c in N] for b in N]
    F=[[Fr(0)]*5 for _ in N]; dF=[[[Fr(0)]*5 for _ in N] for _ in N]
    for a in range(3):
        for m in range(2):
            F[m][a+2]=A[a][idx[(m,)]]; F[a+2][m]=-F[m][a+2]
            for k in range(2): dF[k][m][a+2]=A[a][idx[(k,m)]]; dF[k][a+2][m]=-dF[k][m][a+2]
    Fu=[[sum(gi[a][c]*gi[b][e]*F[c][e] for c in N for e in N) for b in N] for a in N]; F2=sum(F[a][b]*Fu[a][b] for a in N for b in N); FF=[[sum(F[a][c]*gi[c][e]*F[b][e] for c in N for e in N) for b in N] for a in N]
    Ein=[[Ric[a][b]+l*g[a][b][0]-2*(FF[a][b]-g[a][b][0]*F2/6) for b in N] for a in N]
    dlng=[sum(gi[a][b]*dg(m,a,b) for a in N for b in N)/2 for m in N]
    div=[sum(sum(dgi[m][m][c]*gi[n][e]*F[c][e]+gi[m][c]*dgi[m][n][e]*F[c][e]+gi[m][c]*gi[n][e]*dF[m][c][e] for c in N for e in N)+dlng[m]*Fu[m][n] for m in N) for n in N]
    sg=E[0]/(r0*q)*sdet; order=(2,0,1,3,4); s0=sign(order)      # eps^{t r x phi1 phi2}=-1/sqrt(-g)
    CS=[mu/4*sum(-s0*sign((n,)+p)/sg*F[p[0]][p[1]]*F[p[2]][p[3]] for p in permutations([k for k in N if k!=n])) for n in N]; Max=[a-b for a,b in zip(div,CS)]
    # ---- reduced equations: D=r d_r, '=d_x
    Dj=lambda f: r0*f[1]; DD=lambda f: r0*(f[1]+r0*f[3]); X=lambda f: f[2]; XX=lambda f: f[5]; DX=lambda f: r0*f[4]; m3=lambda h: [[h(G[a][b]) for b in range(3)] for a in range(3)]; Gi=inv(G0); Gp,Gx,Gpp,Gxx,Gpx=[m3(h) for h in (Dj,X,DD,XX,DX)]; R3=range(3)
    H=mm(Gi,Gp); K=mm(Gi,Gx); tr=lambda M: sum(M[a][a] for a in R3); Ap,Ax,App,Axx=[[h(a) for a in A] for h in (Dj,X,DD,XX)]; Q0,Q1=Q[0],Q[2]; e2=E[0]
    AA=[[Ap[a]*Ap[b]+Q0*Ax[a]*Ax[b] for b in R3] for a in R3]; tAA=tr(mm(Gi,AA)); kx=Q1/2+Q0*tr(K)/2; HH,KK=mm(H,H),mm(K,K); cross=[Ap[1]*Ax[2]-Ap[2]*Ax[1],Ap[2]*Ax[0]-Ap[0]*Ax[2],Ap[0]*Ax[1]-Ap[1]*Ax[0]]; GpH,GxK=mm(Gp,H),mm(Gx,K)
    EG=[[Gpp[a][b]+tr(H)*Gp[a][b]/2+Q0*Gxx[a][b]-Q0*GxK[a][b]+kx*Gx[a][b]-GpH[a][b]-2*l*e2*G0[a][b]+4*AA[a][b]-Fr(4,3)*tAA*G0[a][b] for b in R3] for a in R3]
    mv=lambda M,v: [sum(a*b for a,b in zip(r_,v)) for r_ in M]; esi=q/sdet
    EA=[App[a]+tr(H)*Ap[a]/2+Q0*Axx[a]-Q0*mv(Gx,mv(Gi,Ax))[a]+kx*Ax[a]-mv(Gp,mv(Gi,Ap))[a]-2*mu*esi*mv(G0,cross)[a] for a in R3]
    n1=lambda h1,h2: h2/(2*e2)-h1*h1/(2*e2*e2)                     # second derivative of nu=ln(E)/2
    EN=n1(Dj(E),DD(E))+Q0*n1(X(E),XX(E))+Q1*X(E)/(4*e2)+l/2*e2-tr(H)**2/8-Q0*tr(K)**2/8+tr(HH)/8+Q0*tr(KK)/8+tAA/3
    dtr=lambda Gab,Ha,Gb: tr(mm(Gi,Gab))-tr(mm(Ha,mm(Gi,Gb)))      # derivative of tr(G^-1 G_a) in direction b
    ns,nx=Dj(E)/(2*e2),X(E)/(2*e2); hs,hx=tr(H)/2,tr(K)/2
    c1=-dtr(Gpx,H,Gx)/2+nx*hs+ns*hx-tr(mm(H,K))/4-2*sum(Ap[a]*Gi[a][b]*Ax[b] for a in R3 for b in R3)
    c2=-dtr(Gpp,H,Gp)+3*l*e2-hs*hs-Q0*hx*hx+2*ns*hs-2*Q0*nx*hx-tr(HH)/4+Q0*tr(KK)/4-2*sum(Gi[a][b]*(Ap[a]*Ap[b]-Q0*Ax[a]*Ax[b]) for a in R3 for b in R3)
    Err,Exx,Erx=r0*r0*Ein[0][0],Q0*Ein[1][1],r0*Ein[0][1]; T=e2*sum(Gi[a][b]*Ein[a+2][b+2] for a in R3 for b in R3)
    return dict(ab=all(EG[a][b]+2*e2*Ein[a+2][b+2]==0 for a in R3 for b in R3), maxwell=all(EA[a]==e2*sum(G0[a][b]*Max[b+2] for b in R3) for a in R3),mixed=all(Ein[m][a+2]==0 for m in (0,1) for a in R3) and Max[0]==Max[1]==0,
                nu=(EN,Err+Exx,T),c1=c1==Erx,c2=(c2,Err-Exx,T))
def part_red():
    global HEIGHT
    print('1. reduced equations against the five-dimensional field equations (exact; 6 random jets with numbers of height 9, 30 with numbers of height 10^6)'); R=[test5d(s) for s in range(1,7)]; HEIGHT=10**6; R+=[test5d(s) for s in range(7,37)]; HEIGHT=9
    print('   E_ab: reduced equation = -2 e^{2nu} E_ab:',all(x['ab'] for x in R)); print('   Maxwell equation:',all(x['maxwell'] for x in R)); print('   E_ra, E_xa, M^r, M^x vanish identically:',all(x['mixed'] for x in R)); print('   E_rx = first constraint:',all(x['c1'] for x in R))
    # EN = a (E_rr r^2+E_xx Q) + b e^{2nu} G^ab E_ab ;  c2 = a'(E_rr r^2-E_xx Q)+b' T : solve from two jets, test on the others
    for nm in ('nu','c2'):
        (y1,u1,v1),(y2,u2,v2)=R[0][nm],R[1][nm]; dt=u1*v2-u2*v1; a,b=(y1*v2-y2*v1)/dt,(u1*y2-u2*y1)/dt; print('  ',{'nu':'equation for nu','c2':'second constraint'}[nm],'= %s (r^2 E_rr %s Q E_xx) + (%s) e^{2nu} G^ab E_ab:'%(a,'+' if nm=='nu' else '-',b),all(y==a*u+b*v for y,u,v in [x[nm] for x in R]))
# ---------------------------------------------------------------------------------------------------------------- linearisation
def linearise():
    """returns L1, L0 (10x10, L0 polynomial in n) with Q u''+L1 u'+L0 u=0, and the two constraints as pairs (coefficients of u', of u); symbols: jets of the background"""
    import sympy as sp
    x,r,n,eps,l,mu=sp.symbols('x r n epsilon l mu'); Q,Ga,F,Ph,om,a2=[sp.Function(k)(x) for k in ('Q','Ga','F','Ph','om','a2')]; names=['P','Wt','W2','H0','Hx','H2','aa','B0','B2','N']; u={k:sp.Function('u_'+k)(x) for k in names}; rn=r**n
    # the perturbed fields: G=p(dphi1+om_a dy^a)^2+ghat_ab dy^a dy^b, A=alpha(dphi1+om_a dy^a)+B_a dy^a, y=(t,phi2)
    P1=Q/(Ga*F)*(1+eps*rn*u['P']); wt=r*(1+eps*rn*u['Wt']); w2=om+eps*rn*u['W2']; gtt=-Ga*r**2*(1+eps*rn*u['H0']); gt2=eps*r**(n+1)*u['Hx']; g22=F*(1+eps*rn*u['H2'])
    al=Ph+eps*rn*Q*u['aa']; Bt=eps*r**(n+1)*u['B0']; B2=a2-om*Ph+eps*rn*u['B2']; nu=sp.log(Ga)/2+eps*rn*u['N']
    G=sp.Matrix([[P1*wt*wt+gtt,P1*wt,P1*wt*w2+gt2],[P1*wt,P1,P1*w2],[P1*wt*w2+gt2,P1*w2,P1*w2*w2+g22]]); A=sp.Matrix([al*wt+Bt,al,al*w2+B2])
    D=lambda f: r*sp.diff(f,r); lin=lambda e: sp.diff(e,eps).subs(eps,0); G0=G.subs(eps,0); G1=G.applyfunc(lin); A0=A.subs(eps,0); A1=A.applyfunc(lin); nu0=nu.subs(eps,0); nu1=lin(nu); Gi0=sp.simplify(G0.inv()); Gi1=-(Gi0*G1*Gi0)
    dx=lambda M: M.applyfunc(lambda e: sp.diff(e,x)); Dr=lambda M: M.applyfunc(D); tr=lambda M: M.trace(); H2=sp.Rational(1,2)
    def prod(*fs):                                        # pairs (zeroth, first order)
        f0,f1=fs[0]
        for g0,g1 in fs[1:]: f0,f1=f0*g0,f1*g0+f0*g1
        return f0,f1
    add=lambda *fs: (sum((f[0] for f in fs[1:]),fs[0][0]),sum((f[1] for f in fs[1:]),fs[0][1])); sc=lambda c,f: (f[0]*c,f[1]*c); GG=(G0,G1); Gi=(Gi0,Gi1); d1=lambda f,p: (f(p[0]),f(p[1])); trp=lambda M: (tr(M[0]),tr(M[1]))
    Gp,Gx=d1(Dr,GG),d1(dx,GG); Gpp,Gxx=d1(Dr,Gp),d1(dx,Gx); AA_=(A0,A1); Ap,Ax=d1(Dr,AA_),d1(dx,AA_); App,Axx=d1(Dr,Ap),d1(dx,Ax); H=prod(Gi,Gp); K=prod(Gi,Gx); trH,trK=trp(H),trp(K); AT=lambda v: (v[0].T,v[1].T)
    AA=add(prod(Ap,AT(Ap)),sc(Q,prod(Ax,AT(Ax)))); tAA=trp(prod(Gi,AA)); e2nu=(sp.exp(2*nu0).simplify(),2*nu1*Ga); Q1=sp.diff(Q,x); kx=(Q1/2+Q*trK[0]/2,Q*trK[1]/2)
    EG=add(Gpp,sc(H2,prod(trH,Gp)),sc(Q,Gxx),sc(-Q,prod(Gx,Gi,Gx)),prod(kx,Gx),sc(-1,prod(Gp,Gi,Gp)),sc(-2*l,prod(e2nu,GG)),sc(4,AA),sc(-sp.Rational(4,3),prod(tAA,GG)))
    cr=lambda a,b: (a[0].cross(b[0]),a[1].cross(b[0])+a[0].cross(b[1])); esi=(1/r,-(H2/r)*tr(Gi0*G1)); assert sp.simplify(G0.det()+Q*r**2)==0     # sqrt(Q/-det G)
    EA=add(App,sc(H2,prod(trH,Ap)),sc(Q,Axx),sc(-Q,prod(Gx,Gi,Ax)),prod(kx,Ax),sc(-1,prod(Gp,Gi,Ap)),sc(-2*mu,prod(esi,GG,cr(Ap,Ax)))); tr2=lambda M: (tr(M[0]*M[0]),2*tr(M[0]*M[1]))
    EN=add((D(D(nu0)),D(D(nu1))),sc(Q,(sp.diff(nu0,x,2),sp.diff(nu1,x,2))),sc(Q1/2,(sp.diff(nu0,x),sp.diff(nu1,x))),sc(l/2,e2nu),sc(-sp.Rational(1,8),prod(trH,trH)),sc(-Q/8,prod(trK,trK)),sc(sp.Rational(1,8),tr2(H)),sc(Q/8,tr2(K)),sc(sp.Rational(1,3),tAA))
    # background: second derivatives from (B1)-(B4), omega and a2 from their first integrals
    q0,q1,g0,g1,f0,f1,h0,h1,w0,Ps=sp.symbols('Q Q1 G G1 F F1 Phi Phi1 omega Phis'); q=sp.Rational(4,3); ct=mu*(h0**2-Ps**2); bt=q*mu*(h0-Ps)**2*(h0+2*Ps); q2=-2+6*l*g0; Nn=q*h0**2/g0-q*g0*f0*h1**2+2*q*ct**2*f0/q0+bt**2*g0*f0**2/q0**2; Rr=-2+2*l*g0+q0/(g0**2*f0)+2*q*h0**2/g0+q*g0*f0*h1**2+q*ct**2*f0/q0
    f2=f0/q0*(2*l*g0-Nn-q1*f1/f0)+f1**2/f0; g2=g0/q0*(Rr-q1*g1/g0)+g1**2/g0; h2=(-h0/g0-2*mu*h0*ct*f0/q0-ct*bt*g0*f0**2/q0**2-(g1*f0+g0*f1)*h1)/(g0*f0); w1=-bt*g0*f0**2/q0**2; a21=w0*h1+ct*f0/q0
    tot=lambda e: sp.diff(e,q0)*q1+sp.diff(e,q1)*q2+sp.diff(e,g0)*g1+sp.diff(e,g1)*g2+sp.diff(e,f0)*f1+sp.diff(e,f1)*f2+sp.diff(e,h0)*h1+sp.diff(e,h1)*h2+sp.diff(e,w0)*w1; A20=sp.Symbol('A20')
    bg={Q:(q0,q1,q2),Ga:(g0,g1,g2),F:(f0,f1,f2),Ph:(h0,h1,h2),om:(w0,w1,tot(w1)),a2:(A20,a21,tot(a21))}; us={k:sp.symbols(f'{k}_0 {k}_1 {k}_2') for k in names}
    def conv(e):
        T=[(sp.Derivative(f,(x,2)),c) for f,(a,b,c) in bg.items()]+[(sp.Derivative(u[k],(x,2)),us[k][2]) for k in names]+[(sp.Derivative(f,x),b) for f,(a,b,c) in bg.items()]+[(sp.Derivative(u[k],x),us[k][1]) for k in names]+[(f,a) for f,(a,b,c) in bg.items()]+[(u[k],us[k][0]) for k in names]
        for a,b in T: e=e.subs(a,b)
        return e
    # constraints: c1 = E_rx r, c2 = r^2 E_rr-Q E_xx+e^{2nu} G^ab E_ab
    hs,hx=sc(H2,trH),sc(H2,trK); ns=(D(nu0),D(nu1)); nx=(sp.diff(nu0,x),sp.diff(nu1,x)); el=lambda M: (M[0][0,0],M[1][0,0]); tp=lambda A_,B_: trp(prod(A_,B_)); q4=sp.Rational(1,4)
    c1=add((-D(hx[0]),-D(hx[1])),prod(nx,hs),prod(ns,hx),sc(-q4,tp(H,K)),sc(-2,el(prod(AT(Ap),Gi,Ax)))); c2=add((-2*D(hs[0]),-2*D(hs[1])),sc(3*l,e2nu),sc(-1,prod(hs,hs)),sc(-Q,prod(hx,hx)),sc(2,prod(ns,hs)),sc(-2*Q,prod(nx,hx)),sc(-q4,tp(H,H)),sc(Q/4,tp(K,K)),sc(-2,el(prod(AT(Ap),Gi,Ap))),sc(2*Q,el(prod(AT(Ax),Gi,Ax))))
    zero=[sp.simplify(conv(EG[0][i,j].doit())) for i in range(3) for j in range(i,3)]+[sp.simplify(conv(EA[0][i].doit())) for i in range(3)]+[sp.simplify(conv(EN[0].doit())),sp.simplify(conv(c1[0].doit()))]; z2=sp.factor(sp.simplify(conv(c2[0].doit())))
    idx=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]; E1=[conv(EG[1][i,j].doit()) for i,j in idx]+[conv(EA[1][i].doit()) for i in range(3)]+[conv(EN[1].doit())]; D1=[conv(G1[i,j].doit()) for i,j in idx]+[conv(A1[i].doit()) for i in range(3)]+[conv(nu1.doit())]; wr=[2,1,1,0,0,0,1,0,0,0]
    cut=lambda e,w: sp.powsimp(sp.expand(e/r**(n+w))).subs(r,1); E1=[cut(e,w) for e,w in zip(E1,wr)]; D1=[cut(e,w) for e,w in zip(D1,wr)]; U=[[us[k][m] for k in names] for m in range(3)]; jac=lambda E,V: sp.Matrix([[sp.diff(e,a) for a in V] for e in E])
    T=jac(D1,U[0]); Ti=T.inv().applyfunc(sp.simplify); second=(jac(E1,U[2]).applyfunc(sp.simplify)-q0*T).applyfunc(sp.simplify)==sp.zeros(10,10); fac=lambda M: M.applyfunc(lambda e: sp.factor(sp.simplify(e))); L1=fac(Ti*jac(E1,U[1])); L0=fac(Ti*jac(E1,U[0]))
    cs=[]
    for c in (c1,c2): e=cut(conv(c[1].doit()),0); assert all(sp.diff(e,z)==0 for z in U[2]); cs.append((fac(jac([e],U[1])),fac(jac([e],U[0]))))
    return dict(names=names,zero=zero,z2=z2,second=second,free=all(not e.has(w0,A20) for M in [L1,L0]+[m for c in cs for m in c] for e in M),L1=L1,L0=L0,C=cs)
def regular(d):
    """Phi=Phis+Q c: all negative powers of Q cancel.  Lists of matrices [L1],[L00,L01,L02],[C1],[C2] (C1: first constraint times Q; derivative part n^0,n^1, then undifferentiated part n^0,n^1,n^2)"""
    import sympy as sp
    Q,G,F,Phi,Ps,l,n,c,iG,iF=sp.symbols('Q G F Phi Phis l n c iG iF')
    def reg(e,times=1):
        e=sp.expand(sp.cancel(sp.together((e*times).subs(Phi,Ps+Q*c)))); num,den=sp.fraction(sp.together(e)); assert not den.has(Q); return sp.expand(sp.expand(e).subs(l,1).replace(lambda z: z.is_Pow and z.exp.is_negative and z.base in (G,F),lambda z: {G:iG,F:iF}[z.base]**(-z.exp)))
    co=lambda M,ks: [M.applyfunc(lambda e: sp.expand(e).coeff(n,k)) for k in ks]; L0=d['L0'].applyfunc(reg); out=[[d['L1'].applyfunc(reg)],co(L0,range(3))]
    for (a,b),t in zip(d['C'],(Q,1)): out.append(co(a.applyfunc(lambda e: reg(e,t)),range(2))+co(b.applyfunc(lambda e: reg(e,t)),range(3)))
    return out
def part_gen(R):
    import sympy as sp
    from sympy.printing.pycode import PythonCodePrinter
    class Pr(PythonCodePrinter):
        def _print_Rational(s,e): return f'_r({e.p},{e.q})'
        def _print_Half(s,e): return '_r(1,2)'
    def code(fn,Ms):
        flat,pos=[],[]
        for a,M in enumerate(Ms):
            for i in range(M.rows):
                for j in range(M.cols):
                    if M[i,j]!=0: flat.append(M[i,j]); pos.append((a,i,j))
        rep,out=sp.cse(flat,symbols=sp.numbered_symbols('t'),optimizations='basic'); pc=lambda e: Pr().doprint(e); s=[f'def {fn}(v):','    Q,Q1,G,iG,G1,F,iF,F1,c,Phi1,Phis,mu=[v[k] for k in ("Q","Q1","G","iG","G1","F","iF","F1","c","Phi1","Phis","mu")]']
        return '\n'.join(s+[f'    {a}={pc(b)}' for a,b in rep]+['    return {'+', '.join(f'{p}: {pc(e)}' for p,e in zip(pos,out))+'}'])
    src=["# generated by thmM_equations.py gen: coefficient matrices of  Q u''+L1 u'+(L00+n L01+n^2 L02) u=0,  u=['P','Wt','W2','H0','Hx','H2','aa','B0','B2','N']; keys (matrix,row,column); c=(Phi-Phi*)/Q, iG=1/G, iF=1/F, Lambda=-1","NAMES=['P', 'Wt', 'W2', 'H0', 'Hx', 'H2', 'aa', 'B0', 'B2', 'N']",'from fractions import Fraction as _r      # replaced by exact ball quotients in the rigorous programs',code('L1',R[0]),code('L0',R[1]),
         '# constraints: Q*(first constraint) and second constraint; keys (k,0,j): k=0,1: coefficient of n^k u_j\', k=2,3,4: coefficient of n^(k-2) u_j',code('C1',R[2]),code('C2',R[3])]
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'thmM_matrices.py'),'w').write('\n'.join(src).replace('math.','')+'\n')
def part_lin(gen=False):
    import sympy as sp
    t=time.time(); print('2. linearisation of order n about the background (B1)-(B4)'); d=linearise(); q,q1,g,g1,f,f1,h,h1,Ps,l,mu=sp.symbols('Q Q1 G G1 F F1 Phi Phi1 Phis l mu'); P=q/(g*f); U1=g1/g; Pi=q1/q-g1/g-f1/f; ct=mu*(h**2-Ps**2); bt=sp.Rational(4,3)*mu*(h-Ps)**2*(h+2*Ps)
    C=2-3*l*g+q1*(U1+Pi/2)-q*(U1**2+U1*Pi+Pi**2)/2-P/(2*g)-2*h**2/g-2*q*h1**2/P-bt**2/(2*g*P**2)-2*ct**2/(g*P)      # the first-order constraint of the background, (G8)
    print('   zeroth order: E_ab, Maxwell, first constraint vanish modulo (B1)-(B4):',all(e==0 for e in d['zero'][:9]+d['zero'][10:]),"; second constraint = -(the first-order constraint (G8)):",sp.simplify(d['z2']+C)==0,'; equation for nu = 1/2 second constraint:',sp.simplify(d['zero'][9]-d['z2']/2)==0)
    print("   second-order part = Q u'':",d['second'],'; coefficients free of omega, a_2:',d['free'],'; constraints contain no second derivatives: True',round(time.time()-t),'s',flush=True)
    R=regular(d); print('   regular form: no negative powers of Q:',True,round(time.time()-t),'s',flush=True)
    if gen: part_gen(R); return
    import thmM_matrices as T                             # exact comparison (all entries, as polynomials) with the matrices used by the rigorous programs
    V={k:sp.Symbol(k) for k in ('Q','Q1','G','iG','G1','F','iF','F1','c','Phi1','Phis','mu')}; T._r=lambda a,b: sp.Rational(a,b); red=lambda e: sp.expand(sp.expand(e).subs({V['iG']:1/V['G'],V['iF']:1/V['F']})); ok=True; m=0
    for Ms,f in zip(R,(T.L1,T.L0,T.C1,T.C2)):
        D=f(V); keys=set(D)
        for a,M in enumerate(Ms):
            for i in range(M.rows):
                for j in range(M.cols): keys.discard((a,i,j)); m+=1; ok&=(red(M[i,j]-D.get((a,i,j),0))==0)
        ok&=not keys
    print('   equal to thmM_matrices.py (symbolically, all %d entries):'%m,ok,round(time.time()-t),'s',flush=True)
# ---------------------------------------------------------------------------------------------------------------- behaviour at the pole
NEW=['D','H0','H2','Hx','b0','b2','w0','w2','a','N']; CE=dict(D=1,H0=1,H2=1,Hx=1,b0=1,b2=1,w0=2,w2=2,a=2)      # CE[i] Q'(1): first-order coefficient at the pole; for D it is 3/2, for N it is 1/2
def part_pole():
    """identities used by thmM_orders.py and thmM_large_n.py.  Pole: Q=0, Phi=Phi* (c=(Phi-Phi*)/Q arbitrary), k's at their values there; Q^2'=... only (B1)-(B4) with Q=0"""
    import sympy as sp, thmM_matrices as T
    t=time.time(); print('3. behaviour at the pole and elimination of N'); T._r=lambda a,b: sp.Rational(a,b); V={k:sp.Symbol(k) for k in ('Q','Q1','G','G1','F','F1','c','Phi1','Phis','mu')}; V['iG'],V['iF']=1/V['G'],1/V['F']; Q,Q1,G,G1,F,F1,c,P1,Ps,mu=[V[k] for k in ('Q','Q1','G','G1','F','F1','c','Phi1','Phis','mu')]; Phi=Ps+Q*c
    M=lambda D,a,sh=(10,10): sp.Matrix(sh[0],sh[1],lambda i,j: D.get((a,i,j),0)); L1=M(T.L1(V),0); L0=[M(T.L0(V),a) for a in range(3)]; C=[[M(f(V),a,(1,10)) for a in range(5)] for f in (T.C1,T.C2)]; nm=T.NAMES
    k1,kD,kH,kB=sp.symbols('k1 kD kH kB'); o={k:sp.Symbol('o_'+k) for k in nm}; b0=o['B0']+Ps*o['Wt']; b2=o['B2']+Ps*o['W2']
    ex=[o['P']+o['H0']+o['H2'],o['H0'],o['H2'],o['Hx'],b0,b2,o['Wt']+k1*b0,o['W2']+k1*b2,o['aa']+kD*(o['P']+o['H0']+o['H2'])+kH*(o['H0']+o['H2'])+kB*b2,o['N']]; R=sp.Matrix([[sp.diff(e,o[k]) for k in nm] for e in ex]); Ri=R.inv().applyfunc(sp.cancel); can=lambda M_: M_.applyfunc(lambda e: sp.factor(sp.cancel(sp.together(e))))
    L1o,L0o,Ko=L1,L0,[Q1*C[0][a]+Q*C[1][a] for a in range(5)]; L1=can(R*L1*Ri); L0=[can(R*m*Ri) for m in L0]; K=[can(k_*Ri) for k_ in Ko]; ix=NEW.index
    # values at the pole.  The constants k are the values of 4F Gamma Phi'/Q', -Phi'/Q', Phi'/Q', 2 mu Phi*/(F Gamma Q') at Q=0
    at=lambda e: sp.factor(sp.cancel(sp.together(e.subs({k1:4*F*G*P1/Q1,kD:-P1/Q1,kH:P1/Q1,kB:2*mu*Ps/(F*G*Q1)}).subs(Q,0)))); fin=all(not sp.denom(sp.together(e)).subs(Q,0)==0 for m in [L1]+L0+K for e in m); print('   all coefficients finite at Q=0:',fin)
    z=lambda e: sp.simplify(at(e))==0; res={}
    # (i) rows and columns that decouple, for all Q and all k
    I=sp.eye(10); two=sp.diag(*([1]*10)); res['L02=1 (all rows except N column)']=all(sp.simplify(L0[2][i,j]-(1 if i==j else 0))==0 for i in range(9) for j in range(9))
    print('   L02 (columns, rows other than N):',res['L02=1 (all rows except N column)'],'; L02 column N:',[sp.simplify(L0[2][i,9]) for i in range(9)],'; row N:',[sp.simplify(L0[2][9,j]) for j in range(10)])
    print('   L01 diagonal:',[sp.simplify(L0[1][i,i]) for i in range(10)],'; L1 diagonal/Q\':',[sp.factor(L1[i,i]/Q1) for i in (0,)])
    print('   row D: L1',[sp.factor(x) for x in L1[0,:]],' L00',[sp.factor(x) for x in L0[0][0,:]],' L01',[sp.factor(x) for x in L0[1][0,:]])
    print('   column N: L1',[sp.factor(x) for x in L1[:,9]],' L01',[sp.factor(x) for x in L0[1][:,9]]); print('             L00',[sp.factor(x) for x in L0[0][:,9]])
    # (ii) zeros at the pole
    c_=lambda a: CE.get(a); names=NEW[1:9]; g={'H0':-sp.Rational(8,3)*F*G*P1,'H2':-sp.Rational(8,3)*F*G*P1,'b2':-2*mu*F*Phi}
    res['L1_ii(1)=c_i Q\'']=all(z(L1[ix(a),ix(a)]-CE[a]*Q1) for a in names); res['L1_ij(1)=0 for c_i<=c_j']=all(z(L1[ix(a),ix(b)]) for a in names for b in names if a!=b and CE[a]<=CE[b]); res['L1_iD(1)=0']=all(z(L1[ix(a),0]) for a in names)
    res['L01_ii=1']=all(sp.simplify(L0[1][ix(a),ix(a)]-1)==0 for a in names); res['L01_ij(1)=0 for c_i<c_j']=all(z(L0[1][ix(a),ix(b)]) for a in names for b in names if CE[a]<CE[b])
    res['L00_ij(1)=0 for c_i<c_j, except j=a, i in {H0,H2,b2}']=all(z(L0[0][ix(a),ix(b)]) for a in names for b in names if CE[a]<CE[b] and not (b=='a' and a in g)); res['L00_ia(1)=Q\' g_i']=all(z(L0[0][ix(a),ix('a')]-Q1*g[a]) for a in g); res['L1_ia/Q finite']=all(z(L1[ix(a),ix('a')]) for a in g)
    # (iii) constraint K=Q'(first constraint x Q)+Q(second constraint)
    qh=Q+Q1**2/4; res['K: coefficient of N = 2(n q^+3 Gamma Q)']=sp.simplify(K[2][9]-6*G*Q)==0 and sp.simplify(K[3][9]-2*qh)==0 and sp.simplify(K[4][9])==0; res['K: no N\'']=all(sp.simplify(K[a][9])==0 for a in (0,1)); res['K: u_j\' only n^0 (j other than D)']=all(sp.simplify(K[1][ix(b)])==0 for b in names); res['K: no n^2 u_j (j other than D)']=all(sp.simplify(K[4][ix(b)])==0 for b in names)
    res['K1_j(1)=0']=all(z(K[0][ix(b)]) for b in names) and z(K[0][0]) and z(K[1][0]); res['K0_j(1)=0 for c_j=2']=all(z(K[2+a][ix(b)]) for a in (0,1) for b in names if CE[b]==2)
    d0=sp.diff(K[0][0],Q); lim=lambda e: at(sp.cancel(sp.together(e/Q))); res['2K00_D-k_D0 Q\'=0 at the pole']=z(2*K[2][0]-lim(K[0][0])*Q1); res['2K01_D-k_D1 Q\'=0 at the pole']=z(2*K[3][0]-lim(K[1][0])*Q1); res['K02_D=-Q']=sp.simplify(K[4][0]+Q)==0
    for k,v in res.items(): print('   %-62s %s'%(k,v))
    # (iv) D-equation -> rho_1 equation:  D=2 rho/sqrt Q, d/dchi=sqrt Q d/dx, Q''=-2+6 Gamma
    x=sp.Symbol('x'); q=sp.Function('q')(x); rh=sp.Function('rho')(x); n,N=sp.symbols('n N'); D=2*rh/sp.sqrt(q); e=q*sp.diff(D,x,2)+sp.Rational(3,2)*sp.diff(q,x)*sp.diff(D,x)+n*(n+2)*D-12*G*N; chi=sp.sqrt(q)*sp.diff(sp.sqrt(q)*sp.diff(rh,x),x)+((n+1)**2-3*G)*rh-6*G*sp.sqrt(q)*N
    print('   rho_1 equation: ',sp.simplify((e*sp.sqrt(q)/2-chi).subs(sp.Derivative(q,(x,2)),-2+6*G))==0)
    # (v) k_B x instead of k_B in the variable a (then a is odd): u=S(x)v, S'=-k_B E(aa,b2):  L1 -> L1-2 k_B Q E(a,b2),  L00_(i,b2) -> L00_(i,b2)-k_B L1_(i,a),  K0_b2 -> K0_b2-k_B K1_a   (everything else: k_B replaced by k_B x)
    random.seed(11); rr=lambda: sp.Rational(random.randint(1,9)*random.choice((-1,1)),random.randint(1,9)); ok=True
    for _ in range(3):
        kb,x_,nn=rr(),rr(),random.randint(1,20); sub={V[k]:rr() for k in ('Q','Q1','G','G1','F','F1','c','Phi1','Phis','mu')}; sub.update({k1:rr(),kD:rr(),kH:rr(),kB:kb*x_}); ev=lambda M_: M_.subs(sub); v=[sp.Matrix([rr() for _ in range(10)]) for _ in range(3)]; S=ev(Ri); dS=sp.zeros(10,10); dS[nm.index('aa'),ix('b2')]=-kb; q_=sub[Q]
        u=[S*v[0],S*v[1]+dS*v[0],S*v[2]+2*dS*v[1]]; pn=lambda Ms: ev(Ms[0])+nn*ev(Ms[1])+nn**2*ev(Ms[2]); left=ev(R)*(q_*u[2]+ev(L1o)*u[1]+pn(L0o)*u[0]); A1=ev(L1); A0=pn(L0); c_a=A1[:,ix('a')]; A0[:,ix('b2')]=A0[:,ix('b2')]-kb*c_a; A1[ix('a'),ix('b2')]-=2*kb*q_
        k1_=ev(K[0])+nn*ev(K[1]); k0_=pn(K[2:]); k0_[0,ix('b2')]-=kb*k1_[0,ix('a')]; ok&=(left-(q_*v[2]+A1*v[1]+A0*v[0])==sp.zeros(10,1)) and ((ev(Ko[0])+nn*ev(Ko[1]))*u[1]+pn(Ko[2:])*u[0]-k1_*v[1]-k0_*v[0]==sp.zeros(1,1))
    print('   a=aa+...+k_B x b2: transformed system and constraint (exact, 3 random jets):',ok)
    # (vi) the tilt: W2=1, Hx=-Gamma, all others 0, n=1.  Gamma''=[...] from (B1)-(B4)
    q43=sp.Rational(4,3); ct=mu*(Phi**2-Ps**2); sH=mu*c*(Phi+Ps); bH=q43*mu*c*c*(Phi+2*Ps); G2Q=G*(-2-2*G*0+(-2+2*G)*0); Rr=-2+2*G+Q/(G**2*F)+2*q43*Phi**2/G+q43*G*F*P1**2+q43*ct*sH*F; G2=lambda: (G*(Rr-Q1*G1/G)+Q*G1**2/G)/Q
    M_=[T.L1(V),T.L0(V)]; row=lambda D_,a: [D_.get((a,i,nm.index('W2')),0) for i in range(10)],; w=[0]*10
    for i in range(10): w[i]=M_[1].get((0,i,2),0)+M_[1].get((1,i,2),0)+M_[1].get((2,i,2),0)-G*(M_[1].get((0,i,4),0)+M_[1].get((1,i,4),0)+M_[1].get((2,i,4),0))-G1*M_[0].get((0,i,4),0)
    w[4]=w[4]-Q*G2(); tl=[sp.simplify(e) for e in w]; print('   tilt solves the ten equations (n=1):',all(e==0 for e in tl),tl if any(tl) else ''); cs=[sp.simplify(sum(C[k][a][2] for a in (2,3,4))-G*sum(C[k][a][4] for a in (2,3,4))-G1*(C[k][0][4]+C[k][1][4])) for k in (0,1)]; print('   and the two constraints:',cs,round(time.time()-t),'s')
if __name__=='__main__':
    a=sys.argv[1:] or ['red','lin','pole']
    if 'gen' in a: part_lin(True); sys.exit()
    if 'red' in a: part_red()
    if 'lin' in a: part_lin()
    if 'pole' in a: part_pole()
