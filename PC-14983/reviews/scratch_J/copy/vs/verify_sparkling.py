#!/usr/bin/env python3
"""Independent check of single values of the table on Proposition 6 (6.4, item 5): other arithmetic (Arb through python-flint instead of MPFR), own integrator (power series),
own treatment of saddles, separatrices and sections. Only the input data are shared: the field, the parameters of alpha_0 stored in sp_<tag>.json, and the x-positions of the nine sections.
For the stored value e=eps_n (or eps'_n) it
  1. evaluates the nine gap conditions of the proof of Proposition 5 at alpha_0 (they must vanish),
  2. finds the points of D with the gaps e(1-1e-6), e(1+1e-6) of E on the section I->S1 (E1,...,E4 unbroken),
  3. follows w (w') over n turns and computes the signed distance to the incoming separatrix of S1 (outgoing separatrix of S2): it must change its sign between the two points;
  4. does the same for the exponents: ln lambda(gamma), |ln lambda(gamma')| at alpha_0.
Usage: python3 verify_sparkling.py <tag> w|w' <n> <bits> [processes]        e.g.  a w 1 200 3      (writes nothing)
       python3 verify_sparkling.py <tag> sigma 0 <bits> [processes]         only alpha_0: step 1, the exponents, and the test that the other outgoing separatrix w_2 of I and the other incoming
                                                                            separatrix w'_2 of I' are trapped in the triangles f_23, f_12 (second parts of (S2), (S3) in the definition of Sigma)"""
import sys,os,json,time,math
from fractions import Fraction
from multiprocessing import Pool
from flint import arb,arb_series,arb_poly,arb_mat,ctx
HERE=os.path.dirname(os.path.abspath(__file__)); t0=time.time()
ARROWS={"S1M":('S1','M'),"S1I'":('S1',"I'"),"S2I'":('S2',"I'"),"MI":('M','I'),"I'I":("I'",'I'),"I'M'":("I'","M'"),"IS1":('I','S1'),"IS2":('I','S2'),"M'S2":("M'",'S2')}
NAMES=list(ARROWS)
mid=lambda a:a.mid()
def num(s): return mid(arb(s)) if isinstance(s,str) else mid(arb(s.numerator)/arb(s.denominator)) if isinstance(s,Fraction) else arb(s)
def padd(A,B,c=1):
    R=dict(A)
    for k,v in B.items(): R[k]=R.get(k,arb(0))+c*v
    return R
def pmul(A,B):
    R={}
    for (a,b),u in A.items():
        for (c,d),v in B.items(): R[(a+c,b+d)]=R.get((a+c,b+d),arb(0))+u*v
    return R
