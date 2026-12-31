#!/usr/bin/env python3
"""Numerical illustration of Proposition 6 (not part of the proof) in a polynomial field.
1. A point alpha_0 of Sigma is computed as in run_hidden_pair.py (three parabolas + nine monomials; the nine gaps have the values of the proof of Prop. 5).
   The other separatrices w_2 of I and w'_2 of I' are not followed here; verify_sparkling.py <tag> sigma shows that they are trapped, as (S2), (S3) require.
2. Only the connection E is broken: E1,...,E4 are kept, the gap between E and the incoming separatrix of S1 on the section I->S1 is eps (eps>0: that separatrix lies on the
   side of int gamma). So alpha runs along a curve in D.
3. eps_n:  value for which w (outgoing separatrix of I) hits the incoming separatrix of S1 after n turns along gamma             (a point of B)
   eps'_n: value for which w' (incoming separatrix of I', in reversed time) hits the outgoing separatrix of S2 after n turns     (a point of B')
   For each value it is checked that w (w') passes S1 (S2) on different sides for eps_n(1-1e-6) and eps_n(1+1e-6), and that for eps=-eps_1 no such change occurs
   during four turns.
Output: a_n=-ln(eps_n), a'_n=-ln(eps'_n), and
   the increments of ln a_n, ln a'_n, which tend to ln lambda(gamma), |ln lambda(gamma')| at alpha_0 (formulas (4.6),(4.7)), and
   the ratios (a_(n+1)-a_n)/(a_n-a_(n-1)), which tend to lambda(gamma), 1/lambda(gamma') much faster (a_(n+1)=lambda a_n+const+o(1)).
Usage: python3 run_sparkling.py bits l1,l2,l3 eta tag [processes] [turns]          (writes sp_<tag>.json; with 12 processes: 260 bits 2 minutes, 620 bits 16 minutes)
       python3 run_sparkling.py bits local_<d>_<eps>[_<l1>_<l2>_<l3>] eta tag [processes] [turns]   (the same near a point of T' in a local family with terms of higher degree, 800 bits: 62 minutes; the file
                                                                                  local_....json is made by local_model.py)
       python3 run_sparkling.py table                                               (prints the table from the stored sp_*.json, no computation)
Stops with an error if a value has not converged or if w (w') does not change the side."""
import sys,os,time,json,glob,math,multiprocessing as mp
def table(d):
    Lg,Lg1=d['ln_lambda_gamma'],d['abs_ln_lambda_gamma1']; A,A1=d['minus_ln_eps'],d['minus_ln_eps1']; print(f"{d.get('model','three parabolas')}: l={d['l']}, eta={d['eta']}, {d['bits']} bits: ln lambda(gamma)={Lg:.4f}, |ln lambda(gamma')|={Lg1:.4f}, phi={Lg/Lg1:.4f}")
    for nm,a,L_ in(("eps_n ",A,Lg),("eps'_n",A1,Lg1)):
        print('  -ln',nm,':',[round(v,2) for v in a]); print('    increments of ln(-ln eps):',[round(math.log(v/u),4) for u,v in zip(a,a[1:])],' limit',round(L_,4))
        print('    ratios of successive differences:',[round((w-v)/(v-u),5) for u,v,w in zip(a,a[1:],a[2:])],' limit',round(math.exp(L_),5))
    m_=min(A[-1],A1[-1]); n,n1=sum(a<=m_ for a in A),sum(a<=m_ for a in A1); print(f"  number of values with -ln eps <= {m_:.1f}: nu={n}, nu'={n1}")
if sys.argv[1]=='table':
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sp_*.json'))): table(json.load(open(f)))
    sys.exit()
