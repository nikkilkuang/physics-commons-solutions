"""Rigorous part of the proof of Theorem 3 (Section 10 of solution.md).  Ball arithmetic: Arb via python-flint.  All bounds printed as <= are rigorous upper bounds.
usage:  proof_one_u1.py 1 n [jobs]   big-grid part: residual of the approximate solution, sup norms, remainders  (writes data/part1_n<n>.json); the nodes x_i are distributed over `jobs` processes
        proof_one_u1.py 2 n [jobs]   finite block: approximate inverse and operator norms                        (writes data/part2_n<n>.json); `jobs` = number of FLINT threads
        proof_one_u1.py 3 n          combination: contraction, mu=0, volume.          Parts 1 and 2 are independent and can run at the same time.
Input data/ubar_n<n>.json: double-precision numbers, used as exact dyadic rationals.  Truncation parameters N (finite block) and m: see PAR.
Unknown (t,s,r):  G1=Dh t-<dl,dt>+|dt|^2+2e^{s-t}-2e^{s-2t}cosh3r,   G3=Dh s-<dl,ds>-R-|dt|^2/2+3/2|dr|^2-2e^{s-t}+4e^{s-2t}cosh3r+mu,
                  G2=Dh r-<dl,dr>+<dt,dr>+2e^{s-2t}sinh3r,   l=ln L, L=p y+q x, (p,q)=(n,1)."""
import sys,json,time,math,os,io,hashlib
import numpy as np
from multiprocessing import get_context
from concurrent.futures import ProcessPoolExecutor
from flint import arb,arb_mat,fmpq,fmpz,ctx
PREC,RPREC=128,700; ctx.prec=PREC; T0=time.time(); A0,A1=arb(0),arb(1); pi=arb.pi(); HERE=os.path.dirname(os.path.abspath(__file__))
PAR={2:(150,22),3:(80,18),4:(70,17),**{n:(90,17) for n in range(9,17)}}                 # n: (N, m); default (60,17)
def log(*a): print('[%5.1fs]'%(time.time()-T0),*a); sys.stdout.flush()
def need(c,msg):                                     # every condition the proof depends on goes through this function (not `assert`, which python -O removes)
    if c is not True: raise ArithmeticError('CHECK FAILED: '+msg)
def fin(a): need(a.is_finite(),'non-finite ball'); return a      # NaN or infinite balls stop the program
def up(a): return arb(fin(a).upper())                # exact upper end point
def rt(a): a=up(a); return up(a.sqrt()) if a>0 else A0           # upper bound of sqrt of a nonnegative number enclosed by a
def amax(vals):
    m=fin(vals[0]).upper()
    for v in vals:
        w=fin(v).upper()
        if w>m: m=w
    return arb(m)
sq2=lambda a: a*a                                    # (python-flint: arb(0,r)**2 is nan, the product is correct)
hx=lambda b: hashlib.sha256(b).hexdigest(); rd=lambda path: open(path,'rb').read(); PROG=hx(rd(os.path.abspath(__file__))); UB={}      # SHA-256 of this file, taken when the program starts, and of the data file, taken from the bytes that are parsed
def hashes(n):                                       # called when a part writes its result: program and data must still be those of the start
    need(hx(rd(os.path.abspath(__file__)))==PROG and hx(rd(HERE+'/data/ubar_n%d.json'%n))==UB[n],'program or data file changed during the run'); return dict(program_sha256=PROG,ubar_sha256=UB[n])
F=lambda h: arb(float.fromhex(h)); fr=lambda j_:{int(j):[F(h) for h in v] for j,v in j_.items()}
ser=lambda a:[[str(x) for x in arb(fin(a).lower()).man_exp()],[str(x) for x in arb(a.upper()).man_exp()]]            # exact end points
def des(v): lo,hi=[arb(fmpz(int(m)))*arb(2)**int(e) for m,e in v]; return lo.union(hi)
def gauss(n,I):                                      # increasing Gauss-Legendre nodes x_i of [0,1] and weights of dx, i in I
    ctx.prec=RPREC; xs,ws=[],[]
    for i in I: t,w=arb.legendre_p_root(n,n-1-i,weight=True); xs.append((1+t)/2); ws.append(w/2)
    ctx.prec=PREC; return xs,ws
class Geo:
    def __init__(G,p,q,K): G.p,G.q,G.K,G.PQ=p,q,K,p+q; need(p>q>=1 and math.gcd(p,q)==1 and K%2==0,'p,q,K')
    def lm(G,j,Kk): return (Kk-j*G.PQ)//2
    def mu(G,j,k): return k*(k+2)-j*j*(G.p-G.q)**2                       # Dh e_{jl} = -mu e_{jl}
    def nrm(G,j,l): return arb((j*G.PQ+2*l+1)*(2 if j else 1)).sqrt()       # e_{jl}=nrm*d_{jl}(x)cos(j th) is orthonormal
    def poly1L(G):
        """constants eL,eLp of Lemma 10.4: p_d = Chebyshev partial sum (degree d=(K-2)/2) of 1/L; |1/L-p_d|<=eL, |(1/L)'-p_d'|<=eLp on [0,1]"""
        p,q,d=G.p,G.q,(G.K-2)//2; nu=arb(p-q)/(p+q); s=(1-nu*nu).sqrt(); r=(1-s)/nu; Lc=arb(p+q)/2
        return up(2/(Lc*s)*r**(d+1)/(1-r)),up(4/(Lc*s)*(d+1)**2*r**(d+1)*(1+r)/(1-r)**3)