class System:
    """data of the example: field as function of p in R^9, approximate vertices, sections (x, y_low, y_high)"""
    def __init__(s,tag):
        s.D=json.load(open(os.path.join(HERE,f'sp_{tag}.json'))); s.eta=arb(Fraction(str(s.D['eta'])).numerator)/Fraction(str(s.D['eta'])).denominator
        s.local=s.D['model'].startswith('local')
        if s.local:
            J=json.load(open(os.path.join(HERE,s.D['model']+'.json'))); key=lambda t:tuple(int(a) for a in t.split(',')); f=lambda v:mid(arb(float(v)))
            s.l=[f(v) for v in J['l']] ; s.P={key(k):f(v) for k,v in J['P0'].items()}; s.Q={key(k):f(v) for k,v in J['Q0'].items()}; mx=[tuple(m) for m in J['MX']]; my=[tuple(m) for m in J['MY']]
            s.dirs=[]                                                                    # the nine directions: (dP,dQ)
            be=J['beta']; V=J['V']
            for k,m in enumerate(mx+my):
                T=s.P if k<len(mx) else s.Q; T[m]=T.get(m,arb(0))+f(be[k])
            for i in range(9): s.dirs.append(({m:f(V[k][i]) for k,m in enumerate(mx)},{m:f(V[len(mx)+k][i]) for k,m in enumerate(my)}))
            s.v0={v:(f(a[0]),f(a[1])) for v,a in J['vertices'].items()}; s.sec={e:tuple(f(v) for v in J['sections'][e][:3]) for e in NAMES}
        else:
            s.l=[num(Fraction(str(a))) for a in s.D['l']]; g=[(0,0,0),(0,-3,1),(10,-10,2)]
            F=[{(0,1):arb(1),(0,0):arb(-a),(1,0):arb(-b),(2,0):arb(-c)} for a,b,c in g]; s.P={}; s.Q={}
            for i in range(3):
                j,k=[m for m in range(3) if m!=i]; pr=pmul({(0,0):s.l[i]},pmul(F[j],F[k])); s.P=padd(s.P,pr); s.Q=padd(s.Q,pmul({(0,0):arb(g[i][1]),(1,0):arb(2*g[i][2])},pr))
            s.dirs=[({},{m:arb(1)}) for m in [(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]]
            r5=arb(5).sqrt(); X={'M':(arb(0),0),'S1':((5-r5)/2,0),'I':(arb(2),1),"I'":(arb(3),0),'S2':((5+r5)/2,0),"M'":(arb(5),1)}; ev=lambda c,x:c[0]+c[1]*x+c[2]*x*x
            s.v0={v:(mid(x),mid(ev(g[k],x))) for v,(x,k) in X.items()}; line={"S1M":0,"S1I'":0,"S2I'":0,"MI":1,"I'I":1,"I'M'":1,"IS1":2,"IS2":2,"M'S2":2}; s.sec={}
            for e,(a,b) in ARROWS.items():
                x=mid((X[a][0]+X[b][0])/2); y=ev(g[line[e]],x); w=min(float(abs(ev(h,x)-y)) for k,h in enumerate(g) if k!=line[e])/2; s.sec[e]=(x,mid(y-w),mid(y+w))
    def at(s,p):
        P=dict(s.P); Q=dict(s.Q)
        for c,(a,b) in zip(p,s.dirs): P=padd(P,a,c); Q=padd(Q,b,c)
        return Flow({k:mid(v) for k,v in P.items()},{k:mid(v) for k,v in Q.items()},s)
class Flow:
    def __init__(s,P,Q,S):
        s.P,s.Q,s.S=P,Q,S; s.N=int(ctx.prec*0.32)+8; s.tol=arb(2)**(12-ctx.prec); need=set(P)|set(Q); s.ax=max(a for a,b in need); s.ay=max(b for a,b in need)
        s.vert={v:s.saddle(*S.v0[v]) for v in S.v0}
    def ev(s,X,Y):
        PX=[None,X]; PY=[None,Y]
        for k in range(2,s.ax+1): PX.append(PX[k//2]*PX[k-k//2])
        for k in range(2,s.ay+1): PY.append(PY[k//2]*PY[k-k//2])
        M={}
        def mono(m):
            if m not in M: a,b=m; M[m]=PX[a]*PY[b] if a and b else PX[a] if a else PY[b]
            return M[m]
        f=lambda D:sum((c*mono(m) for m,c in D.items() if m!=(0,0)),0*X)+D.get((0,0),arb(0))
        return f(s.P),f(s.Q)
    def jac(s,x,y):
        dx=lambda D:mid(sum((c*a*x**(a-1)*y**b for (a,b),c in D.items() if a),arb(0))); dy=lambda D:mid(sum((c*b*x**a*y**(b-1) for (a,b),c in D.items() if b),arb(0)))
        return dx(s.P),dy(s.P),dx(s.Q),dy(s.Q)
    def saddle(s,x,y):
        for it in range(80):
            f=lambda D:mid(sum((c*x**a*y**b for (a,b),c in D.items()),arb(0)))
            a,b=f(s.P),f(s.Q); A,B,C,E=s.jac(x,y); d=A*E-B*C; dx=mid((E*a-B*b)/d); dy=mid((A*b-C*a)/d); x=mid(x-dx); y=mid(y-dy)
            if abs(float(dx))+abs(float(dy))<float(s.tol)*8: break
        A,B,C,E=s.jac(x,y); h=(A+E)/2; r=(h*h-(A*E-B*C)).sqrt(); return x,y,(A,B,C,E),mid(h-r),mid(h+r)
    def separatrix(s,v,unstable,right):
        """a point of the separatrix of v, from its power series z(s)=z0+e s+..., where s'=lambda s"""
        x,y,(A,B,C,E),lm,lp=s.vert[v]; la=lp if unstable else lm; e=(arb(1),mid((la-A)/B)) if abs(float(B))>1e-6 else (mid((la-E)/C),arb(1))
        if (float(e[0])>0)!=right: e=(-e[0],-e[1])
        X=[x,e[0]]; Y=[y,e[1]]; K=max(40,ctx.prec//5)
        for k in range(2,K+1):
            ctx.cap=k+1; a,b=s.ev(arb_series(X+[arb(0)],k+1),arb_series(Y+[arb(0)],k+1)); a,b=a[k],b[k]; m=k*la; d=(m-A)*(m-E)-B*C
            X.append(mid(((m-E)*a+B*b)/d)); Y.append(mid((C*a+(m-A)*b)/d))
        top=max(abs(float(X[K])),abs(float(Y[K])),abs(float(X[K-1])),1e-300); h=arb(math.exp((math.log(float(s.tol))-math.log(top))/K)*0.7)
        return mid(arb_poly(X)(h)),mid(arb_poly(Y)(h))
    def step(s,x,y,sg):
        X=[x]; Y=[y]                                                         # one coefficient per iteration; midpoints, because the error radii of Arb would grow with every iteration
        for k in range(1,s.N+1):
            ctx.cap=k; a,b=s.ev(arb_series(X,k),arb_series(Y,k)); X.append(mid(sg*a[k-1]/k)); Y.append(mid(sg*b[k-1]/k))
        n=s.N; lt=math.log(float(s.tol)); size=lambda k:math.log(max(abs(float(X[k])),abs(float(Y[k])),1e-300))
        # step: each of the last eight terms below the tolerance, and at most 1/4 of the radius of convergence estimated from the second half of the coefficients
        return X,Y,min(0.8*math.exp(min((lt-size(k))/k for k in range(n-7,n+1))),0.25*math.exp(min((size(1)-size(k))/(k-1) for k in range(n//2,n+1))))
    def run(s,x,y,sg,names):
        """follow the orbit (sg=-1: backwards) to the next of the given sections; returns (name, y)"""
        for it in range(4000):
            X,Y,h=s.step(x,y,sg); X=arb_poly(X); Y=arb_poly(Y); H=arb(h); x1,y1=mid(X(H)),mid(Y(H)); hit=[]
            for e in names:
                xs,lo,hi=s.S.sec[e]; u,v=mid(x-xs),mid(x1-xs)
                if abs(float(u))>1e-25 and (float(u)>0)!=(float(v)>0):
                    a,b=0.0,h                                            # bisection in double precision, then Newton
                    for j in range(50):
                        c=(a+b)/2; a,b=(c,b) if (float(X(arb(c))-xs)>0)==(float(u)>0) else (a,c)
                    t=arb((a+b)/2); dX=X.derivative()
                    for j in range(9): t=mid(t-(X(t)-xs)/dX(t))
                    yy=mid(Y(t))
                    if float(lo)<float(yy)<float(hi): hit.append((float(t),e,yy))
            if hit: _,e,yy=min(hit,key=lambda a:a[0]); return e,yy
            x,y=x1,y1
            if abs(float(x))+abs(float(y))>1e3: return 'exit',y
        return 'max',y
S=None
def task(a):
    """one number: position on the section e of the separatrix of the starting point ('u'), of the end point ('s'), or of an orbit starting at the section e0 ('D')"""
    tag,bits,p,kind,e=a; ctx.prec=bits; sy=System(tag); fl=sy.at([num(c) for c in p]); A,B=ARROWS[e]; right=lambda a,b:float(sy.v0[a][0])<float(sy.v0[b][0])
    if kind=='u': r=fl.run(*fl.separatrix(A,True,right(A,B)),1,[e])
    elif kind=='s': r=fl.run(*fl.separatrix(B,False,right(B,A)),-1,[e])
    else:
        x1,x2,y1,z1=dist(sy); e0,d={"I'I":("S2I'",-x1),"IS1":("I'I",x2),"IS2":("MI",-y1),"I'M'":("S1I'",z1)}[e]; A,B=ARROWS[e0]
        r=fl.run(*fl.separatrix(B,False,right(B,A)),-1,[e0]); assert r[0]==e0; r=fl.run(sy.sec[e0][0],mid(r[1]+d),1,[e])
    assert r[0]==e,(kind,e,r[0]); return r[1].str(int(bits*0.302)+3,radius=False)
def other(a):
    """w_2 forwards / w'_2 backwards from I / I' over 12 sections: list of (section, position)"""
    tag,bits,p,which=a; ctx.prec=bits; sy=System(tag); fl=sy.at([num(c) for c in p]); x,y=fl.separatrix('I',True,True) if which=='w_2' else fl.separatrix("I'",False,False); out=[]
    for k in range(12): e,y=fl.run(x,y,1 if which=='w_2' else -1,NAMES); assert e in NAMES,(which,e,out); out.append((e,y.str(int(bits*0.302)+3,radius=False))); x=sy.sec[e][0]
    return out
def dist(sy): l=sy.l; return (-sy.eta/l[0]).exp(),(-sy.eta/l[1]).exp(),(-sy.eta/(2*l[1])).exp(),(-sy.eta/(2*l[0])).exp()
JOBS=[(k,e) for e in NAMES for k in 'us']+[('D',e) for e in("I'I","IS1","IS2","I'M'")]
def conditions(tag,bits,P,eps,pool):
    """residuals of the nine conditions for each parameter vector in P (eps=0: Sigma; eps>0: the gap of E on I->S1)"""
    ctx.prec=bits; sy=System(tag); x1,x2,y1,z1=dist(sy); R=pool.map(task,[(tag,bits,p,k,e) for p in P for k,e in JOBS],chunksize=1); out=[]
    for i in range(len(P)):
        v=dict(zip(JOBS,[num(r) for r in R[i*len(JOBS):(i+1)*len(JOBS)]])); gap=lambda e:v['u',e]-v['s',e]; D=lambda e:abs(v['D',e]-v['u',e])
        out.append(([gap("S1M"),gap("S1I'")-z1,gap("S2I'")+x1,gap("MI")+y1,gap("I'I")-x2-D("I'I"),gap("I'M'")+D("I'M'"),gap("IS1")+D("IS1")-eps,gap("IS2")-D("IS2"),gap("M'S2")],v))
    return out
def strs(p,bits): return [a.str(int(bits*0.302)+3,radius=False) for a in p]
if __name__=='__main__':
    tag,which,n,bits=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); NP=int(sys.argv[5]) if len(sys.argv)>5 else 3; pool=Pool(NP)
    D=json.load(open(os.path.join(HERE,f'sp_{tag}.json'))); a=D['minus_ln_eps' if which=='w' else 'minus_ln_eps1'][n-1]; ctx.prec=bits; p0=[num(c) for c in D['p']]
    # 1. alpha_0, exponents
    (r,v),=conditions(tag,bits,[strs(p0,bits)],arb(0),pool); print(f"alpha_0: largest residual of the nine conditions 10^{max(math.log10(abs(float(x))+1e-300) for x in r):.1f}   ({bits} bits)   {time.time()-t0:.0f} s",flush=True)
    sy=System(tag); fl=sy.at(p0); lam={k:-(q[3]/q[4]) for k,q in fl.vert.items()}; Lg=float((lam['S1']*lam['S2']*lam['M']).log()); Lg1=-float((lam['S1']*lam['S2']*lam["M'"]).log())
    print(f"ln lambda(gamma) = {Lg:.10f} (stored {D['ln_lambda_gamma']:.10f}), |ln lambda(gamma')| = {Lg1:.10f} (stored {D['abs_ln_lambda_gamma1']:.10f}), phi = {Lg/Lg1:.6f}",flush=True); assert abs(Lg-D['ln_lambda_gamma'])+abs(Lg1-D['abs_ln_lambda_gamma1'])<1e-12
    if which=='sigma':
        # On the section I'->I the side of f_23 is below the incoming separatrix of I, the side of f_12 above the outgoing one of I'. An orbit that has arrived there cannot leave the triangle any more (discs in step (3) of the proof of Prop. 5).
        W2,V2=pool.map(other,[(tag,bits,strs(p0,bits),k) for k in ('w_2',"w'_2")],chunksize=1); s,u=v['s',"I'I"],v['u',"I'I"]
        for nm,T,cyc,side in(('w_2',W2,["IS2","S2I'","I'I"],lambda y:float(s-num(y))),("w'_2",V2,["S1I'","IS1","I'I"],lambda y:float(num(y)-u))):
            d=[side(y) for e,y in T if e=="I'I"]; print(f"{nm}: sections {[e for e,y in T]}; distances on I'->I from the separatrix of {'I' if nm=='w_2' else chr(73)+chr(39)}, positive inside the triangle: {', '.join(f'{x:.3e}' for x in d)}   {time.time()-t0:.0f} s",flush=True)
            assert [e for e,y in T]==cyc*4 and min(d)>0
        print(f"PASS  sigma: alpha_0 has the nine prescribed gaps, w_2 and w'_2 are trapped in f_23 and f_12   (example {tag}, {bits} bits)"); sys.exit()
    # 2. Jacobian by difference quotients with lower precision (enough: the residuals in the Newton steps have the full precision)
    b1=max(110,int(bits*0.4)); ctx.prec=b1; h=arb(10)**-int(b1*0.3/2.7); P=[strs(p0,b1)]+[strs([c+(h if i==k else 0) for i,c in enumerate(p0)],b1) for k in range(9)]; R=conditions(tag,b1,P,arb(0),pool)
    J=arb_mat(9,9,[mid((R[k+1][0][i]-R[0][0][i])/h) for i in range(9) for k in range(9)]); JI=J.inv(); JI=[[mid(JI[i,k]) for k in range(9)] for i in range(9)]; print(f"Jacobian done   {time.time()-t0:.0f} s",flush=True)
    ctx.prec=bits; CYC=["IS1","S1M","MI","IS2","S2I'","I'I"] if which=='w' else ["S2I'","M'S2","I'M'","S1I'","IS1","I'I"]; sign=[]; base=None
    for f in ('0.999999','1.000001'):
        eps=(-arb(a)).exp()*arb(f); eps=mid(eps); p=list(p0)
        if base is not None: p=[x+y*eps/base[1] for x,y in zip(p0,base[0])]
        for it in range(12):
            (r,v),=conditions(tag,bits,[strs(p,bits)],eps,pool); err=max(abs(float(x)) for x in r); print(f"  gap eps*{f}: step {it}, residual 10^{math.log10(err+1e-300):.1f}   {time.time()-t0:.0f} s",flush=True)
            if err<float(eps)*math.exp(-D['eta'])*1e-12 or err<2.0**(30-bits): break
            p=[mid(x-sum((JI[i][k]*r[k] for k in range(9)),arb(0))) for i,x in enumerate(p)]
        base=([x-y for x,y in zip(p,p0)],eps); fl=sy.at(p); x,y=fl.separatrix('I',True,False) if which=='w' else fl.separatrix("I'",False,True); sg=1 if which=='w' else -1; path=[]
        # 3. w (w') over n turns; at the end the signed distance to the separatrix of S1 (S2)
        for k in range(6*n+1):
            e,y=fl.run(x,y,sg,NAMES); path.append(e); assert e==CYC[k%6],(k,e,path); x=sy.sec[e][0]
        d=y-(v['s',"IS1"] if which=='w' else v['u',"S2I'"]); sign.append(float(d)>0); print(f"  {which} after {n} turn(s) on {CYC[0]}: signed distance to the separatrix {float(d):+.3e}   (relative to the gap: {float(d/eps):+.2e})   {time.time()-t0:.0f} s",flush=True)
    assert sign[0]!=sign[1]; print(f"PASS  {which}, n={n}: the sign changes between eps(1-1e-6) and eps(1+1e-6), -ln eps = {a:.6f}   (example {tag}, {bits} bits)")