from hidden_pair import *
bits=int(sys.argv[1]); LOCAL=sys.argv[2] if sys.argv[2].startswith('local') else ''; l=[] if LOCAL else [float(a) for a in sys.argv[2].split(',')]; eta=float(sys.argv[3]); tag=sys.argv[4]; NP=int(sys.argv[5]) if len(sys.argv)>5 else 10
setprec(bits); t0=time.time(); ex,ln=gmpy2.exp,gmpy2.log
class Model2(Model):
    """as Model, but with a longer expansion of the separatrices at the saddles (needed for high precision)"""
    def branch(s,v,kind,xdir):
        x,y,J,m,p=s.S[v]; lam=p if kind=='u' else m
        e=(J[1],lam-J[0]) if abs(J[1])>abs(J[2]) else (lam-J[3],J[2])
        n=abs(e[0])+abs(e[1]); sg=1 if e[0]*xdir>0 else -1; N=max(30,gmpy2.get_context().precision//6)
        X=[x,sg*e[0]/n]; Y=[y,sg*e[1]/n]; T={k:[] for k in MONS}
        RULE=[((2,0),(1,0),(1,0)),((3,0),(2,0),(1,0)),((4,0),(2,0),(2,0)),((5,0),(4,0),(1,0)),((1,1),(1,0),(0,1)),((2,1),(2,0),(0,1)),((3,1),(3,0),(0,1)),((0,2),(0,1),(0,1)),((1,2),(0,2),(1,0))]
        def prods(k):
            T[(0,0)][k:]=[mpfr(1 if k==0 else 0)]; T[(1,0)][k:]=[X[k]]; T[(0,1)][k:]=[Y[k]]
            for m,A,B in RULE: T[m][k:]=[sum((T[A][i]*T[B][k-i] for i in range(k+1)),mpfr(0))]
        prods(0); prods(1)
        for k in range(2,N+1):
            X.append(mpfr(0)); Y.append(mpfr(0)); prods(k)
            a=sum((c*T[m][k] for m,c in s.F.P.items()),mpfr(0)); b=sum((c*T[m][k] for m,c in s.F.Q.items()),mpfr(0))
            A11=k*lam-J[0]; A12=-J[1]; A21=-J[2]; A22=k*lam-J[3]; D=A11*A22-A12*A21
            X[k]=(A22*a-A12*b)/D; Y[k]=(-A21*a+A11*b)/D; prods(k)
        h=ex(ln(s.tol/max(abs(X[N]),abs(Y[N])))/N)/2
        return horner(X,h),horner(Y,h)
if LOCAL:
    from local_model import ModelLocal
    M=ModelLocal(os.path.join(os.path.dirname(os.path.abspath(__file__)),LOCAL+'.json'),N=max(30,int(bits*0.3))); l=[float(a) for a in M.l]
else: M=Model2(l,N=max(30,int(bits*0.3)))
NAMES=list(M.E); L=M.l
x1=ex(-mpfr(eta)/L[0]); x2=ex(-mpfr(eta)/L[1]); y1=ex(-mpfr(eta)/(2*L[1])); z1=ex(-mpfr(eta)/(2*L[0]))
START={"I'I":("S2I'",-1,x1),"IS1":("I'I",1,x2),"IS2":("MI",-1,y1),"I'M'":("S1I'",1,z1)}        # Dulac values: section reached, starting section, side, distance
def prepare(B,p):
    setprec(B); M.N=max(30,int(B*0.3)); M.tol=mpfr(2)**(20-B); M.field([mpfr(x) for x in p])
def work(a):
    """one integration; a=(precision, parameters as strings, kind, edge)"""
    B_,p,kind,e=a; prepare(B_,p); A,B,_=M.E[e]; d=1 if M.xv[B]>M.xv[A] else -1
    if kind=='u': r=M.go(*M.branch(A,'u',d),1,[e]); return str(r[1]) if r[0]==e else 'fail'
    if kind=='s': r=M.go(*M.branch(B,'s',-d),-1,[e]); return str(r[1]) if r[0]==e else 'fail'
    e0,side,dist=START[e]; A,B,_=M.E[e0]; d=1 if M.xv[B]>M.xv[A] else -1                              # kind 'D': arrival on e of the orbit at the given distance from the separatrix s of e0
    r=M.go(*M.branch(B,'s',-d),-1,[e0]); r=M.go(M.sec[e0][0],r[1]+side*dist,1,[e]); return str(r[1]) if r[0]==e else 'fail'
def turn(a):
    """follow w (which='w', forward) or w' (which="w'", backward) over nsec sections; returns [(section,y)]"""
    B_,p,which,nsec=a; prepare(B_,p); sg=1 if which=='w' else -1
    x,y=M.branch('I','u',-1) if which=='w' else M.branch("I'",'s',1); out=[]
    for i in range(nsec):
        r=M.go(x,y,sg); out.append((r[0],str(r[1])))
        if r[0] in('exit','max'): break
        x,y=M.sec[r[0]][0],r[1]
    return out
def backgap(a):
    """position on S2->I' of the incoming separatrix of S1, followed backwards along E"""
    prepare(*a); x,y=M.branch('S1','s',1)
    for nm in("IS1","I'I","S2I'"):
        r=M.go(x,y,-1); assert r[0]==nm,(nm,r[0]); x,y=M.sec[nm][0],r[1]
    return str(y)
TASKS=[(k,e) for e in NAMES for k in('u','s')]+[('D',e) for e in START]
def values(P,B=bits):
    """for a list of parameter vectors: list of dictionaries (kind,edge)->value"""
    res=pool.map(work,[(B,tuple(str(x) for x in p),k,e) for p in P for k,e in TASKS],chunksize=1); assert 'fail' not in res
    return [dict(zip(TASKS,map(mpfr,res[i*len(TASKS):(i+1)*len(TASKS)]))) for i in range(len(P))]
def residual(V,eps):
    b={e:V['u',e]-V['s',e] for e in NAMES}; D={e:abs(V['D',e]-V['u',e]) for e in START}
    t={e:mpfr(0) for e in NAMES}; t["S2I'"]=-x1; t["MI"]=-y1; t["S1I'"]=z1; t["I'I"]=x2+D["I'I"]; t["IS1"]=-D["IS1"]+eps; t["IS2"]=D["IS2"]; t["I'M'"]=-D["I'M'"]
    return [t[e]-b[e] for e in NAMES]
def jacobian(p,h):
    V=values([p]+[[x+(h if i==k else 0) for i,x in enumerate(p)] for k in range(9)]); r=[residual(v,mpfr(0)) for v in V]
    return [[-(r[k+1][i]-r[0][i])/h for k in range(9)] for i in range(9)],r[0]
def newton(p,eps,J,goal,maxit=60,verbose=False,B=bits):
    """simplified Newton iteration with the fixed matrix J (stops at the goal or when the residual no longer decreases); returns (p, values, residual)"""
    err0=None
    for it in range(maxit):
        V=values([p],B)[0]; r=residual(V,eps); err=max(abs(a) for a in r)
        if verbose: print('  newton',it,'log10 residual',round(float(gmpy2.log10(err)),1) if err else '-inf',round(time.time()-t0,1),flush=True)
        if err<goal or (err0 is not None and err>err0/4): return p,V,err
        err0=err; p=[a+c for a,c in zip(p,solve(J,r))]
    return p,V,err
if __name__=='__main__':
    pool=mp.Pool(NP); p=[mpfr(0)]*9; goal=mpfr(2)**(-bits+50)
    for stage in range(12):                                       # Newton with a new Jacobian in every stage
        J,r=jacobian(p,mpfr(2)**(-bits//3)); err=max(abs(a) for a in r); print('stage',stage,'log10 residual',round(float(gmpy2.log10(err)),1),'time',round(time.time()-t0,1),flush=True)
        if err<mpfr(10)**-15: break
        p=[a+c for a,c in zip(p,solve(J,r))]
    p,V,err=newton(p,mpfr(0),J,goal,verbose=True); assert err<goal*2**20,'Sigma not reached'
    print('point of Sigma: log10 residual of the nine gaps',round(float(gmpy2.log10(err)),1)); print('parameters (coefficients of 1,x,x^2,x^3,x^4,y,xy,x^2y,y^2 in y\'; for a local model: coordinates in the nine-dimensional slice):',[float(a) for a in p])
    M.field(p); lam={v:-M.S[v][3]/M.S[v][4] for v in M.S}; Lg=ln(lam['S1']*lam['S2']*lam['M']); Lg1=-ln(lam['S1']*lam['S2']*lam["M'"])
    print('exponents',{v:round(float(a),6) for v,a in lam.items()}); print('ln lambda(gamma) =',round(float(Lg),6),'  |ln lambda(gamma\')| =',round(float(Lg1),6),'  phi =',round(float(Lg/Lg1),6))
    J,r=jacobian(p,mpfr(2)**(-bits//3))
    nmax=int(sys.argv[6]) if len(sys.argv)>6 else 9
    P0=[str(a) for a in p]; W,W1=pool.map(turn,[(bits,P0,'w',1+6*nmax),(bits,P0,"w'",1+6*nmax)],chunksize=1)
    print('w :',[a[0] for a in W][:14]); print("w':",[a[0] for a in W1][:14])
    CYC=["IS1","S1M","MI","IS2","S2I'","I'I"]; CYC1=["S2I'","M'S2","I'M'","S1I'","IS1","I'I"]
    def visits(T,cyc):                                            # positions on the first section of the cycle at the successive turns, as long as the itinerary is the cycle
        out=[]
        for i,(nm,y) in enumerate(T):
            if nm!=cyc[i%6]: break
            if i%6==0: out.append(mpfr(y))
        return out
    # needed precision: the smallest distance on the n-th turn is about exp(-a_n) for w; for w' it is exp(-a'_n lambda(S1)) (after M' in reversed time); eta and 130 bits (90 bits for the choice of n) as reserve
    fac={'w':1.0,"w'":float(lam['S1'])}; need=lambda which,a,res: int((a*fac[which]+eta)/0.6931)+res
    def usable(X_,which):
        out=[]
        for x in X_:
            if need(which,float(-ln(x)),90)>bits: break
            out.append(x)
        return out
    V0=values([p])[0]; X=[abs(y-V0['D','IS1']) for y in visits(W,CYC)]; X1=[abs(y-V0['u',"S2I'"]) for y in visits(W1,CYC1)]
    X=usable(X,'w'); X1=usable(X1,"w'")
    print('at alpha_0: -ln distance of w  from E on I->S1 at turn 0,1,..:',[round(float(-ln(x)),3) for x in X]); print("            -ln distance of w' from E on S2->I' at turn 0,1,..:",[round(float(-ln(x)),3) for x in X1],' time',round(time.time()-t0,1),flush=True)
    e_=[mpfr(1) if e=='IS1' else mpfr(0) for e in NAMES]; dp=solve(J,e_)
    def at(eps,B):                                                # the point of D with gap eps; residual of the nine gap equations far below eps and all distances used
        goal=max(mpfr(2)**(-B+50),abs(eps)*ex(mpfr(-eta))*mpfr(10)**-18)
        q,V,err=newton([a+eps*b for a,b in zip(p,dp)],eps,J,goal,B=B); assert err<goal,('D not reached',float(gmpy2.log10(err)),float(gmpy2.log10(goal))); return q,V
    def gap1(q,B): return mpfr(pool.apply(backgap,((B,[str(a) for a in q]),)))     # position on S2->I' of the incoming separatrix of S1 followed backwards
    def path(q,which,n,B): return pool.apply(turn,((B,[str(a) for a in q],which,n),))
    def connection(a):
        """the value of eps for which w (w') becomes a connection after n turns"""
        which,n,eps=a; B=min(bits,need(which,float(-ln(eps)),130)); setprec(B); cyc=CYC if which=='w' else CYC1; ok=False
        if which=="w'": q,V=at(eps,B); eps=eps*eps/abs(gap1(q,B)-V['u',"S2I'"])                      # from the gap on S2->I' to the gap on I->S1
        for it in range(12):
            q,V=at(eps,B); vis=visits(path(q,which,6*n+2,B),cyc)
            if len(vis)<=n: eps=eps*mpfr('0.7'); continue
            if which=='w': new=abs(vis[n]-V['D','IS1'])
            else: yb=gap1(q,B); new=eps*abs(vis[n]-yb)/abs(V['u',"S2I'"]-yb)
            rel=abs(new/eps-1); eps=new
            if rel<mpfr(10)**-10: ok=True; break
        side=[path(at(eps*mpfr(f),B)[0],which,6*n+2,B)[6*n+1][0] for f in('0.999999','1.000001')]      # the side on which w (w') passes S1 (S2) after n turns
        good=side==(['S1M',"S1I'"] if which=='w' else ["M'S2",'IS2'])
        print(f"{which:2s} n={n}: -ln eps = {float(-ln(eps)):.6f}   converged {ok}   passes on different sides for eps(1-1e-6), eps(1+1e-6): {good} {side}   bits {B}   time {time.time()-t0:.0f}",flush=True)
        assert ok and good; return float(-ln(eps))
    from multiprocessing.pool import ThreadPool
    jobs=[('w',n,x) for n,x in enumerate(X) if n]+[("w'",n,x) for n,x in enumerate(X1) if n]
    with ThreadPool(NP) as tp: out=tp.map(connection,jobs,chunksize=1)
    res={k:[o for o,j in zip(out,jobs) if j[0]==k] for k in('w',"w'")}
    # for eps<0 an orbit near gamma passes S1 at the distance |eps| and S2 at the distance |eps|^lambda(gamma) from the separatrices: the precision has to resolve this
    nd=int((float(-ln(X[1]))*float(ex(Lg))+eta)/0.6931)+130; B=min(bits,nd); q,V=at(-X[1],B); T=[path(q,k,6*4+1,B) for k in('w',"w'")]
    same=[[t[0] for t in T[0]]==(CYC*5)[:25],[t[0] for t in T[1]]==(CYC1*5)[:25]]
    print('eps=-eps_1 (about): itineraries of w and w\' over four turns are the cycles of gamma, gamma\':',*same,f'  ({B} bits, needed about {nd})',flush=True); assert all(same) or B<nd
    R=dict(bits=bits,l=l,eta=eta,model=LOCAL or 'three parabolas',p=[str(a) for a in p],minus_ln_eps=res['w'],minus_ln_eps1=res["w'"],ln_lambda_gamma=float(Lg),abs_ln_lambda_gamma1=float(Lg1)); table(R)
    json.dump(R,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f'sp_{tag}.json'),'w'))
    print('total time',round(time.time()-t0,1))
