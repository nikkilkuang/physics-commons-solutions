"""Exact check of the circular (Weyl-Papapetrou-type) conformal-gauge reduction in solution.md, Proposition 2.1; (S1)-(S4) are the four equations (2.3), C the constraint.
g = -rho^2/X dt^2 + X (dphi - A dt)^2 + e^kap (ds^2+du^2),  om=log rho, psi=log X.
Ricci is computed for generic polynomial (rho,X,A,kap) in exact rational arithmetic and compared with the claimed
combinations.  The twist potential Y enters only through X^2/rho dA = *dY."""
import random, sympy as sp, itertools
s,u=sp.symbols('s u'); V=[None,None,s,u]
def rnd(deg,c0=0):
    e=sp.Integer(c0)
    for i,j in itertools.product(range(deg+1),repeat=2):
        if i+j<=deg: e+=sp.Rational(random.randint(-9,9),random.randint(7,15))*s**i*u**j
    return e
def ricci(g,pt):
    R4=range(4); d1=lambda e,i: sp.Integer(0) if i<2 else sp.diff(e,V[i])
    ev=lambda e: sp.Rational(sp.sympify(e).subs(pt))
    G=g.applyfunc(ev); Gi=G.inv()
    dG=[[[ev(d1(g[a,b],c)) for c in R4] for b in R4] for a in R4]
    ddG=[[[[ev(d1(d1(g[a,b],c),d)) for d in R4] for c in R4] for b in R4] for a in R4]
    Gam=[[[sum(Gi[a,e]*(dG[e][b][c]+dG[e][c][b]-dG[b][c][e]) for e in R4)/2 for c in R4] for b in R4] for a in R4]
    dGi=[[[-sum(Gi[a,e]*dG[e][f][c]*Gi[f,b] for e in R4 for f in R4) for c in R4] for b in R4] for a in R4]
    dGam=lambda a,b,c,d: sum(dGi[a][e][d]*(dG[e][b][c]+dG[e][c][b]-dG[b][c][e])+Gi[a,e]*(ddG[e][b][c][d]+ddG[e][c][b][d]-ddG[b][c][e][d]) for e in R4)/2
    Ric=sp.zeros(4)
    for b in R4:
        for c in range(b,4):
            Ric[b,c]=Ric[c,b]=sum(dGam(a,b,c,a)-dGam(a,b,a,c) for a in R4)+sum(Gam[a][a][e]*Gam[e][b][c]-Gam[a][c][e]*Gam[e][b][a] for a in R4 for e in R4)
    return Ric
def run(seed):
    random.seed(seed)
    rho=rnd(3,3); X=rnd(3,2); A=rnd(3); E=rnd(3,2)     # E = e^kap
    pt={s:sp.Rational(1,7),u:sp.Rational(-1,5)}; ev=lambda e: sp.Rational(sp.sympify(e).subs(pt))
    g=sp.zeros(4); g[0,0]=-rho**2/X+X*A**2; g[0,1]=g[1,0]=-X*A; g[1,1]=X; g[2,2]=g[3,3]=E
    Ric=ricci(g,pt)
    grad=lambda f,h: sp.diff(f,s)*sp.diff(h,s)+sp.diff(f,u)*sp.diff(h,u)
    lap=lambda f: sp.diff(f,s,2)+sp.diff(f,u,2)
    om=sp.log(rho); psi=sp.log(X); kap=sp.log(E)
    e0=E.subs(pt); X0=X.subs(pt); r0=rho.subs(pt); A0=A.subs(pt)
    # inverse of the Killing block and mixed components
    K=sp.Matrix(2,2,lambda a,b: g[a,b].subs(pt)); Ki=K.inv(); R2=Ki*Ric[:2,:2]        # R^A_B
    trK=R2.trace()
    # |dY|^2 e^{-2psi} = X^2 |dA|^2/rho^2
    YY=X**2*grad(A,A)/rho**2
    # claims:  e^kap * tr_K Ric = -(Lap om+|d om|^2) ; e^kap*R_{phi phi}/X = -1/2[Lap psi+ d om.d psi + YY] ; twist eq.
    c1=ev((-(lap(om)+grad(om,om))))-e0*trK
    c2=ev((-(lap(psi)+grad(om,psi)+YY)/2))-e0*Ric[1,1]/X0
    tw=sp.diff(X**2/rho*sp.diff(A,s),s)+sp.diff(X**2/rho*sp.diff(A,u),u)    # div(X^2/rho grad A)
    # R_{t phi}+A R_{phi phi} = X/(2) * rho/(X^2) * e^{-kap} * tw  (up to the sign fixed here)
    c3=ev(tw)*r0/(2*X0*e0)-(Ric[0,1]+A0*Ric[1,1])
    k2=psi+kap
    # conformal block
    c4=ev((-(lap(kap)+lap(om)+grad(om,om)-grad(om,psi)+grad(psi,psi)/2-YY/2)))-(Ric[2,2]+Ric[3,3])
    d2=lambda f: (sp.diff(f,s,2)-sp.diff(f,u,2))/4        # Re d_zeta^2, d_zeta=(d_s - i d_u)/2 ; Im = -f_su/2
    # C = d^2 rho - d(2k) d rho + rho/2 [ (d psi)^2 - X^2/rho^2 (dA)^2 ]   [(dY)^2 = -(X^2/rho)^2 (dA)^2]
    re=lambda f,h:(sp.diff(f,s)*sp.diff(h,s)-sp.diff(f,u)*sp.diff(h,u))/4; im=lambda f,h:-(sp.diff(f,s)*sp.diff(h,u)+sp.diff(f,u)*sp.diff(h,s))/4
    Cre=d2(rho)-re(k2,rho)+rho/2*(re(psi,psi)-X**2/rho**2*re(A,A)); Cim=-sp.diff(rho,s,u)/2-im(k2,rho)+rho/2*(im(psi,psi)-X**2/rho**2*im(A,A))
    c5=ev((-Cre/rho))*2-(Ric[2,2]-Ric[3,3])/2
    c6=ev((-Cim/rho))*2+Ric[2,3]
    return [c1,c2,c3,c4,c5,c6]