class Grid:
    """tensor grid: Gauss-Legendre nodes x_i, i in I (a part of the Nx nodes), midpoints in th in (0,pi/2).  Lists over x are indexed by the position in I"""
    def __init__(g,G,Nx,Nt,Kk,I=None):
        I=range(Nx) if I is None else I; g.G,g.Nx,g.Nt=G,len(I),Nt; g.x,g.w=gauss(Nx,I); g.tab=g.tables(Kk); ths=[pi*(2*s+1)/(4*Nt) for s in range(Nt)]; jm=Kk//G.PQ
        g.C=arb_mat([[(j*t).cos() for t in ths] for j in range(jm+1)]); g.S=arb_mat([[(j*t).sin() for t in ths] for j in range(jm+1)])
        g.L=[G.p*(1-x)+G.q*x for x in g.x]; g.rxy=[(x*(1-x)).sqrt() for x in g.x]; eL,eLp=G.poly1L(); g.eL,g.eLp=eL,eLp; p,q=G.p,G.q; bL,bD=arb(0,eL),arb(0,4*(p-q)*(eL+eLp/4))
        inv=[1/L+bL for L in g.L]                    # balls containing p_d(x_i)
        g.lx=[2*g.rxy[i]*(q-p)*inv[i] for i in range(g.Nx)]; g.Dl=[-4*(p-q)*(p*sq2(1-x)-q*x*x)/sq2(g.L[i])+bD for i,x in enumerate(g.x)]; g.R=[16*p*q*v*v-4*(p+q)*v for v in inv]
    def tables(g,Kk):
        """D_j[i,l]=d_{jl}(x_i), X_j[i,l]=2 sqrt(xy) d'_{jl}(x_i);  d_{jl}=sqrt(C) x^{b/2} y^{a/2} P_l^{(a,b)}(2x-1), a=jq, b=jp, C=(l+a+b)! l!/((l+a)!(l+b)!)"""
        G=g.G; ctx.prec=RPREC; X=g.x; sx=[x.sqrt() for x in X]; sy=[(1-x).sqrt() for x in X]; out={}; fac=fmpz.fac_ui
        for j in range(Kk//G.PQ+1):
            a,b=j*G.q,j*G.p; ab=a+b; Lm=G.lm(j,Kk); nm=[(arb(fac(l+ab)*fac(l))/arb(fac(l+a)*fac(l+b))).sqrt() for l in range(Lm+1)]
            rec=[(2*l*(l+ab)*(2*l+ab-2),(2*l+ab-1)*(2*l+ab)*(2*l+ab-2),(2*l+ab-1)*(a*a-b*b),2*(l+a-1)*(l+b-1)*(2*l+ab)) for l in range(2,Lm+1)]; rows,rowsX=[],[]
            for i,x in enumerate(X):
                t=2*x-1; y=1-x; pre=(sx[i]**b)*(sy[i]**a); P=[A1]
                if Lm>=1: P.append(arb(a+1)+(ab+2)*(t-1)/2)
                for (den,c1,c0,c2) in rec: P.append(((c1*t+c0)*P[-1]-c2*P[-2])/den)
                s=1/(sx[i]*sy[i]); h=(b*y-a*x)*s; d=[pre*nm[l]*P[l] for l in range(Lm+1)]; rows.append(d); ps=pre*s
                rowsX.append([h*d[l]+(ps*nm[l]*(l*(a-b-(2*l+ab)*t)*P[l]+2*(l+a)*(l+b)*P[l-1])/(2*l+ab) if l else 0) for l in range(Lm+1)])   # (1-t^2)P_l' formula
            ctx.prec=PREC; out[j]=(arb_mat([[+v for v in r] for r in rows]),arb_mat([[+v for v in r] for r in rowsX])); ctx.prec=RPREC
        ctx.prec=PREC; g.x=[+x for x in g.x]; g.w=[+w for w in g.w]; return out
    def field(g,c,kind):
        """values on the grid of f=sum c_jl d_jl cos(j th): kind 0: f, 1: 2sqrt(xy) f_x, 2: (L/sqrt(xy)) f_th, 3: Dh f"""
        G=g.G; jm=g.C.nrows()-1; cc=[]
        for j in range(jm+1):
            if j in c and len(c[j]):
                v=c[j] if kind!=3 else [-G.mu(j,j*G.PQ+2*l)*a for l,a in enumerate(c[j])]; T=g.tab[j][1 if kind==1 else 0]; need(T.ncols()>=len(v),'level'); v=v+[A0]*(T.ncols()-len(v))
                cc.append((T*arb_mat([[a] for a in v])).entries())
            else: cc.append([A0]*g.Nx)
        if kind==2: return (arb_mat([[-j*cc[j][i]*(g.L[i]/g.rxy[i]) for j in range(jm+1)] for i in range(g.Nx)])*g.S).tolist()
        return (arb_mat([[cc[j][i] for j in range(jm+1)] for i in range(g.Nx)])*g.C).tolist()
    def Q(g,rows): return sum((g.w[i]*sum(r,A0) for i,r in enumerate(rows)),A0)/g.Nt          # part of the quadrature sum that belongs to the nodes i in I
    def proj(g,f,par,Kk):
        """(part of) Q(f e_{jl}), j=par mod 2, level<=Kk"""
        G=g.G; H=arb_mat([[a*g.w[i]/g.Nt for a in r] for i,r in enumerate(f)])*g.C.transpose()
        return {j:[a*G.nrm(j,l) for l,a in enumerate((g.tab[j][0].transpose()*arb_mat([[H[i,j]] for i in range(g.Nx)])).entries()[:G.lm(j,Kk)+1])] for j in range(par,Kk//G.PQ+1,2)}
def load(n):
    """approximate solution; checks p=n, q=1, finiteness, level<=K, and the parity in j (t,s,EA,EC even, r,ES odd)"""
    raw=rd(HERE+'/data/ubar_n%d.json'%n); need(UB.setdefault(n,hx(raw))==hx(raw),'data file changed during the run'); dat=json.loads(raw); need(dat['p']==n and dat['q']==1,'p=n, q=1'); G=Geo(dat['p'],dat['q'],dat['K']); N,m=PAR.get(n,(60,17)); cf={nm:fr(dat[nm]) for nm in ('t','s','r','EA','EC','ES')}
    for nm,c in cf.items():
        for j,v in c.items():
            need(0<=j<=G.K//G.PQ and len(v)<=G.lm(j,G.K)+1,'level of '+nm); need(all(a.is_finite() for a in v),'finite data')
            need(j%2==(1 if nm in ('r','ES') else 0) or all(bool(a==0) for a in v),'parity of '+nm)
    return G,N,m,cf
# ================================================================== PART 1
def grid1(G,m): return (m*G.K)//2+1,(2*m*G.K)//G.PQ//4+1                                  # exact for level 2mK (Lemma 10.3)
def fields0(g,cf): return [g.field(cf[c],0) for c in 'tsr']
def exponents(t,s,r):
    X_,T_=range(len(t)),range(len(t[0])); return [[s[i][k]-t[i][k] for k in T_] for i in X_],[[s[i][k]-2*t[i][k]+3*r[i][k] for k in T_] for i in X_],[[s[i][k]-2*t[i][k]-3*r[i][k] for k in T_] for i in X_]
def range1(a):
    """smallest and largest midpoint of s-t, s-2t+-3r, s, t at some of the nodes (only used to choose the centers c; any choice is valid)"""
    ctx.threads=1; n,I=a; G,N,m,cf=load(n); Nx,Nt=grid1(G,m); g=Grid(G,Nx,Nt//8+1,G.K,I); t,s,r=fields0(g,cf); PA,PP,PM=exponents(t,s,r); rg=lambda *P:(lambda v:(min(v),max(v)))([float(a.mid()) for M in P for row in M for a in row])
    return [rg(PA),rg(PP,PM),rg(s),rg(t)]
def chunk1(a):
    """contribution of the nodes x_i, i in I: maxima over the nodes ('mx', upper bounds), quadrature sums ('q'), projections ('bv')"""
    ctx.threads=1; n,I,cen=a; cA,cB,cs,ct=[arb(float.fromhex(c)) for c in cen]; G,N,m,cf=load(n); p,q,K=G.p,G.q,G.K; Nx,Nt=grid1(G,m); g=Grid(G,Nx,Nt,K,I); X_=range(g.Nx); T_=range(Nt)
    t,s,r=fields0(g,cf); tx,sx,rx=[g.field(cf[c],1) for c in 'tsr']; ty,ry=[g.field(cf[c],2) for c in 'tr']; Dt,Ds,Dr=[g.field(cf[c],3) for c in 'tsr']; dev=lambda c,*P: amax([abs(a-c) for M in P for row in M for a in row])
    PA,PP,PM=exponents(t,s,r); mx=dict(BA=dev(cA,PA),BB=dev(cB,PP,PM),Bs=dev(cs,s),Bt=dev(ct,t))
    EA=[[a.exp() for a in row] for row in PA]; EC,ES=[],[]
    for i in X_:
        e1=[a.exp() for a in PP[i]]; e2=[a.exp() for a in PM[i]]; EC.append([(a+b)/2 for a,b in zip(e1,e2)]); ES.append([(a-b)/2 for a,b in zip(e1,e2)])
    G1,G2,G3,sq=[],[],[],[]; h,th=arb(0.5),arb(1.5)
    for i in X_:
        a1,a2,a3=[],[],[]; l,R=g.lx[i],g.R[i]
        for k in T_:
            X,Y,U,W=tx[i][k],ty[i][k],rx[i][k],ry[i][k]; tt=X*X+Y*Y; ea,ec=2*EA[i][k],2*EC[i][k]
            a1.append(Dt[i][k]-l*X+tt+ea-ec); a3.append(Ds[i][k]-l*sx[i][k]-R-h*tt+th*(U*U+W*W)-ea+2*ec); a2.append(Dr[i][k]-l*U+X*U+Y*W+2*ES[i][k])
        G1.append(a1);G3.append(a3);G2.append(a2); sq.append([x*x+y*y+z*z for x,y,z in zip(a1,a2,a3)])
    bv=[g.proj(G1,0,N),g.proj(G3,0,N),g.proj(G2,1,N)]; fA,fC,fS=[g.field(cf[c],0) for c in ('EA','EC','ES')]; q_=dict(res=g.Q(sq)); q_.update({nm:g.Q([[sq2(E[i][k]-f[i][k]) for k in T_] for i in X_]) for nm,E,f in (('rA',EA,fA),('rC',EC,fC),('rS',ES,fS))})
    S1,S0=[],[]
    for i in X_:
        l=g.lx[i]; ll=l*l
        for k in T_:
            X,Y,U,W=tx[i][k],ty[i][k],rx[i][k],ry[i][k]; a,c,e=fA[i][k],fC[i][k],fS[i][k]
            S1.append(sq2(2*X-l)+sq2(X-l)+X*X+6*Y*Y+ll+10*(U*U+W*W)); S0.append(2*sq2(4*c-2*a)+4*sq2(a-c)+sq2(2*a-8*c)+36*c*c+200*e*e)
    mx.update(S1=amax(S1),S0=amax(S0)); dw=[(1-2*x)/sq2(g.L[i])-2*x*(1-x)*(q-p)/(sq2(g.L[i])*g.L[i]) for i,x in enumerate(g.x)]              # d_x(xy/L^2)
    q_.update(I=g.Q([[a.exp()/(2*g.L[i]) for a in s[i]] for i in X_]),J=g.Q([[a.exp()*dw[i] for a in t[i]] for i in X_]),one=sum((w*x**50 for x,w in zip(g.x,g.w)),A0)*51)
    rlow=A0
    for row in r:
        for a in row:
            z=arb(abs(fin(a)).lower())                    # exact lower end point
            if z>rlow: rlow=z
    return dict(I=[I[0],I[-1]],mx={k:ser(v) for k,v in mx.items()},q={k:ser(v) for k,v in q_.items()},bv=[{str(j):[ser(a) for a in v] for j,v in b.items()} for b in bv],rlow=ser(rlow),rad=max(float(v.rad()) for v in Ds[0]))
def part1(n,jobs=1):
    G,N,m,cf=load(n); p,q,K,PQ=G.p,G.q,G.K,G.PQ; Nx,Nt=grid1(G,m); eL,eLp=G.poly1L(); log('n=%d K=%d N=%d m=%d: grid %d x %d; eL<=%s eLp<=%s'%(n,K,N,m,Nx,Nt,eL.str(3),eLp.str(3)))
    ctx.prec=RPREC; u=[((1+arb.legendre_p_root(Nx,Nx-1-i))/2).sqrt().asin() for i in range(Nx)]; ctx.prec=PREC; need(all(bool(u[i]<u[i+1]) for i in range(Nx-1)),'order of the nodes')
    gap=amax([u[0]]+[(u[i+1]-u[i])/2 for i in range(Nx-1)]+[pi/2-u[-1]]); delta=up(gap+pi/(4*Nt)/PQ); lift=lambda Lev: 1/(Lev*delta).cos(); need(bool(2*K*delta<1.2),'2K delta<1.2')       # Lemma 10.5
    size=max(1,min(60,Nx//(4*jobs)+1)); parts=[list(range(a,min(a+size,Nx))) for a in range(0,Nx,size)]; need(sorted(i for P in parts for i in P)==list(range(Nx)),'partition of the nodes')
    with ProcessPoolExecutor(jobs,mp_context=get_context('fork')) as pool:                    # raises an error if a worker process dies
        some=list(range(0,Nx,40))+[Nx-1]; rg=list(pool.map(range1,[(n,some[a::jobs]) for a in range(min(jobs,len(some)))])); cen=[float((min(v[b][0] for v in rg)+max(v[b][1] for v in rg))/2).hex() for b in range(4)]; log('centers chosen')
        res_=list(pool.map(chunk1,[(n,P,cen) for P in parts]))
    need([i for v in res_ for i in v['I']]==[i for P in parts for i in (P[0],P[-1])],'all parts returned'); log('%d parts done; radius of D_h s: %.0e'%(len(parts),max(v['rad'] for v in res_)))
    mx={k:amax([des(v['mx'][k]) for v in res_]) for k in res_[0]['mx']}; Qs={k:sum((des(v['q'][k]) for v in res_),A0) for k in res_[0]['q']}; bv=[{j:[sum((des(v['bv'][b][j][l]) for v in res_),A0) for l in range(len(w))] for j,w in res_[0]['bv'][b].items()} for b in range(3)]
    need(bool((Qs['one']-1).contains(0)) and bool(Qs['one'].rad()<1e-25),'Gauss rule'); cA,cB,cs,ct=[arb(float.fromhex(c)) for c in cen]                       # sanity check of nodes and weights
    BA,BB,Bs,Bt=[up(mx[k]*lift(K)) for k in ('BA','BB','Bs','Bt')]; need(all(bool(B<2*(m+2)) for B in (BA,BB,Bs,Bt)),'B<2(m+2)')
    def cheb(B): h=B/2; return 2*(B*B/(4*(m+2))).exp()*h**(m+1)/arb(fmpz.fac_ui(m+1))/(1-h/(m+2))                                                                      # Lemma 10.6
    eA,eB=up(cA.exp()*cheb(BA)),up(cB.exp()*cheb(BB)); supA,supB=up((cA+BA).exp()),up((cB+BB).exp())
    log('exponents: half widths %s, %s; polynomial approximation errors <= %s, %s; sup e^{s-t}<=%s, sup e^{s-2t+-3r}<=%s; delta<=%s'%(BA.str(4),BB.str(4),eA.str(3),eB.str(3),supA.str(4),supB.str(4),delta.str(3)))
    gradU=rt(sum((G.mu(j,j*PQ+2*l)*sq2(a/G.nrm(j,l)) for c_ in 'tsr' for j,v in cf[c_].items() for l,a in enumerate(v)),A0))                                   # ||dUbar||_L2
    epsG=up(2*(arb(8).sqrt()*eA+2*arb(6).sqrt()*eB)+eL*((p-q)*gradU+16*p*q*(arb(2)/q+eL)+4*(p+q))); res=up(rt(Qs['res'])+epsG); log('||G(Ubar)||_L2 <= %s   (epsG %s)'%(res.str(5),epsG.str(3)))       # epsG: exponentials (function and nodes) and 1/L -> p_d
    rem=[up(rt(Qs[k])+2*e) for k,e in (('rA',eA),('rC',eB),('rS',eB))]; log('L2 remainders of EA,EC,ES <= %s %s %s'%tuple(v.str(3) for v in rem))
    Th1,Th0=rt(mx['S1']*lift(2*K)),rt(mx['S0']*lift(2*K)); log('Theta1<=%s Theta0<=%s'%(Th1.str(5),Th0.str(5)))
    es_,et_=cs.exp()*cheb(Bs),ct.exp()*cheb(Bt); supt,sups=up((ct+Bt).exp()),up((cs+Bs).exp()); I=2*pi*(Qs['I']+arb(0,up(2*(es_*(arb(1)/q+eL)+sups*eL))))
    dwm=arb(1)/q**2+arb(p-q)/(2*q**3); J=Qs['J']+arb(0,up(2*(et_*(dwm+1)+100*p*p*supt*eL))); rlow=A0                                                     # dwm: bound of |d_x(xy/L^2)|
    for v in res_:
        z=des(v['rlow'])
        if z>rlow: rlow=z
    log('I=%s  J=%s  sup|rbar|>=%.8f'%(I.str(15),J.str(12),float(rlow)))
    json.dump(dict(n=n,K=K,N=N,m=m,**hashes(n),res=ser(res),epsG=ser(epsG),bv=[{str(j):[ser(a) for a in v] for j,v in b.items()} for b in bv],rem=[ser(v) for v in rem],Th1=ser(Th1),Th0=ser(Th0),supA=ser(supA),supB=ser(supB),I=ser(I),J=ser(J),supt=ser(supt),dwm=ser(dwm),rlow=ser(rlow)),open(HERE+'/data/part1_n%d.json'%n,'w')); log('part 1 done')
# ================================================================== PART 2
def modes_(G,N): return [(c,j,l) for c in range(3) for j in range(1 if c==2 else 0,N//G.PQ+1,2) for l in range(G.lm(j,N)+1)]      # c=0,1,2: unknown t,s,r  = equation G1,G3,G2
def symnorm(S):                                      # ||S||_2 <= ||S^32||_F^(1/32), S symmetric
    for _ in range(5): S=S*S
    return up(arb(rt(sum((v*v for v in S.entries()),A0))).root(32))
def part2(n,jobs=4):
    ctx.threads=jobs; G,N,m,cf=load(n); p,q,K,PQ=G.p,G.q,G.K,G.PQ; Nx,Nt=(N+K)//2+1,2*(N+K)//PQ//4+1; g=Grid(G,Nx,Nt,K); X_=range(Nx); T_=range(Nt)            # exact for level 2(N+K)
    tx,rx=[g.field(cf[c],1) for c in 'tr']; ty,ry=[g.field(cf[c],2) for c in 'tr']; Dt,Dr=[g.field(cf[c],3) for c in 'tr']; a_,c_,e_=[g.field(cf[c],0) for c in ('EA','EC','ES')]
    modes=modes_(G,N); nf=len(modes); R_=range(nf); idx={m_:i for i,m_ in enumerate(modes)}; blocks=[(c,j) for c in range(3) for j in range(1 if c==2 else 0,N//PQ+1,2)]; nb=len(blocks); need(modes==[(c,j,l) for c,j in blocks for l in range(G.lm(j,N)+1)],'order of the modes'); log('n=%d K=%d N=%d: grid %d x %d, nf=%d, tables done'%(n,K,N,Nx,Nt,nf))
    def coeff(i):
        """coefficient functions of L and of its L2-adjoint on the nodes (x_i,th_k): (coefficient of 2sqrt(xy)e_x, of (L/sqrt(xy))e_th, of e) for the three outputs"""
        b,dl=g.lx[i],g.Dl[i]; ax,ay,cx,cy,A,C,E,dt,dr=tx[i],ty[i],rx[i],ry[i],a_[i],c_[i],e_[i],Dt[i],Dr[i]; f=lambda fn:[fn(k) for k in T_]; O=[A0]*Nt; z0=f(lambda k:4*C[k]-2*A[k])
        LC={0:[(f(lambda k:2*ax[k]-b),f(lambda k:2*ay[k]),z0),(f(lambda k:-ax[k]),f(lambda k:-ay[k]),f(lambda k:2*A[k]-8*C[k])),(cx,cy,f(lambda k:-4*E[k]))],
            1:[(O,O,f(lambda k:2*A[k]-2*C[k])),([-b]*Nt,O,z0),(O,O,f(lambda k:2*E[k]))],
            2:[(O,O,f(lambda k:-6*E[k])),(f(lambda k:3*cx[k]),f(lambda k:3*cy[k]),f(lambda k:12*E[k])),(f(lambda k:ax[k]-b),ay,f(lambda k:6*C[k]))]}
        AC={0:[(f(lambda k:b-2*ax[k]),f(lambda k:-2*ay[k]),f(lambda k:z0[k]-2*dt[k]+dl)),(O,O,f(lambda k:2*A[k]-2*C[k])),(O,O,f(lambda k:-6*E[k]))],
            1:[(ax,ay,f(lambda k:dt[k]+2*A[k]-8*C[k])),([b]*Nt,O,f(lambda k:dl+z0[k])),(f(lambda k:-3*cx[k]),f(lambda k:-3*cy[k]),f(lambda k:12*E[k]-3*dr[k]))],
            2:[(f(lambda k:-cx[k]),f(lambda k:-cy[k]),f(lambda k:-dr[k]-4*E[k])),(O,O,f(lambda k:2*E[k])),(f(lambda k:b-ax[k]),f(lambda k:-ay[k]),f(lambda k:6*C[k]-dt[k]+dl))]}
        return LC,AC
    # For e=e_{(c,j,l)} put T0=nrm*sqrt(w_i/Nt)*d_{jl}(x_i), T1=nrm*sqrt(w_i/Nt)*2sqrt(xy)d'_{jl}(x_i).  Then (L e)_o(x_i,th_k)*sqrt(w_i/Nt) = T0*W[(c,j),0][o,k]+T1*W[(c,j),1][o,k] with
    # W[..,0]=pz*cos(j th_k)-j(L/sqrt(xy))py*sin(j th_k), W[..,1]=px*cos(j th_k).  So all Gram matrices are sums over i of products of T's with the small matrices M_i=W W^T.
    co=[[g.C[j,k] for k in T_] for j in range(N//PQ+1)]; si=[[g.S[j,k] for k in T_] for j in range(N//PQ+1)]; ML,MA,EL,EA=[],[],[],[]
    def rows(i,CO):
        o=[]; jr=g.L[i]/g.rxy[i]
        for c,j in blocks:
            C_,S_=co[j],[-j*jr*x for x in si[j]]; r0,r1=[],[]
            for px,py,pz in CO[c]: r0+=[z*u+y*v for z,u,y,v in zip(pz,C_,py,S_)]; r1+=[x*u for x,u in zip(px,C_)]
            o+=[r0,r1]
        return arb_mat(o)
    WE=arb_mat([sum(([co[j][k] if o==c else A0 for k in T_] for o in range(3)),[]) for c,j in blocks])                                                                           # e itself: component c only, T0 only
    for i in X_: LC,AC=coeff(i); WL,WA=rows(i,LC),rows(i,AC); Lt,At=WL.transpose(),WA.transpose(); ML.append((WL*Lt).tolist()); MA.append((WA*At).tolist()); EL.append((WE*Lt).tolist()); EA.append((WE*At).tolist())
    log('small matrices on %d nodes x_i, %d blocks'%(Nx,nb)); T0_,T1_,TT={},{},{}
    for j in range(N//PQ+1):
        nm=[G.nrm(j,l) for l in range(G.lm(j,N)+1)]; D,XX=g.tab[j]; T0_[j]=[[D[i,l]*v*(g.w[i]/Nt).sqrt() for l,v in enumerate(nm)] for i in X_]; T1_[j]=[[XX[i,l]*v*(g.w[i]/Nt).sqrt() for l,v in enumerate(nm)] for i in X_]; TT[j]=arb_mat(T0_[j]+T1_[j])
    def assemble(M,both,sym):
        """nf x nf matrix  sum_i sum_{al,al'} T_al(i,l) M_i[(b,al),(b',al')] T_al'(i,l');  both=False: only al=0 on the left;  sym: M_i symmetric, only b'>=b is computed"""
        B=[[None]*nb for _ in range(nb)]
        for b,(c,j) in enumerate(blocks):
            Lb=range(G.lm(j,N)+1); Y=[(arb_mat([[T0_[j][i][l],T1_[j][i][l]] if both else [T0_[j][i][l]] for l in Lb])*arb_mat(M[i][2*b:2*b+2] if both else [M[i][b]])).tolist() for i in X_]
            for b2 in range(b if sym else 0,nb):
                Z=arb_mat([[Y[i][l][2*b2+al] for al in (0,1) for i in X_] for l in Lb])*TT[blocks[b2][1]]; B[b][b2]=Z.tolist()
                if sym and b2>b: B[b2][b]=Z.transpose().tolist()
        return arb_mat([sum((B[b][b2][l] for b2 in range(nb)),[]) for b in range(nb) for l in range(len(B[b][0]))])
    Gram=assemble(ML,True,True); GramA=assemble(MA,True,True); PLP=assemble(EL,False,False); PLPt=PLP.transpose(); log('Gram matrices'); need((Gram.nrows(),Gram.ncols(),PLP.nrows(),PLP.ncols())==(nf,nf,nf,nf),'size')                     # PLP[a,c]=<e_a,L e_c> is assembled with rows a
    dif=amax([abs(v) for v in (PLPt-assemble(EA,False,False)).entries()]); log('check: |<e,Le''>-<L*e,e''>| <= %.1e (consistency of adjoint, rounding only)'%float(dif)); need(bool(dif<1e-12),'adjoint')
    kap0,kapmu=16,8; i00,i01=idx[(1,0,0)],idx[(1,0,1)]; kap=[arb(G.mu(j,j*PQ+2*l)) if (j,l)!=(0,0) else arb(kap0) for c,j,l in modes]; kap[i01]=arb(kapmu)
    DG=arb_mat([[(A1 if a==i00 else A0) if c==i01 else (PLP[a,c]-(G.mu(modes[a][1],modes[a][1]*PQ+2*modes[a][2]) if a==c else 0)) for c in R_] for a in R_])       # slot (s;0,1) carries mu
    Ai=np.linalg.inv(np.array([[float(v.mid()) for v in row] for row in DG.tolist()])); Ainv=arb_mat([[arb(float(v)) for v in row] for row in Ai]); KA=arb_mat([[kap[a]*float(v) for v in row] for a,row in enumerate(Ai)]); log('approximate inverse')
    Afin=rt(symnorm(KA*KA.transpose())); EE=(Ainv*DG).tolist(); zFF=rt(sum((sq2(kap[a]*((1 if a==c else 0)-EE[a][c])/kap[c]) for a in R_ for c in R_),A0)); log('||A_F||<=%s'%Afin.str(5))
    S=(Gram-PLPt*PLP).tolist(); S=arb_mat([[A0 if i01 in (a,c) else S[a][c]/(kap[a]*kap[c]) for c in R_] for a in R_]); zTF=rt(symnorm(S))
    mumin=min(G.mu(j,k) for j in range(0,N//PQ+4) for k in [max(N+1,j*PQ)+((max(N+1,j*PQ)-j*PQ)%2)]); zFT=up(rt(symnorm(KA*(GramA-PLP*PLPt)*KA.transpose()))/mumin)
    log('||A_F||<=%s, mu_min=%d, blocks FF<=%s FT<=%s TF<=%s'%(Afin.str(5),mumin,zFF.str(3),zFT.str(4),zTF.str(4)))
    buf=io.BytesIO(); np.save(buf,Ai); open(HERE+'/data/part2_n%d.npy'%n,'wb').write(buf.getvalue()); json.dump(dict(n=n,K=K,N=N,**hashes(n),A_sha256=hx(buf.getvalue()),Afin=ser(Afin),zFF=ser(zFF),zFT=ser(zFT),zTF=ser(zTF),mumin=mumin,kap0=kap0,kapmu=kapmu,kap=[int(G.mu(j,j*PQ+2*l)) if (j,l)!=(0,0) else kap0 for c,j,l in modes],i01=i01),open(HERE+'/data/part2_n%d.json'%n,'w')); log('part 2 done')
# ================================================================== PART 3
def part3(n):
    G,N,m,_=load(n); p,q,K,PQ=G.p,G.q,G.K,G.PQ; d1,d2=[json.load(open(HERE+'/data/part%d_n%d.json'%(i,n))) for i in (1,2)]; need(d1['n']==d2['n']==n and d1['N']==d2['N']==N and d1['K']==d2['K']==K and d1['m']==m,'parameters')
    rawA=rd(HERE+'/data/part2_n%d.npy'%n); need(d1['ubar_sha256']==d2['ubar_sha256']==UB[n] and d2['A_sha256']==hx(rawA),'parts 1 and 2 belong to the present data files')
    need(d1.get('program_sha256')==d2.get('program_sha256')==PROG,'parts 1 and 2 were computed by this version of the program')
    res,epsG,Th1,Th0,supA,supB,I,J,supt,dwm=[des(d1[k]) for k in ('res','epsG','Th1','Th0','supA','supB','I','J','supt','dwm')]; rem=[des(v) for v in d1['rem']]; Afin,zFF,zFT,zTF=[des(d2[k]) for k in ('Afin','zFF','zFT','zTF')]; mumin,kap0=d2['mumin'],d2['kap0']
    zTT=up(Th1/arb(mumin).sqrt()+Th0/mumin); nA=arb(max(Afin.upper(),A1.upper())); modes=modes_(G,N)
    b=arb_mat([[des(d1['bv'][c][str(j)][l])] for c,j,l in modes]); Ai=np.load(io.BytesIO(rawA)); kap=d2['kap']; kap[d2['i01']]=d2['kapmu']; KA=arb_mat([[kap[a]*arb(float(v)) for v in row] for a,row in enumerate(Ai)]); YF=up(rt(sum((v*v for v in (KA*b).entries()),A0))+Afin*epsG); Y0=rt(sq2(YF)+sq2(res))
    cmu=arb(4*p*q)/PQ**2; Ks=2000; c1s=[]                                                      # constants of Lemmas 10.7, 10.8; t,s: j even, r: j odd
    for par in (0,1):
        c1=A0
        for j in range(par,Ks//PQ+1,2):
            for k in range(j*PQ if j else 2,Ks+1,2): c1+=arb((2 if j else 1)*(k+1))/arb(G.mu(j,k))**2
        c1s.append(c1+4/cmu**2*(arb(1)/(2*PQ*Ks)+arb(1)/(2*Ks**2)))
    c1=amax(c1s); C1=rt(c1); Cinf=rt(c1+arb(1)/kap0**2); Cg=up(3*C1/cmu); kmin=min(kap0,8); w=lambda a: arb(a).sqrt(); eL=G.poly1L()[0]
    Lrem=up(Cinf*(4*rem[0]+16*rem[1]+(w(180)+2*w(5))*rem[2])+(p-q)*eL); a,bb,c=sq2(zFF)+sq2(zTF),zFF*zFT+zTF*zTT,sq2(zFT)+sq2(zTT); Z1=up(rt((a+c+rt(sq2(a-c)+4*bb*bb))/2)+nA*Lrem)
    Z2=lambda r: up(nA*(4*Cg*r+w(8)*supA*((w(2)*Cinf*r).exp()-1)*w(2)/kmin+2*w(6)*supB*((w(14)*Cinf*r).exp()-1)*w(14)/kmin))
    log('n=%d K=%d N=%d: ||A||<=%s; Z blocks FF %s FT %s TF %s TT %s; Z1<=%s; Y0<=%s (finite part %s); C1<=%s Cinf<=%s Cg<=%s'%(n,K,N,nA.str(5),zFF.str(2),zFT.str(3),zTF.str(3),zTT.str(3),Z1.str(4),Y0.str(3),YF.str(2),C1.str(4),Cinf.str(4),Cg.str(4)))
    ok=False
    if bool(Z1<1):
        for f in (1.001,1.01,1.1,1.5,2,3):
            r=up(Y0/(1-Z1)*f); z=Z2(r)
            if bool(Z1+z<1) and bool(Y0+(Z1+z)*r<=r): ok=True; break
        log('contraction on the ball of radius r=%s: %s  (Z1+Z2(r)<=%s)'%(r.str(4),ok,(Z1+z).str(5)))
    if not ok: print('RESULT n=%d: NOT PROVED (no contraction)'%n); return
    e0=up(Cinf*r); fac=arb(0,up(e0.exp()-1)); I=I*(1+fac); J=J+arb(0,up(supt*(e0.exp()-1)*dwm)); per=p*q*I/(4*pi*arb(p*q).sqrt()); vol=8*per*per
    c_mu=bool(J>0 or J<0); c_vol=bool(vol>8 or vol<8); c_r=bool(des(d1['rlow'])>e0); [fin(v) for v in (I,J,per,vol,e0)]; log('sup|h_i|<=%s; J=%s -> mu=0: %s; P/2pi=%s, Vol/2pi^2=%s -> not 8: %s; r not 0: %s'%(e0.str(3),J.str(8),c_mu,per.str(12),vol.str(12),c_vol,c_r))
    print('RESULT n=%d: %s'%(n,'PROVED' if c_mu and c_vol and c_r else 'NOT PROVED'))
if __name__=='__main__': {'1':part1,'2':part2,'3':part3}[sys.argv[1]](*[int(a) for a in sys.argv[2:]])
