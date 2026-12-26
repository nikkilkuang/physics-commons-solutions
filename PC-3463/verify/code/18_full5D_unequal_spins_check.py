"""Insert the slowly rotating solution with independent J1,J2 through O(alpha^3) (closed forms of uneq.py; all harmonics l=1,3 of third order) into the FULL nonlinear 5D
   Einstein-Maxwell equations (5x5 metric).  At a point (x0,z0) the third-order functions b,Om of each harmonic have ARBITRARY values and first x-derivatives; the second
   derivatives follow from the projected third-order equations.  Expected when alpha doubles: ratio 16 for the t-even components (O(alpha^4)), 32 for the t-odd ones (O(alpha^5));
   control: source of the l=1 b-equation spoiled by 1% -> ratio 8 (O(alpha^3)).      Usage: python3 18_full5D_unequal_spins_check.py U V j1 j2 x0 z0"""
import sympy as sp, mpmath as mp, sys, time
import uneq as Q
from uneq import x,z,l,lp,u,v
mp.mp.dps=50; t0=time.time(); U,V_,j1,j2,X0,Z0=[sp.Rational(a) for a in (sys.argv[1:7] if len(sys.argv)>6 else ('2','1','1','0','6','3/10'))]
sub={u:U,v:V_}; jL,jR=(j1+j2)/2,(j1-j2)/2; xp,xm,q=U**2,V_**2,U*V_; De=(x-xp)*(x-xm); f=De/x**2
LN={l:sp.log(1-xm/X0).evalf(60),lp:sp.log(1-xm/xp).evalf(60)}
num=lambda e: mp.mpf(sp.N(sp.sympify(e).subs(sub).subs({x:X0,z:Z0}).subs(LN),50))
c=lambda e: sp.sympify(e).subs(sub); dl=xm/(x*(x-xm)); dx=lambda e: sp.diff(e,x)+sp.diff(e,l)*dl
def fl(d): return dict(n=c(d['n']),gx=c(d['gx']),gz=c(d['gz']),k=[[c(e) for e in r] for r in d['k']],phx=c(d['phx']),phz=c(d['phz']))
def lin(*terms):                                                                  # linear combination of second-order field sets
    o=dict(n=0,gx=0,gz=0,k=[[0,0],[0,0]],phx=0,phz=0)
    for w,d in terms:
        for k in ('n','gx','gz','phx','phz'): o[k]+=w*d[k]
        o['k']=[[o['k'][a][b]+w*d['k'][a][b] for b in range(2)] for a in range(2)]
    return o
LL,RR,LR=fl(Q.LL(Q.VL)),fl(Q.LL(Q.VR)),fl(Q.LR()); tot=lin((jL**2,LL),(jR**2,RR),(jL*jR,LR)); V1=[jL*Q.VL[a]+jR*Q.VR[a] for a in range(2)]
# sources: work with numeric U,V ; monkeypatch-free: substitute in the symbolic currents
cur=[[c(e) for e in r] for r in Q.currents(tot,V1)]
harm={'1+':(1,Q.harmonic(1,1)),'1-':(1,Q.harmonic(1,-1)),'3+':(3,Q.harmonic(3,1)),'3-':(3,Q.harmonic(3,-1))}
def project(V):
    JMx,JMz,JEx,JEz,rhs=cur; r2=range(2); gi=Q.gi
    I=lambda e: sum(cf/(k+1) for (k,),cf in sp.Poly(sp.expand(sp.cancel(e)),z).terms())
    nr=I(sum(gi[a]*V[a]**2 for a in r2)); g=[sum(P[a]*W[a] for a in r2) for P,W in ((JMx,V),(JMz,[sp.diff(w,z) for w in V]),(JEx,V))]+[sum(JEz[a]*sp.diff(V[a],z)+rhs[a]*V[a] for a in r2)]
    def IL(e):                                                                   # e = e0+e1 l+... polynomial in l,lp with rational coefficients
        P=sp.Poly(sp.expand(sp.numer(sp.together(e))),l,lp); d=sp.denom(sp.together(e)); return sum(I(cf/d)*l**a*lp**b for (a,b),cf in P.terms())
    A1,A2,B1,B2=[IL(e) for e in g]; return num((dx(A1)-A2)/nr),num((dx(B1)-B2)/nr)