def dbarC():
    """symbolic identity: (S1)-(S4) imply d_zetabar C = 0.  Jets are treated as free symbols."""
    L=sp.Symbol('Lam'); f={}
    # first derivatives (d,dbar) and the second derivatives d d of om,psi,kap,Y as independent symbols
    r,X,ek=sp.symbols('rho X ek',positive=True)
    D={q:sp.symbols('d%s b%s'%(q,q)) for q in ('w','p','k','Y')}          # (d q, dbar q)
    dd={q:sp.Symbol('dd%s'%q) for q in ('w','p','k','Y')}                  # d d q
    dw,bw=D['w'];dp,bp=D['p'];dk,bk=D['k'];dY,bY=D['Y']
    # grad f.grad h = 2(df bh + bf dh),  Lap = 4 d dbar
    mix={'w':-(2*dw*bw*2)/4-L*ek/2,                                       # (S1)
         'p':(-2*(dw*bp+bw*dp)-4*dY*bY/X**2-2*L*ek)/4,                    # (S2)
         'Y':(-2*(dw*bY+bw*dY)+4*(dp*bY+bp*dY))/4,                        # (S3)
         'k':(2*(dw*bp+bw*dp)-2*dp*bp+2*dY*bY/X**2)/4}                    # (S4)
    # C = d^2 rho - d(psi+kap) d rho + rho/2[(d psi)^2+(dY)^2/X^2],  rho=e^om, X=e^psi
    # dbar of each piece by the chain rule
    # d^2 rho = rho(ddw+dw^2); dbar(ddw)=d(mix_w)
    def d_of(e):  # d applied to an expression in first derivs (used for d(mix_w))
        out=0
        sub={dw:dd['w'],bw:mix['w'],ek:ek*dk}
        for a,b in sub.items(): out+=sp.diff(e,a)*b
        return out
    dbar_ddw=d_of(mix['w'])
    T1=r*bw*(dd['w']+dw**2)+r*(dbar_ddw+2*dw*mix['w'])
    T2=-(mix['p']+mix['k'])*r*dw-(dp+dk)*(r*bw*dw+r*mix['w'])
    T3=r*bw/2*(dp**2+dY**2/X**2)+r/2*(2*dp*mix['p']+2*dY*mix['Y']/X**2-2*bp*dY**2/X**2)
    # d^2 rho contains ddw*bw*rho which must cancel against dbar(ddw): all terms collected
    return sp.expand(T1+T2+T3)
if __name__=='__main__':
    print('dbar C modulo (S1)-(S4):',dbarC())
    for sd in (1,2): print('seed',sd,'residuals (tr_K, phiphi, twist, trace_conf, Re C, Im C):',run(sd),flush=True)
