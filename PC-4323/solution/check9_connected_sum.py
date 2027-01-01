"""Exact checks for Section 11 (existence of a purely magnetic horizon on #^3(S^1xS^2)).  Usage: check9_connected_sum.py [a|b|c|d|e|f]
(a) (8.4)-(8.8) in isothermal coordinates <-> G1=G2=G3=0 and Q=0 ; (b) Q is holomorphic, value on the axis ; (c) linearisation (11.11), (11.12) ; (d) remainder (11.16) ;
(e) integral identities of Lemmas 11.2 and 11.4 on polynomials, eigenvalues of J, adjoint of S1 ; (f) families N_j,T_j,D_j and Laplacian of the explicit part of Lambda"""
import sympy as sp, sys, time
I=sp.I; R=sp.Rational; x,Y=sp.symbols('x Y',real=True)
bad=[]
def rep(name,ok): print(('ok   ' if ok else 'FAIL ')+name); sys.stdout.flush(); 0 if ok else bad.append(name)
# jets: functions f in {S (sigma), P (phi), L (Lam)} ; symbol f_ij = d_x^i d_Y^j f
class Jets:
    def __init__(s,names,order): s.n=names; s.o=order; s.v={(f,i,j):sp.Symbol('%s_%d%d'%(f,i,j)) for f in names for i in range(order+1) for j in range(order+1-i)}
    def __call__(s,f,i=0,j=0): return s.v[(f,i,j)]
def setup(order,names=('S','P','L')):
    J=Jets(names,order); V,K,E=sp.symbols('V K E')      # V=sech sigma, K=-tanh sigma, E=2exp(Lam-3phi) ; dV=V K dS, dK=-V^2 dS, dE=E(dL-3dP)
    def D(f,k):      # total derivative, k=0: x, 1: Y
        r=sp.diff(f,x if k==0 else Y)
        for (n,i,j),v in J.v.items():
            c=sp.diff(f,v)
            if c!=0: r+=c*J(n,i+1-k,j+k)
        a,b=(1,0) if k==0 else (0,1); dS,dP,dL=J('S',a,b),J('P',a,b),J('L',a,b); return r+sp.diff(f,V)*V*K*dS-sp.diff(f,K)*V**2*dS+sp.diff(f,E)*E*(dL-3*dP)
    lap=lambda f:D(D(f,0),0)+D(D(f,1),1); dot=lambda f,g:D(f,0)*D(g,0)+D(f,1)*D(g,1); S,P,L=J('S'),J('P'),J('L')
    G1=lap(S)+dot(P,S)+K*dot(S,S); G2=lap(P)+dot(P,P)+K*dot(S,P)+E-V**2*dot(S,S); G3=lap(L)+R(3,2)*dot(P,P)-R(3,2)*V**2*dot(S,S)+E; return J,V,K,E,D,lap,dot,S,P,L,G1,G2,G3