src={k:project(V) for k,(l_,V) in harm.items()}
print('projected third-order sources (s_M,s_E):',{k:(mp.nstr(a,8),mp.nstr(b,8)) for k,(a,b) in src.items()},' %.0fs'%(time.time()-t0),flush=True)
arb={'1+':('.37','-.21','.11','.43'),'1-':('-.23','.31','.17','-.29'),'3+':('.19','.27','-.33','.41'),'3-':('.51','-.47','.13','.07')}      # b,b',Om,Om' arbitrary
def jets3(spoil=0):
    o={}
    for k,(l_,V) in harm.items():
        b,bp,Om,Omp=[mp.mpf(a) for a in arb[k]]; sM,sE=src[k]; m=l_*(l_+2)-3; D0,D1=num(De/x),num(sp.diff(De/x,x)); X=mp.mpf(X0.p)/X0.q; qn=num(q); fn=num(f)
        if k[0]=='1': sM=sM*(1+spoil)
        bpp=((qn/2*Omp-sM)/2+(l_+1)**2*b/(4*X)-D1*bp)/D0; Ompp=((m*Om/4-sE)*X/fn+12*qn*bp-3*X**2*Omp)/X**3; o[k]=((b,bp,bpp),(Om,Omp,Ompp))
    return o
T=sp.Symbol('T'); fl_=lambda e: sp.Float(e,48)
def tay(e):                                                                      # Taylor polynomial in T of an expression in x,l (z symbolic): through T^2
    e=c(e); out=0
    for k in range(3): 
        P=e.subs(x,X0).subs(LN); out+=P*T**k/sp.factorial(k); e=dx(e)
    return out
print('taylor',end=' ',flush=True)
base={k:tay(e) for k,e in dict(f=f,fx=1/(4*x*f),x=x,Om=Q.Om1,b=Q.b1,n=tot['n'],gx=tot['gx'],kz=jL*jR*Q.K*Q.S,w1=Q.w1,xf=x/f).items()}
h2T=tay(Q.h2); Ph2=[(jL**2+jR**2)*c(Q.phi2p),jL*jR*c(Q.Ph)*Q.S]
ph=tay(-q/(2*x)); p2p=c(Ph2[0]); ph2=p2p.subs(x,X0).subs(LN)*T+dx(p2p).subs(x,X0).subs(LN)*T**2/2+tay(jL*jR*Q.Ph*Q.S); print('%.0fs'%(time.time()-t0),flush=True)
def fields(al,spoil):
    J=jets3(spoil); s3=sp.sqrt(3).evalf(50); al=sp.Float(al,50); r2=range(2); ser=lambda j: fl_(j[0])+fl_(j[1])*T+fl_(j[2])*T**2/2
    b3=[sum(ser(J[k][0])*harm[k][1][a] for k in harm) for a in r2]; O3=[sum(ser(J[k][1])*harm[k][1][a] for k in harm) for a in r2]
    N2=base['f']*(1+al**2*base['n']); vp=[al*base['w1']*V1[a]+al**3*base['xf']*O3[a] for a in r2]
    g=sp.zeros(5,5); g[0,0]=-N2; g[1,1]=base['fx']*(1+al**2*base['gx']); g[2,2]=base['x']/(4*z*(1-z))*(1+al**2*base['kz']); gam=[z,1-z]
    for a in r2:
        g[0,3+a]=g[3+a,0]=-N2*vp[a]
        for b in r2: g[3+a,3+b]=base['x']*((gam[a] if a==b else 0)*(1+al**2*base['kz'])+al**2*h2T*(jL**2*Q.VL[a]*Q.VL[b]+jR**2*Q.VR[a]*Q.VR[b]))
    return g,[s3*(ph+al**2*ph2),0,0]+[2*s3*(al*base['b']*V1[a]+al**3*b3[a]) for a in r2]
