"""Independent test of Case D of Proposition 5.1 (gradient bound), written by an independent reviewer.
D(w) at an interior maximum point of w = log N + Theta(L) is evaluated from its definition on random Taylor jets that satisfy
the equations (S1) = (3.5) and (S2) of the coupled system and the condition dw=0; none of the formulas (5.3)-(5.12) is used.
110 digits are necessary: with 50 digits rounding errors dominate for S=1e10.
Printed for each S: the smallest value of (D(w) - lower bound)/(1+|L2|+k|L1|+(L2^2+k L1^2)/S), which must be bounded below
independently of S, the smallest value of D(w)/S (asymptotic lower bound: Theta' kappa/N >= 0.0198), and the number of jets with D(w)<=0 (must be 0 for large S).
usage: python3 indep_gradient_jets.py [seed] [number of jets for each S]"""
import mpmath as mp, random, sys, time
mp.mp.dps=110; M_=mp.mpf; ORD=3; IDX=[(i,j) for i in range(ORD+1) for j in range(ORD+1-i)]
class J:
    __slots__=('c',)
    def __init__(s,c=None): s.c=c if c is not None else {}
    @staticmethod
    def k(v): return J({(0,0):M_(v)})
    def __add__(a,b):
        b=b if isinstance(b,J) else J.k(b); r=dict(a.c)
        for k,v in b.c.items(): r[k]=r.get(k,0)+v
        return J(r)
    __radd__=__add__
    def __neg__(a): return J({k:-v for k,v in a.c.items()})
    def __sub__(a,b): return a+(-b if isinstance(b,J) else J.k(-M_(b)))
    def __rsub__(a,b): return (-a)+b
    def __mul__(a,b):
        if not isinstance(b,J): b=M_(b); return J({k:v*b for k,v in a.c.items()})
        r={}
        for (i,j),v in a.c.items():
            for (k,l),w in b.c.items():
                if i+j+k+l<=ORD: r[(i+k,j+l)]=r.get((i+k,j+l),0)+v*w
        return J(r)
    __rmul__=__mul__
    def comp(a,ds):                         # ds = [F(a0),F'(a0),F''/2,F'''/6]
        u=J({k:v for k,v in a.c.items() if k!=(0,0)}); r=J.k(ds[0]); p=J.k(1)
        for d in ds[1:]: p=p*u; r=r+p*d
        return r
    def v(a): return a.c.get((0,0),M_(0))
    def inv(a): x=a.v(); return a.comp([1/x,-1/x**2,1/x**3,-1/x**4])
    def log(a): x=a.v(); return a.comp([mp.log(x),1/x,-1/(2*x**2),1/(3*x**3)])
    def exp(a): e=mp.exp(a.v()); return a.comp([e,e,e/2,e/6])
    def sqrt(a): return (a.log()*M_('0.5')).exp()
    def __truediv__(a,b): return a*b.inv() if isinstance(b,J) else a*(1/M_(b))
    def dx(a): return J({(i-1,j):i*v for (i,j),v in a.c.items() if i>0})
    def dy(a): return J({(i,j-1):j*v for (i,j),v in a.c.items() if j>0})