def red(e,V,K): return sp.expand(sp.expand(e).subs(K,sp.Symbol('KK')).replace(lambda t:t.is_Pow and t.base==sp.Symbol('KK') and t.exp.is_Integer and t.exp>1,lambda t:(1-V**2)**(t.exp//2)*sp.Symbol('KK')**(t.exp%2)).subs(sp.Symbol('KK'),K))
def part_a():
    J,V,K,E,D,lap,dot,S,P,L,G1,G2,G3=setup(2); lam=L-2*P                        # gamma_B=e^lam|dw|^2 ; operators of gamma_B: Lap_B=e^-lam lap ; |.|^2=e^-lam dot ; R_B=-e^-lam lap(lam)
    # V=sin th, a=V dth, dth=V dS ; ln V: d lnV=K dS. everything multiplied by e^lam ; e^lam*2/Gam = 2exp(Lam-2phi-phi)=E
    lnV=lambda k:K*D(S,k); dv=[lnV(0),lnV(1)]; lapv=D(dv[0],0)+D(dv[1],1); dth2=V**2*dot(S,S); dpv=D(P,0)*dv[0]+D(P,1)*dv[1]; dvv=dv[0]**2+dv[1]**2
    lap_th=(D(V*D(S,0),0)+D(V*D(S,1),1)); e89=lap_th+V*dot(P,S); rep('(8.9) = V G1',red(e89-V*G1,V,K)==0)
    e85=lapv+dpv+dvv+dth2; rep('(8.5) = kappa G1',red(e85-K*G1,V,K)==0)
    e86=lap(P)+dot(P,P)+dpv+E-dth2; rep('(8.6) = G2',red(e86-G2,V,K)==0)
    RB=-lap(lam); e87=RB+R(1,2)*dot(P,P)+2*dpv-R(1,2)*dth2+E; rep('(8.7) = 2 G2 - G3',red(e87-(2*G2-G3),V,K)==0)
    d=lambda f:(D(f,0)-I*D(f,1))/2; dlv=(dv[0]-I*dv[1])/2; q2=d(dlv)+dlv**2-d(lam)*dlv+d(d(P))+d(P)**2-d(lam)*d(P)-R(1,2)*d(P)**2+R(3,2)*V**2*d(S)**2; dt=d(P)+dlv; ds=d(lam)+dlv; Q=2*d(dt)+dt**2-2*ds*dt+3*d(S)**2; rep('(2,0)-part of (8.8) = Q/(2 Omega)',red(q2-Q/2,V,K)==0)
def part_b():
    J,V,K,E,D,lap,dot,S,P,L,G1,G2,G3=setup(3); d=lambda f:(D(f,0)-I*D(f,1))/2; db=lambda f:(D(f,0)+I*D(f,1))/2; lam=L-2*P; dlv=K*d(S); dt=d(P)+dlv; ds=d(lam)+dlv; q=2*d(dt)+dt**2-2*ds*dt+3*d(S)**2; dbt=db(P)+K*db(S)
    e=db(q)+dbt*q                                                                 # = Omega^{-1} dbar(Omega q)
    # claim: e = A1 G1+A2 G2+A3 G3 + (derivatives): eliminate f_02, f_12, f_03 by G=0, D_x G=0, D_Y G=0
    ex=e; Gs=[G1,G2,G3]; nm=['S','P','L']; sol2={J(n,0,2):J(n,0,2)-g for n,g in zip(nm,Gs)}; sol3={}
    for n,g in zip(nm,Gs): gx,gy=D(g,0),D(g,1); sol3[J(n,1,2)]=J(n,1,2)-gx; sol3[J(n,0,3)]=J(n,0,3)-gy
    ex=ex.subs(sol3,simultaneous=True); ex=ex.subs({J(n,1,2):J(n,1,2)-D(g,0) for n,g in zip(nm,Gs)},simultaneous=True); ex=ex.subs(sol2,simultaneous=True); ex=sp.expand(ex).subs(sol2,simultaneous=True); ex=red(ex,V,K); rep('dbar(Omega q)=0 when G=0',ex==0)
    # value on the axis: y=1-Y, sigma=ln y+s0+s2 y^2, phi=p0+p2 y^2, Lam=l0+l1 y+l2 y^2, l0=2p0+2s0+2 ln2
    y,s0,s0x,s0xx,p0,p0x,p0xx,p2,s2,l1,l1x,l2,l2x,s2x,p2x=sp.symbols('y s0 s0x s0xx p0 p0x p0xx p2 s2 l1 l1x l2 l2x s2x p2x'); 
    # derivatives d_x, d_Y=-d_y
    sig={'x':s0x+s2x*y**2,'Y':-(1/y+2*s2*y),'xx':s0xx,'xY':-2*s2x*y,'YY':-1/y**2+2*s2}; ph={'x':p0x+p2x*y**2,'Y':-2*p2*y,'xx':p0xx,'xY':-2*p2x*y,'YY':2*p2}; la={'x':2*p0x+2*s0x+l1x*y+l2x*y**2,'Y':-(l1+2*l2*y)}
    A=sp.exp(s0)*(1+s2*y**2); q_=y*A; Kv=(1-q_**2)/(1+q_**2); Vv=2*q_/(1+q_**2); b1=lambda f:(f['x']-I*f['Y'])/2; b2=lambda f:(f['xx']-2*I*f['xY']-f['YY'])/4
    dS=b1(sig); ddS=b2(sig); dP=b1(ph); ddP=b2(ph); dL=b1(la); dlv=Kv*dS; ddlv=-Vv**2*dS**2+Kv*ddS; dt=dP+dlv; ddt=ddP+ddlv; ds=dL-2*dP+dlv; Q=sp.exp(p0)*Vv*(2*ddt+dt**2-2*ds*dt+3*dS**2); lim=sp.simplify(sp.limit(sp.together(sp.expand(Q)),y,0)); print('     value of Q on the axis:',lim); rep('Q|_axis = Gamma e^{s0} Lam_y = (1/2) Gamma theta_y Lam_y',sp.simplify(lim-sp.exp(p0)*sp.exp(s0)*l1)==0)
def part_c():
    J,V,K,E,D,lap,dot,S,P,L,G1,G2,G3=setup(2,('S','P','L','T','F','H')); C=Y*(3-Y**2)/2; y=1-Y; om=1-Y**2; T,F,H=J('T'),J('F'),J('H'); sp_=T-C*F; eps=sp.Symbol('eps')
    def lin(G):     # directional derivative of G in direction (T-C F, F, H)
        r=0
        for (n,i,j),v in list(J.v.items()):
            if n in 'SPL':
                c=sp.diff(G,v)
                if c!=0:
                    f={'S':sp_,'P':F,'L':H}[n]
                    for _ in range(i): f=D(f,0)
                    for _ in range(j): f=D(f,1)
                    r+=c*f
        return r+sp.diff(G,V)*V*K*sp_-sp.diff(G,K)*V**2*sp_+sp.diff(G,E)*E*(H-3*F)
    v=lambda f:(D(f,0),D(f,1)); add=lambda *a:tuple(sum(t[k] for t in a) for k in (0,1)); sc=lambda c,a:(c*a[0],c*a[1]); ip=lambda a,b:a[0]*b[0]+a[1]*b[1]; dP,dS,dC,eY=v(P),v(S),(0,sp.diff(C,Y)),(0,1); th2=V**2*dot(S,S); a0=V**2*dot(S,P)+2*K*th2
    BPT=add(sc(K,dP),sc(-2*V**2,dS)); B={'TT':add(dP,sc(2*K,dS),sc(C,BPT),sc(2/y,eY)),'PT':BPT,'TP':add(sc(-2,dC),sc(C,dP),sc(1-C*K,dS),sc(-C**2*K,dP),sc(2*C**2*V**2,dS)),'PP':add(sc(2,dP),sc(K,dS),sc(2*Y/om,eY),sc(-C,BPT)),'LT':sc(-3*V**2,dS),'LP':add(sc(3,dP),sc(3*C*V**2,dS))}
    c={'TT':-th2-C*a0,'TP':3*Y-ip(dC,add(dP,sc(2*K,dS)))+C*th2-C*ip(dC,BPT)+C**2*a0,'PT':-a0,'PP':-ip(dC,BPT)+C*a0,'LT':-3*K*th2,'LP':3*ip(dC,sc(V**2,dS))+3*C*K*th2}; de=H-3*F
    P1=lap(T)-2/y*D(T,1); P2=lap(F)-2*Y/om*D(F,1); rows=[P1+ip(B['TT'],v(T))+c['TT']*T+ip(B['TP'],v(F))+c['TP']*F+C*E*de, P2+ip(B['PT'],v(T))+c['PT']*T+ip(B['PP'],v(F))+c['PP']*F+E*de, lap(H)+ip(B['LT'],v(T))+c['LT']*T+ip(B['LP'],v(F))+c['LP']*F+E*de]
    for n,r,g in zip('123',rows,(lin(G1)+C*lin(G2),lin(G2),lin(G3))): rep('linearisation, row '+n,sp.simplify(red(sp.together(r-g).as_numer_denom()[0],V,K))==0)
def part_d():
    # algebra of the remainder: scalar products as independent symbols; A=grad sigma-bar, B=grad phi-bar, a=grad sigma', b=grad phi'
    AA,AB,Aa,Ab,Ba,Bb,aa,ab,bb,BB,k,kb,V,Vb,s=sp.symbols('AA AB Aa Ab Ba Bb aa ab bb BB k kb V Vb s')
    f1=lambda k_,V_,t:(AB+t*(Ab+Ba)+t*t*ab)+k_*(AA+2*t*Aa+t*t*aa)
    Q1=(AB+Ab+Ba+ab)+k*(AA+2*Aa+aa)-AB-kb*AA-(Ab+Ba+2*kb*Aa-Vb**2*AA*s); rep('remainder of G1',sp.expand(Q1-(ab+(k-kb+Vb**2*s)*AA+2*(k-kb)*Aa+k*aa))==0)
    br=V**2*(AA+2*Aa+aa)-Vb**2*AA-2*Vb**2*Aa-2*kb*Vb**2*AA*s; rep('bracket',sp.expand(br-((V**2-Vb**2-2*kb*Vb**2*s)*AA+2*(V**2-Vb**2)*Aa+V**2*aa))==0)
    Q2=(BB+2*Bb+bb)-BB-2*Bb+k*(AB+Ab+Ba+ab)-kb*AB-kb*(Ab+Ba)+Vb**2*s*AB; rep('remainder of |dphi|^2+kappa dsigma.dphi',sp.expand(Q2-(bb+(k-kb+Vb**2*s)*AB+(k-kb)*(Ab+Ba)+k*ab))==0)
    t=sp.Symbol('t',real=True); K=-sp.tanh(t); W=1/sp.cosh(t); rep("kappa'=-V^2, kappa''=-2 kappa V^2, (V^2)'=2 kappa V^2, (V^2)''=4kappa^2V^2-2V^4",all(sp.simplify(e.rewrite(sp.exp))==0 for e in (sp.diff(K,t)+W**2,sp.diff(K,t,2)+2*K*W**2,sp.diff(W**2,t)-2*K*W**2,sp.diff(W**2,t,2)-4*K**2*W**2+2*W**4)))
def part_e():
    a=sp.Symbol('a',positive=True); om=1-Y**2; y=1-Y; it=lambda f:sp.integrate(sp.integrate(sp.expand(sp.cancel(f)),(x,0,a)),(Y,0,1)); X=[1,x**2*(3*a-2*x),x**2*(a-x)**2]; dx=sp.diff
    # T(x,0)=0, T_Y(x,1)=0 ; phi_Y=0 at 0,1 ; Lam_Y(x,0)=0, Lam(x,1)=0 ; U(x,0)=U(x,1)=0
    sT=[Y*(2-Y),Y**2*(3-2*Y),Y*(1-Y)**2]; sP=[1,Y**2*(3-2*Y),Y**2*(1-Y)**2]; sL=[1-Y**2,1-Y**3,Y**2*(1-Y)]; sU=[Y*(1-Y),Y**2*(1-Y),Y*(1-Y)**2]; co=[1,R(-2,3),R(5,7)]; mk=lambda Z:sum(co[(i+j)%3]*(i+2*j+1)*X[i]*Z[j] for i in range(3) for j in range(3))
    T,P,L,U_=mk(sT),mk(sP),mk(sL),mk(sU); D2=lambda f:dx(f,x,2)**2+2*dx(f,x,Y)**2+dx(f,Y,2)**2; g2=lambda f:dx(f,x)**2+dx(f,Y)**2; ed=lambda f,Yv:sp.integrate(sp.expand(f.subs(Y,Yv)),(x,0,a))
    P1=lambda f:dx(f,x,2)+dx(f,Y,2)-2*dx(f,Y)/y; P2=lambda f:dx(f,x,2)+dx(f,Y,2)-2*Y*dx(f,Y)/om; P1s=lambda f:dx(f,x,2)+dx(f,Y,2)+2*dx(f,Y)/(1+Y)
    z=lambda e:sp.simplify(e)==0
    rep('S1 first',z(it(om*g2(T))+ed(T**2,1)+it(om*T*P1(T)))); rep('S1 second',z(it(om*P1(T)**2)-it(om*D2(T)+4*om*dx(T,Y)**2/y**2)-2*ed(dx(T,x)**2,1)-2*ed(dx(T,Y)**2,0)-2*it(dx(T,Y)**2)))
    rep('S2 first',z(it(om*g2(P))+it(om*P*P2(P)))); rep('S2 second',z(it(om*P2(P)**2)-it(om*D2(P)+2*(1+Y**2)*dx(P,Y)**2/om)))
    rep('S3 first',z(it(om*g2(L))+it(L**2)+it(om*L*(dx(L,x,2)+dx(L,Y,2))))); rep('S3 second',z(it(om*(dx(L,x,2)+dx(L,Y,2))**2)-it(om*D2(L))-2*it(dx(L,x)**2)))
    rep('adjoint: <P1 T,U>=<T,P1* U>',z(it(om*(P1(T)*U_-T*P1s(U_))))); rep('S1* first',z(it(om*g2(U_))+it(om*U_*P1s(U_))-0)); B=dx(U_,Y,2)+2*dx(U_,Y)/(1+Y); rep('S1*: <U_xx,B>=int om U_xY^2',z(it(om*dx(U_,x,2)*B)-it(om*dx(U_,x,Y)**2)))
    BP=dx(P,Y,2)-2*Y*dx(P,Y)/om; rep('S2: <P_xx,B>=int om P_xY^2',z(it(om*dx(P,x,2)*BP)-it(om*dx(P,x,Y)**2)))
    Jo=lambda u:-dx((1-x**2/a**2)*dx(u,x),x)-dx(om**2*dx(u,Y),Y)/om; rep('J on P_i P_j^(1,1)',all(z(Jo(sp.legendre(i,x/a)*dx(sp.legendre(j+1,Y),Y))-(R(i*(i+1))/a**2+j*(j+3))*sp.legendre(i,x/a)*dx(sp.legendre(j+1,Y),Y)) for i,j in ((0,0),(2,1),(4,3),(6,2),(2,5),(8,7))))
    u=sp.Function('u')(x,Y); al=1-x**2/a**2; ux,uy=dx(u,x),dx(u,Y); B1=dx(u,Y,2)-2*Y*uy/om; B2=dx(u,Y,2)+2*uy/(1+Y); rep('J u in terms of u_xx and B (S2)',z(sp.expand(Jo(u)-(-al*dx(u,x,2)-om*B1+2*x/a**2*ux+2*Y*uy)))); rep('J u in terms of u_xx and B* (S1*)',z(sp.expand(Jo(u)-(-al*dx(u,x,2)-om*B2+2*x/a**2*ux+2*(1+Y)*uy))))
def part_f():
    P=sp.legendre; ok=[True]*4
    for j in range(0,19):
        n=2*j
        if j: Nj=P(n+2,Y)-R((n+2)*(n+3),n*(n+1))*P(n,Y); ok[0]&=sp.expand(sp.diff(Nj,Y)+R(4*j+3,2*j*(2*j+1))*(1-Y**2)*sp.diff(P(2*j+1,Y),Y,2))==0; ok[2]&=sp.diff(Nj,Y).subs(Y,0)==0
        n=2*j+1; Tj=P(n+2,Y)-R((n+2)*(n+3),n*(n+1))*P(n,Y); ok[1]&=sp.expand(sp.diff(Tj,Y)+R(4*j+5,(2*j+1)*(2*j+2))*(1-Y**2)*sp.diff(P(2*j+2,Y),Y,2))==0; ok[2]&=Tj.subs(Y,0)==0; Dj=P(2*j+2,Y)-P(2*j,Y); ok[3]&=(Dj.subs(Y,1)==0 and sp.diff(Dj,Y).subs(Y,0)==0)
    rep("N_j'=-(4j+3)/(2j(2j+1)) (1-Y^2)P''_{2j+1}, j<=18",ok[0]); rep("T_j'=-(4j+5)/((2j+1)(2j+2)) (1-Y^2)P''_{2j+2}, j<=18",ok[1]); rep('N_j(0)=0 derivative, T_j(0)=0',ok[2]); rep("D_j(1)=0, D_j'(0)=0",ok[3])
    a=sp.Symbol('a',positive=True); h=1-(x**2-Y**2)/(2*a**2); f1=(x**2+1)*h.subs(Y,1); l=-R(1,2)*sp.log((x**2+Y**2)*h/f1); lap=sp.diff(l,x,2)+sp.diff(l,Y,2); hx,hY=-x/a**2,Y/a**2; f=lambda n:sp.diff(f1,x,n); rep('Laplacian of the explicit part of Lam',sp.simplify(lap-((hx**2+hY**2)/(2*h**2)+(f(2)/f1-(f(1)/f1)**2)/2))==0)
    rep('Neumann conditions of the explicit part: x=0, x=a, Y=0',all(sp.simplify(e)==0 for e in (sp.diff(l,x).subs(x,0),sp.diff(l,x).subs(x,a),sp.diff(l,Y).subs(Y,0)))); rep('explicit part vanishes at Y=1',sp.simplify(l.subs(Y,1))==0)
    r=sp.Symbol('rho',positive=True); al=sp.Symbol('alpha'); rep('ln tan(theta/2) for the explicit part: sigma0(0)=0, d_Y(sigma0-ln y)(1)=0',sp.log((1-Y)/(1+Y)).subs(Y,0)==0 and sp.simplify(sp.diff(-sp.log(1+Y)+Y/2,Y).subs(Y,1))==0)
if __name__=='__main__':
    t0=time.time()
    for k in (sys.argv[1:] or list('abcdef')): print('('+k+')'); globals()['part_'+k](); print('     [%.0fs]'%(time.time()-t0))
    print('ALL ZERO' if not bad else 'FAILED: '+str(bad)); sys.exit(1 if bad else 0)