def residual(al,spoil=0):
    g,A=fields(al,spoil); X=[None,T,z,None,None]; rg=range(5); ev=lambda e: mp.mpf(sp.N(sp.sympify(e).subs(T,0).subs(z,Z0),50))
    g0=mp.matrix(5,5); dg=[mp.matrix(5,5) for _ in rg]; dd=[[mp.matrix(5,5) for _ in rg] for _ in rg]; dA=mp.matrix(5,5); ddA=[mp.matrix(5,5) for _ in rg]
    for i in rg:
        for j in range(i,5):
            if g[i,j]==0: continue
            g0[i,j]=g0[j,i]=ev(g[i,j])
            for k in (1,2):
                e=sp.diff(g[i,j],X[k]); dg[k][i,j]=dg[k][j,i]=ev(e)
                for m in (1,2): dd[k][m][i,j]=dd[k][m][j,i]=ev(sp.diff(e,X[m]))
        if A[i]!=0:
            for j in (1,2):
                e=sp.diff(A[i],X[j]); dA[j,i]=ev(e)
                for k in (1,2): ddA[k][j,i]=ev(sp.diff(e,X[k]))
    gi=g0**-1; Gl=lambda a,j,k:(dg[k][a,j]+dg[j][a,k]-dg[a][j,k])/2; G=[[[sum(gi[i,a]*Gl(a,j,k) for a in rg) for k in rg] for j in rg] for i in rg]; dgi=[-(gi*dg[m]*gi) for m in rg]
    dGl=lambda m,a,j,k:(dd[m][k][a,j]+dd[m][j][a,k]-dd[m][a][j,k])/2; dG=lambda m,i,j,k: sum(dgi[m][i,a]*Gl(a,j,k)+gi[i,a]*dGl(m,a,j,k) for a in rg)
    Ric=mp.matrix(5,5)
    for j in rg:
        for k in range(j,5): Ric[j,k]=Ric[k,j]=sum(dG(i,i,j,k)-dG(k,i,i,j) for i in rg)+sum(G[i][i][a]*G[a][j][k]-G[i][k][a]*G[a][i][j] for i in rg for a in rg)
    F=dA-dA.T; Fm=F*gi.T; Fu=gi*F*gi.T; F2=sum(F[i,j]*Fu[i,j] for i in rg for j in rg); E=mp.matrix(5,5)
    for i in rg:
        for j in rg: E[i,j]=Ric[i,j]-2*(sum(Fm[i,k]*F[j,k] for k in rg)-F2*g0[i,j]/6)
    E=gi*E; dls=[sum(gi[i,j]*dg[m][i,j] for i in rg for j in rg)/2 for m in rg]; dF=[ddA[m]-ddA[m].T for m in rg]
    dFu=[dgi[m]*F*gi.T+gi*dF[m]*gi.T+gi*F*dgi[m].T for m in rg]; M=[sum(dFu[m][m,n]+dls[m]*Fu[m,n] for m in (1,2)) for n in rg]
    odd=lambda i,j: (i==0)!=(j==0) and (i>2 or j>2)
    Ee=max(abs(E[i,j]) for i in rg for j in rg if not ((i in(0,))!=(j in(0,)))); Eo=max(abs(E[0,3]),abs(E[0,4]),abs(E[3,0]),abs(E[4,0])); return Ee,Eo,abs(M[0]),max(abs(M[3]),abs(M[4]))
for spoil in (0,mp.mpf('0.01')):
    r1,r2=residual('1e-6',spoil),residual('2e-6',spoil)
    print('%s (j1,j2)=(%s,%s): |Einstein even|,|Einstein odd|,|Maxwell t|,|Maxwell phi| ='%('CONTROL (1% spoiled)' if spoil else 'solution',j1,j2),[mp.nstr(a,4) for a in r1],' ratios:',[mp.nstr(b/a,6) for a,b in zip(r1,r2)],' %.0fs'%(time.time()-t0),flush=True)