def rj(rng,deg,sc=1): return J({k:M_(rng.gauss(0,1))*sc for k in IDX if sum(k)<=deg})
def sample(rng,S,L1,L2,ga,de,MM,ka,scale=1):
    c=1+M_(1)/ga; sg=rj(rng,3,scale*M_('.5')); be=rj(rng,3,scale*M_('.5')); lam=rj(rng,2,scale); K=[rj(rng,2,scale) for _ in range(3)]
    g=M_(rng.uniform(.2,1)); h2=M_(rng.uniform(0,1))*(ga-1); G0=1+M_(10**rng.uniform(-2,3)); 
    if rng.random()<.5: vp=M_(1);v0=max(G0-1-M_('.5'),0); v0=v0 if G0>=2 else (G0-1)*M_(rng.uniform(.3,1)); vpp=M_(0)
    else: vp=M_(rng.uniform(.05,1)); v0=(G0-1)*M_(rng.uniform(.2,1))*vp; vpp=M_(rng.uniform(0,1))
    if vp*G0/(1+v0)>2: v0=vp*G0/2-1+M_('1e-3')
    es=mp.exp(-sg.v())
    def coup(rb):                           # p=log N as jet
        s=(rb/rb.v())*((be-be.v()).exp()).inv()-1        # Y=Y0(1+s)
        lG=(1+s*(ga*g)+s*s*(ga*g*h2/2)).log()-(lam-lam.v())*ga; G=lG.exp()*G0; t=G-G0
        return (1+v0+t*vp+t*t*(vpp/2)).log()/ga+mp.log(de)
    p0=mp.log(1+v0)/ga+mp.log(de); N=mp.exp(p0)
    Th=lambda L:((1+(L*2).exp()*((c+1)/(2*c))).log())*((c-1)/(c+1)/2)
    Tp=(c-1)*S**2/(2*c+(c+1)*S**2)
    rb0=M_(rng.uniform(.5,2)); w=vp*G0/(1+v0)
    # p_i=-Th' L_i => rho_i ; coordinate derivatives = frame derivatives / es
    pi=[-Tp*L1/es,-Tp*L2/es]; bi=[be.c[(1,0)],be.c[(0,1)]]; li=[lam.c[(1,0)],lam.c[(0,1)]]
    ri=[rb0*(bi[i]+(pi[i]/w+li[i])/g) for i in (0,1)]
    f1=S/(N*es); lg=[L1/es-pi[0],L2/es-pi[1]]; sx,sy=sg.c[(1,0)],sg.c[(0,1)]
    F={(0,0):M_(rng.uniform(0,2)),(1,0):f1,(2,0):f1*(lg[0]+sx)/2,(1,1):f1*(lg[1]+sy),(2,1):M_(rng.gauss(0,1)),(0,3):M_(rng.gauss(0,1)),(1,2):M_(rng.gauss(0,1))*(1+S)}
    R={(0,0):rb0,(1,0):ri[0],(0,1):ri[1],(1,1):M_(rng.gauss(0,1)),(0,2):M_(rng.gauss(0,1))}
    e2=(sg*(-2)).exp(); 
    def fields(F,R):
        f=J(F); rb=J(R); p=coup(rb); N_=p.exp(); fx,fy=f.dx(),f.dy(); g2=e2*(fx*fx+fy*fy); S2=N_*N_*g2; CS=(1+S2).sqrt(); return f,rb,p,N_,fx,fy,g2,S2,CS
    def E35(F,R):                           # residual of (3.5), jet valid to first order
        f,rb,p,N_,fx,fy,g2,S2,CS=fields(F,R); omk=S2*(S2+c).inv(); k=1-omk; sx_,sy_=sg.dx(),sg.dy()
        hxx=fx.dx()-sx_*fx+sy_*fy; hyy=fy.dy()+sx_*fx-sy_*fy; hxy=fx.dy()-sy_*fx-sx_*fy
        q11=e2*e2*(hxx*fx*fx+2*(hxy*fx*fy)+hyy*fy*fy)/g2; K11=e2*e2*(K[0]*fx*fx+2*(K[1]*fx*fy)+K[2]*fy*fy)/g2
        dot=lambda a:e2*(a.dx()*fx+a.dy()*fy)
        return e2*(hxx+hyy)-omk*q11+dot(be)+2*(k*dot(p))-CS/N_*(f*ka-omk*K11)
    def ES2(F,R):                           # div_q(C_S grad rho - N^2/C_S <df,drho> grad f), value
        f,rb,p,N_,fx,fy,g2,S2,CS=fields(F,R); d=e2*(fx*rb.dx()+fy*rb.dy())*N_*N_/CS
        return ((CS*rb.dx()-d*fx).dx()+(CS*rb.dy()-d*fy).dy()).v()
    def lin(D,key,fun):
        a,b=dict(D),dict(D); a[key]=M_(0); b[key]=M_(1); r0,r1=fun(a),fun(b); D[key]=-r0/(r1-r0)
    F[(3,0)]=M_(0); R[(2,0)]=M_(0)
    lin(F,(0,2),lambda D:E35(D,R).v()); lin(R,(2,0),lambda D:ES2(F,D)); lin(F,(3,0),lambda D:E35(D,R).c.get((1,0),M_(0)))
    f,rb,p,N_,fx,fy,g2,S2,CS=fields(F,R); L=S2.log()/2; W=p+Th(L); k=c/(c+S**2)
    chk=max(abs(W.c[(1,0)]),abs(W.c[(0,1)]))/(1+abs(L1)+abs(L2)),abs(E35(F,R).v()),abs(L.c[(1,0)]*es-L1)+abs(L.c[(0,1)]*es-L2)
    Dw=es**2*(k*2*W.c[(2,0)]+2*W.c[(0,2)]); t2=S**2/(1+S**2); C=mp.sqrt(1+S**2)
    LB=Tp*(1+Tp)*(1-ga*Tp)*L2**2+Tp*(1-Tp)*(2*(1-k)-t2-ga*Tp)*k*L1**2+Tp*ka*C/N
    return Dw,LB,k,N,chk
if __name__=='__main__':
    seed=int(sys.argv[1]) if len(sys.argv)>1 else 1; n=int(sys.argv[2]) if len(sys.argv)>2 else 40
    rng=random.Random(seed); ga,de,MM,ka=M_(4),M_('.5'),M_(2),M_('.5'); B={}; mc=0
    for e in (4,5,6,8,10):
        for _ in range(n):
            S=M_(10)**e; sL=lambda:M_(rng.choice([-1,1])*10**rng.uniform(-1,1+e)); z=rng.random()
            L1=sL(); L2=sL()/(S if rng.random()<.5 else 1)**M_('.5')
            if z<.2: L1=M_(rng.gauss(0,1)); L2=M_(rng.gauss(0,1))
            Dw,LB,k,N,ck=sample(rng,S,L1,L2,ga,de,MM,ka); mc=max(mc,*ck)
            q=L2**2+k*L1**2; lin_=1+abs(L2)+k*abs(L1); b=B.setdefault(e,[0,mp.inf,mp.inf,0]); b[0]+=1
            b[1]=min(b[1],(Dw-LB)/(lin_+q/S)); b[2]=min(b[2],Dw/S); b[3]+=Dw<=0
    print('seed',seed,'gamma',mp.nstr(ga,3),'largest residual of the constraints %.1e'%mc)
    for e in sorted(B): b=B[e]; print('  S=1e%d: %d jets; normalised deficit >= %.2f ; min D(w)/S = %.4f ; cases D(w)<=0: %d'%(e,b[0],b[1],b[2],b[3]))
