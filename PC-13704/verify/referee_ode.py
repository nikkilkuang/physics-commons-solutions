"""Independent test of Theorem 1 WITHOUT moving any contour.
The integrals I_k = int w^k/(w^3 (w-1)^2) mu(w) e^{G(w,u)} dw, k=0..4 (w=n/n_p, G=kappa F) obey a linear ODE dI/du=A(u) I that
follows from integration by parts alone.  Start values: quadrature on DHL's AdS contours at u=|u|.  The ODE is solved by Taylor
steps along u=|u|e^{-i phi}, phi:0->pi, and compared with quadrature on the contours claimed in Theorem 1 at u=-|u|.
Last lines: Theorem 1(b).  The path l->-iL is the mirror image n->-conj(n) (w->conj(w)) of l->iL with C_L and C_R exchanged, so Z(l->-iL) follows from the ODE
result for the other cycle; Z(l->iL)-Z(l->-iL) is compared with quadrature over a closed contour around n=0 (n_p outside; same branch of the measure near n=0).
Shares no code with lapse.py / pl.py.   usage: referee_ode.py |u| b K [bits] [nodes] [measure] [turn|loop]
With 'turn' (unit measure): Theorem 1(c).  The ODE is solved along the full circle phi:0->2 pi, back to AdS.  For |u|>4/3 the circle goes around u=0 and u=-4/3, and Z must
change by the integral over the closed contour around n=0 at u=+|u|, for C_L and for C_R.  For |u|<4/3 it goes around u=0 only, and Z must change by minus the integral around n_p.
With 'loop' (|u|<4/3): a closed path around u=-4/3 alone: half the circle to u=-|u|, once clockwise around -4/3 at distance 4/3-|u|, and back.  Z must change by the sum of both.
With [measure]=1 (Gaussian) 'turn', 'loop' and 'half' test DHL's real cycle (C_L+C_R)/2 for every |u|: a turn around u=0 adds the closed contour around n=0, whether or not u=-4/3 is inside;
a path around u=-4/3 alone changes nothing; 'half': Z(l->iL)-Z(l->-iL) is the closed contour around n=0, also for |u|<4/3."""
import sys, math, cmath
from flint import acb, arb, acb_mat, ctx
U,b,K=sys.argv[1:4]; ctx.prec=int(sys.argv[4]) if len(sys.argv)>4 else 360; NN=int(sys.argv[5]) if len(sys.argv)>5 else 80
Uf,bf,Kf=map(float,(U,b,K)); U,b,K=arb(U),arb(b),arb(K); kap=K*U/8; J=acb(0,1); PI=arb.pi()
GL=[arb.legendre_p_root(NN,k,weight=True) for k in range(NN)]
def mul(p,q):
    r=[acb(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): r[i+j]+=x*y
    return r
def add(p,q): m=max(len(p),len(q)); return [(p[i] if i<len(p) else acb(0))+(q[i] if i<len(q) else acb(0)) for i in range(m)]
def mono(k): return [acb(0)]*k+[acb(1)]
def data(u):
    c=2*PI*J/(u*b); e=J*b*kap
    N =[-e*b/(2*PI*J*c*c), 4*e/c, -6*e/c, -4*e*(u+1)*c, e*(3*u+4)*c]              # G=N(w)/(w^2(w-1))
    dN=[-2*e*b/(2*PI*J*c*c*u), 4*e/(c*u), -6*e/(c*u), 4*e*c/u, -4*e*c/u]          # dG/du at fixed w
    D=[(i+1)*N[i+1] for i in range(4)]
    return c,N,dN,add(mul(D,[acb(0),acb(-1),acb(1)]),[-x for x in mul(N,[acb(-2),acb(3)])])   # G'=Q/(w^3(w-1)^2)
def A(u,meas):
    c,N,dN,Q=data(u); cols=[mul(mono(k+2),[acb(-1),acb(1)]) for k in range(5)]    # basis forms over w^5(w-1)^3
    for i in range(4):                                                             # exact forms d( w^i/(w^2(w-1)) mu e^G )
        lin=[acb(2-i),acb(i-3)]
        if meas: lin=[lin[0]+1,lin[1]-acb(3)/2]                                    # mu=w^{-1}(w-1)^{-1/2}
        cols.append(add(mul(mono(i),Q),mul(mul(mono(i+2),[acb(-1),acb(1)]),lin)))
    M=acb_mat(9,9,[cols[j][i] if i<len(cols[j]) else acb(0) for i in range(9) for j in range(9)])
    R=[mul(mono(k),dN) for k in range(5)]
    X=M.solve(acb_mat(9,5,[R[j][i] if i<len(R[j]) else acb(0) for i in range(9) for j in range(5)]))
    return [[X[j,k].mid() for j in range(5)] for k in range(5)]                    # dI_k/du = sum_j A[k][j] I_j
def ode(cols,meas,frac,end=math.pi,pieces=None):
    """adaptive Taylor steps for several solutions at once.  Step <= frac*R, R = distance to the nearest singular point 0, -4/3 or
    u*=4pi^2/b^2 (apparent: the 9x9 system degenerates there), and |A|*step <= 110*frac.  Other solutions of the ODE grow by up to ~1e80
    relative to ours, so A must be known far better than the target accuracy: 64 Taylor coefficients from 128 samples on a circle of radius
    <= R/4 (truncation (step/R)^64 <= 1e-61, aliasing 4^-128).  With 22 coefficients the error was 2e-11 (frac .08) and 1e+6 (frac .07).
    pieces: arcs (centre, radius, start angle, signed angle, exact end point); default: the arc u=|u|e^{-i phi}, phi: 0 -> end."""
    if pieces: 
        n=T=0
        for pc in pieces: cols,m,t=arc_ode(cols,meas,frac,*pc); n+=m; T=max(T,t)
        return cols,n,T
    return arc_ode(cols,meas,frac,arb(0),U,arb(0),-end,-acb(U) if end<4 else acb(U))
def arc_ode(cols,meas,frac,cen,rad,th0,turn,uend):
    end=abs(turn); sg=1 if turn>0 else -1; radf=float(rad.mid()); at=lambda f: cen+rad*(J*(th0+sg*arb(f))).exp()
    phi=0.0; us=4*math.pi**2/bf**2; n=0; Tmax=0; S=128; H=S//2; w=[(2*PI*J*s/S).exp() for s in range(S)]
    DFT=acb_mat(H,S,[w[(-s*t)%S]/S for t in range(H) for s in range(S)])
    while phi<end-1e-14:
        u0=at(phi); uf=complex(float(u0.real.mid()),float(u0.imag.mid())); R=min(abs(uf),abs(uf+4/3),abs(uf-us))
        nA=max(sum(float(abs(y).mid()) for y in row) for row in A(u0,meas))            # row-sum norm: the step also keeps |A|*step <= 110*frac
        step=min(frac*R,110*frac/nA); nxt=min(end,phi+step/radf); u1=at(nxt) if nxt<end else uend
        rho=arb(min(R/4,3*step)); x=(u1-u0)/rho; As=[A(u0+rho*w[s],meas) for s in range(S)]
        Ac=(DFT*acb_mat(S,25,[As[s][k][j] for s in range(S) for k in range(5) for j in range(5)])).mid()             # row t: Taylor coefficient t of A
        blk=acb_mat(5,5*H,[rho*Ac[q,5*k+j]*x**(q+1) for k in range(5) for q in range(H) for j in range(5)]).mid()     # block row, step scaled to 1
        nc=len(cols); c=[acb_mat(5,nc,[cols[i][k] for k in range(5) for i in range(nc)])]; tot=c[0]; small=0; t=0; big=[max(float(abs(y).mid()) for y in I) for I in cols]
        zero=[[acb(0)]*nc]*5
        while small<8:
            rows=[]
            for q in range(H): rows+=c[t-q].tolist() if q<=t else zero
            c.append((blk*acb_mat(5*H,nc,[y for r in rows for y in r])/(t+1)).mid()); t+=1; tot=(tot+c[-1]).mid()
            m=[max(float(abs(c[-1][k,i]).mid()) for k in range(5)) for i in range(nc)]; big=[max(p,q) for p,q in zip(big,m)]
            small=small+1 if all(p<q*2.0**-(ctx.prec-60) for p,q in zip(m,big)) else 0
            if t>900: raise SystemExit('Taylor series did not converge')
        out=[[tot[k,i] for k in range(5)] for i in range(nc)]; Tmax=max(Tmax,t)
        cols=out; phi=nxt; n+=1
    return cols,n,Tmax
def contour(points,u,meas):
    c,N,_,_=data(acb(u)); out=[acb(0)]*5; ph=-J; top=-1e99                         # ph=(w-1)^(-1/2) at w=0: (-1)^(-1/2):=-i
    for a,z in zip(points[:-1],points[1:]):
        a=acb(a)/c; z=acb(z)/c
        for x,wt in GL:
            w=a+(z-a)*(1+x)/2; g=(N[0]+w*(N[1]+w*(N[2]+w*(N[3]+w*N[4]))))/(w*w*(w-1)); top=max(top,float(g.real.mid()))
            v=g.exp()*wt/2*(z-a)/(w**3*(w-1)**2)
            if meas: v*=ph*((w-1)/(a-1)).rsqrt()/w
            for k in range(5): out[k]+=v; v=v*w
        if meas: ph*=((z-1)/(a-1)).rsqrt()
    if meas==0: pass
    return [x.mid() for x in out],top
def refine(p,m): return [a+(z-a)*j/m for a,z in zip(p[:-1],p[1:]) for j in range(m)]+[p[-1]]
def arc(r,a0,a1,m): return [r*cmath.exp(1j*(a0+(a1-a0)*j/m)) for j in range(m+1)]
def start(h): return [0j]+[-1j*h*1.5**(-j) for j in range(14,-1,-1)]                # graded towards the essential singularity
npa=2*math.pi/(Uf*bf); kf=Kf*Uf/8; nats=ctx.prec*0.69; pi=math.pi
def tail(z0,up,coef): L=nats/(kf*bf*coef)+2; return [z0]+[z0+up*1j*L*2.0**(-j) for j in range(9,-1,-1)]
r=1/math.sqrt(1+Uf); q=max(r,1.6*npa)                                              # AdS: arc of radius r, then around n_p at distance
AdS={}
for name,sg in (('C_L',-1),('C_R',1)):
    p=start(r)+arc(r,-pi/2,-pi/2+sg*pi/2,8)[1:]+refine([sg*r+0j,sg*q+0.0j,sg*q+1.5j*q],8)[1:]; AdS[name]=p+tail(p[-1],1,3*Uf+4)[1:]
r=1/math.sqrt(Uf); h=min(.6*npa,.7*r)                                              # dS: |nu|=1
p=start(h)+refine([-1j*h,max(npa,.6*r)*.8-1j*h*.8,r+0j],8)[1:]
dS={'C_L':p+tail(r+0j,-1,3*Uf-4)[1:]}
p=p+arc(r,0,pi,16)[1:]; dS['C_R']=p+tail(-r+0j,-1,3*Uf-4)[1:]
mir=lambda P: [-complex(z).conjugate() for z in P]; q0=start(h)+refine([-1j*h,max(npa,.6*r)*.8-1j*h*.8,r+0j],8)[1:]; loop=q0+arc(r,0,pi,16)[1:]+mir(q0)[::-1][1:]   # once counter-clockwise around n=0
nrm=lambda v: max(float(abs(x).mid()) if float(abs(x).mid())>0 else 0.0 for x in v)
def reldiff(x,y): s=max((abs(t) for t in y),key=lambda t: float(t.log().mid())); return max(float((abs(p-q)/s).mid()) for p,q in zip(x,y))
print(f"|u|={Uf} b={bf} K={Kf} ({ctx.prec} bits, {NN} nodes per piece)")
if len(sys.argv)>7 and sys.argv[6]=='1':
    I0=[contour(AdS[n],U,1)[0] for n in ('C_L','C_R')]; mirrored=lambda v: [-x.conjugate() for x in v]; mean=lambda p,q: [(x+y)/2 for x,y in zip(p,q)]; Z0=mean(*I0); what=sys.argv[7]
    print(f"  starting values of the two cycles are mirror images to {reldiff(mirrored(I0[0]),I0[1]):.1e}")
    if what=='half':
        E,n,_=ode(I0,1,.10); LO,top=contour(loop,-U,1); Z=mean(*E); res=reldiff([p-q for p,q in zip(Z,mirrored(Z))],LO); alone=[reldiff([p-q for p,q in zip(E[i],mirrored(E[1-i]))],LO) for i in (0,1)]
        print(f"  half Gauss real cycle: |Z(l->iL)-Z(l->-iL) - closed contour around n=0| = {res:.1e}   (C_L alone {alone[0]:.1e}, C_R alone {alone[1]:.1e}; steps {n}; max exponent {top:.1f})"); sys.exit()
    hA=min(.6*npa,.5); rA=.8*npa; PA=start(hA)+refine([-1j*hA,rA*cmath.exp(-.3j*pi)],6)[1:]+arc(rA,-.3*pi,pi/2,20)[1:]; LO,top=contour(PA+mir(PA)[::-1][1:],U,1)
    if what=='loop': assert Uf<4/3; d=arb(4)/3-U; E,n,_=ode(I0,1,.10,pieces=[(arb(0),U,arb(0),-pi,-acb(U)),(-arb(4)/3,d,arb(0),-2*pi,-acb(U)),(arb(0),U,-PI,pi,acb(U))])
    else: E,n,_=ode(I0,1,.10,2*math.pi)
    dz=[p-q for p,q in zip(mean(*E),Z0)]
    if what=='turn': print(f"  turn Gauss real cycle: |Z after one full turn - Z - closed contour around n=0| = {reldiff(dz,LO):.1e}   (steps {n}; max exponent on the closed contour {top:.1f})")
    else: print(f"  loop around -4/3 Gauss real cycle: |Z after the closed path - Z| / |closed contour around n=0| = {max(float(abs(x).mid()) for x in dz)/max(float(abs(x).mid()) for x in LO):.1e}, C_L alone {reldiff([p-q for p,q in zip(E[0],I0[0])],[0*x+y for x,y in zip(LO,LO)]):.1e}   (steps {n})")
    sys.exit()
if len(sys.argv)>7:
    I0={n:contour(AdS[n],U,0)[0] for n in AdS}; hA=min(.6*npa,.5); rA=.8*npa; PA=start(hA)+refine([-1j*hA,rA*cmath.exp(-.3j*pi)],6)[1:]+arc(rA,-.3*pi,pi/2,20)[1:]; LA=PA+mir(PA)[::-1][1:]
    small=Uf<4/3; LP=[1j*npa+.6*npa*cmath.exp(1j*(2*pi*j/48-pi/2)) for j in range(48)]; LP.append(LP[0]); lo,top=contour(LA,U,0)                       # LP: counter-clockwise around n_p
    if small: lp,tp=contour(LP,U,0); top=max(top,tp)
    if sys.argv[7]=='loop':
        assert small; d=arb(4)/3-U; path=[(arb(0),U,arb(0),-pi,-acb(U)),(-arb(4)/3,d,arb(0),-2*pi,-acb(U)),(arb(0),U,-PI,pi,acb(U))]; E,n,_=ode([I0['C_L'],I0['C_R']],0,.10,pieces=path)
        lo=[x+y for x,y in zip(lo,lp)]; what='closed contours around n=0 and n_p'; name0='loop around -4/3'
    else: lo=[-x for x in lp] if small else lo; what='minus the closed contour around n_p' if small else 'closed contour around n=0'; name0='turn'; E,n,_=ode([I0['C_L'],I0['C_R']],0,.10,2*math.pi)
    for i,name in enumerate(('C_L','C_R')): print(f"  {name0} {name}: |Z after {'the closed path' if name0!='turn' else 'one full turn'} - Z - {what}| = {reldiff([p-q for p,q in zip(E[i],I0[name])],lo):.1e}   (steps {n}; max exponent on the closed contour {top:.1f})",flush=True)
    sys.exit()
fracs=(0.07,0.10); measures=[int(sys.argv[6])] if len(sys.argv)>6 else [0,1]
for meas in measures:
    G={n:contour(dS[n],-U,meas) for n in dS}; I0={n:contour(AdS[n],U,meas) for n in AdS}
    E=[ode([I0['C_L'][0],I0['C_R'][0]],meas,f) for f in fracs]
    for i,(name,oth) in enumerate((('C_L','C_R'),('C_R','C_L'))):
        print(f"  measure {'exact' if meas else 'unit '} {name}: |ODE - claimed class| = {reldiff(E[0][0][i],G[name][0]):.1e}  against the other class: {reldiff(E[0][0][i],G[oth][0]):.1e}  two step sizes agree to {reldiff(E[1][0][i],E[0][0][i]):.1e}  (steps {E[0][1]},{E[1][1]}; terms <= {max(E[0][2],E[1][2])}; max exponent AdS {I0[name][1]:.1f}, dS {G[name][1]:.1f})",flush=True)
    LO=contour(loop,-U,meas)[0]; mirrored=lambda v: [(-x.conjugate() if meas else x.conjugate()) for x in v]                    # the root (w-1)^(-1/2) is -i at w=0: conjugation changes its sign
    for i,name in enumerate(('C_L','C_R')):
        print(f"  measure {'exact' if meas else 'unit '} {name}: starting values of the two cycles are mirror images to {reldiff(mirrored(I0[name][0]),I0['C_R' if i==0 else 'C_L'][0]):.1e}; |Z(l->iL)-Z(l->-iL) - closed contour around n=0| = {reldiff([p-q for p,q in zip(E[0][0][i],mirrored(E[0][0][1-i]))],LO):.1e}",flush=True)
