#!/usr/bin/env python3
"""d=3 (or other d): profile likelihood of alpha with and without a slow isotropic term b_m k^q (free amplitude per model), with the exponent w of the fast terms either tied to 2-2alpha or free.
 For given alpha, w and width sd of d_n: b is optimised, all other linear parameters are integrated out (as in REML), so that the determinant is the same with and without b and the two hypotheses are compared fairly.
 Two hypotheses: S2: b=0, alpha free. S1: b free, alpha = ref(err) (published value). T = -2 ln L(S1) + 2 ln L(S2), positive: S2 preferred.
 Forecast: 'add=m:L=L0:factor,...' adds sets with the relative covariance of set (m,L0), errors times factor; then all data are replaced by the mean of the best fit of S1 or S2 to the present data (d_n = 0) and T is evaluated for both truths.
 usage: s1s2.py D models Lmin kmax ref err [q=0.63] [cub=1] [add=...] [Lmax=] [kmin=] [brief=1: one line for scans: Lmin, kmax, q, prior of k^w, then for w tied and for w free: alpha without slow term, gain in -2lnL by one common slow term, alpha and b then, T and w] [iw=free or a number: prior width of the k^w terms, default .1] [fix=1.1,1.2,...: T for given w, the same in both hypotheses, with the likelihoods; brieftab=1: as a short table] [lo=, hi=, na=: grid of alpha, from ref-lo to ref+hi] [row=1: one table row: d, published value, alpha of S2 (range over the four variants), b of S1 (range), T with the same fixed w in both hypotheses, range for w = 1.1 to 1.7: prior .1 for the k^w amplitude; no prior; T with w tied to 2-2alpha: prior .1; no prior; the same with w free; separation of the two hypotheses by the design, sqrt((T_S2 - T_S1)/2) with T of noise-free data made from the best fits]"""
import sys,numpy as np, scipy.linalg as sl
sys.path.insert(0,'./src'); from gls import Data,Fit
a=[x for x in sys.argv[1:] if '=' not in x or ':' in x and not x.startswith('add')]; op=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x)
D=int(a[0]); ms=a[1].split(','); Lm=int(a[2]); km=float(a[3]); ref,er=float(a[4]),float(a[5]); q=op.get('q','0.63'); LX=int(op.get('Lmax',10**9)); kmin=float(op.get('kmin',0))
T=['i2','i4~.05','cw','c4~.3']+[{'':'iw~.1','free':'iw'}.get(op.get('iw',''),'iw~'+op.get('iw',''))]+(['q~.3','h~.3'] if op.get('cub','1')=='1' else [])
X=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256]); X0=X
SD=(.0025,.0035,.005,.006,.007,.008,.009,.01,.012,.014,.017,.02,.025,.03,.04,.05); W=np.arange(.8,1.91,.025)
if 'brief' in op: SD=(.0035,.005,.007,.0085,.01,.0125,.017,.025,.04); W=np.arange(.9,1.81,.05) # coarser grid for scans
AL=np.linspace(ref-float(op.get('lo','.0165')),ref+float(op.get('hi','.0065')),int(op.get('na','24')))
SL={0:[],1:[f'i{q}'],2:[f'Mi{q}']} # no slow term; one amplitude per model; one common amplitude
class P:
    def __init__(s,X,y=None):
        s.F=F=Fit(X,X.select(kmax=km,kmin=kmin,Lmin=Lm,Lmax=LX)); s.nb=len(F.ms); s.cache={}
        for w in W:
            Aw,nm,pr=F.assemble(T+[f'i{q}'],w); ib=[i for i,n in enumerate(nm) if n.startswith(f'i{q}[')]; o=[0]+ib; r=[i for i in range(Aw.shape[1]) if i not in o]; A=Aw[:,o+r]; H=A.T@A; s.cache[w]=(A,H,pr[[i for i in r if i<len(pr)]],[nm[i] for i in o+[i for i in r if i<len(nm)]])
        s.set(y)
    def set(s,y=None):
        F=s.F; yw=F.yw if y is None else F.Q@y; s.out={}
        for w,(A,H,pr,nm) in s.cache.items():
            nr=H.shape[0]-1-s.nb; k=len(pr); B=A.T@yw; yy=yw@yw
            for sd in SD:
                g=np.concatenate([np.where(pr>0,1/np.where(pr>0,pr,1)**2,0),np.zeros(F.no),np.full(F.no,1/sd**2)]); M=H[1+s.nb:,1+s.nb:]+np.diag(g); c=sl.cho_factor(M,lower=True); U=H[:1+s.nb,1+s.nb:]; V=sl.cho_solve(c,np.column_stack([U.T,B[1+s.nb:]])); ld=2*np.log(np.diag(c[0])).sum()+2*np.log(pr[pr>0]).sum()+2*F.no*np.log(sd)+F.ldC
                S=H[:1+s.nb,:1+s.nb]-U@V[:,:-1]; t=B[:1+s.nb]-U@V[:,-1]; y0=yy-B[1+s.nb:]@V[:,-1]  # reduced quadratic form in (alpha,b): y0 - 2 t.x + x S x
                s.out[(w,sd)]=(S,t,y0,ld)
        return s
    def prof(s,al,b,w=None):
        """min over (w,sd) of -2lnL at given alpha; b=0: no slow term, 1: free amplitude per model, 2: one common amplitude; w None: free, 'tied', or a number. linear interpolation in w for the tied case"""
        best=None
        def one(key):
            S,t,y0,ld=s.out[key]; tt=t[1:]-S[1:,0]*al; c=y0-2*t[0]*al+S[0,0]*al*al; bb=np.zeros(s.nb)
            if b==1: bb=np.linalg.solve(S[1:,1:],tt); c-=tt@bb
            elif b==2: v=tt.sum()/S[1:,1:].sum(); c-=tt.sum()*v; bb=np.full(s.nb,v)
            return c+ld,bb,c
        for sd in SD:
            if w is None: cand=[(one((x,sd)),x) for x in W]
            else:
                ww=2-2*al if w=='tied' else w; i=int(np.clip(np.searchsorted(W,ww)-1,0,len(W)-2)); f=(ww-W[i])/(W[i+1]-W[i]); u,v=one((W[i],sd)),one((W[i+1],sd)); cand=[((u[0]*(1-f)+v[0]*f,u[1]*(1-f)+v[1]*f,u[2]*(1-f)+v[2]*f),ww)]
            for r,x in cand:
                if best is None or r[0]<best[0]: best=(r[0],r[1],r[2],x,sd)
        return best
    def test(s,w,bb=1):
        A2=[s.prof(al,0,w) for al in AL]; A1=[s.prof(al,bb,w) for al in AL]; l2=np.array([x[0] for x in A2]); l1=np.array([x[0] for x in A1]); pull=((AL-ref)/er)**2
        def mn(l):
            i=int(np.clip(np.argmin(l),1,len(l)-2)); p=np.polyfit(AL[i-1:i+2]-AL[i],l[i-1:i+2],2); x=float(np.clip(-p[1]/2/p[0],-2*(AL[1]-AL[0]),2*(AL[1]-AL[0]))); return AL[i]+x,np.polyval(p,x),i
        a2,m2,i2=mn(l2); a1,m1,i1=mn(l1+pull); af,mf,jf=mn(l1); e=lambda l: 1/np.sqrt(max(np.polyfit(AL-ref,l,2)[0],1e-9))
        return dict(L1=m1,L2=m2,T=m1-m2,a2=a2,e2=e(l2),a1=a1,b1=A1[i1][1],w1=A1[i1][3],w2=A2[i2][3],c1=A1[i1][2],c2=A2[i2][2],sd=A2[i2][4],af=af,ef=e(l1),bf=A1[jf][1],gain=m2-mf,wf=A1[jf][3])
    def mean(s,al,b,w):
        """mean of all data under the best fit (random d_n and s_n at their estimates)"""
        r=s.prof(al,b,w); F=s.F; ww=r[3]; Aw,nm,pr=F.assemble(T+SL[b],ww); pr=pr.copy(); y=F.yw-Aw[:,0]*al; g=np.concatenate([np.where(pr>0,1/np.where(pr>0,pr,1)**2,0),np.zeros(F.no),np.full(F.no,1/r[4]**2)]); g[0]=1e12; p=np.linalg.solve(Aw.T@Aw+np.diag(g),Aw.T@y); p[0]=al
        return dict(p=p,nm=nm,w=ww,al=al,b=b,u=F.u.copy(),orbs=[F.D_.orbs[i] for i in F.u])
def show(h,o): print(f"| {h} | {o['T']:+.1f} | {o['a2']:.4f}({1e4*o['e2']:.0f}), w {o['w2']:.2f}, chi2 {o['c2']:.0f} | {o['a1']:.4f}, b "+'/'.join(f'{v:+.3f}' for v in o['b1'])+f", w {o['w1']:.2f}, chi2 {o['c1']:.0f} | {o['af']:.4f}({1e4*o['ef']:.0f}), b "+'/'.join(f'{v:+.3f}' for v in o['bf'])+f", w {o['wf']:.2f}, gain {o['gain']:.1f} |",flush=True)
def pseudo(p,pn,r,truth,w,b):
    """replaces the data of pn by the mean of the best fit of S2 or S1 (from p, result r) and returns nothing"""
    M=p.mean(r['a2'] if truth=='S2' else r['a1'],b if truth=='S1' else 0,w); F=pn.F; Aw,nm,_=F.assemble(T+SL[M['b']],M['w']); A=np.linalg.solve(F.Q,Aw); k=len(nm); ix={o:i for i,o in enumerate(M['orbs'])}; full=np.zeros(A.shape[1]); full[:k]=M['p'][:k]
    for j,i in enumerate(F.u):
        o=F.D_.orbs[i]; full[k+j]=M['p'][k+ix[o]] if o in ix else -1.5*np.log(sum(v*v for v in o)) # d_n = 0: with the estimated d_n the pseudo-data would not reproduce the estimate of alpha
    pn.set(A@full)
p=P(X)
if 'brief' in op: # one line for scans of the window: gain of a common slow term, alpha and b then, T; w tied / w free
    o=[p.test(w,2) for w in ('tied',None)]; print(f"| {D} | {Lm} | {km} | {q} | {op.get('iw','.1')} | "+' | '.join(f"{x['a2']:.4f}({1e4*x['e2']:.0f}) | {x['gain']:.1f} | {x['af']:.4f}({1e4*x['ef']:.0f}), {x['bf'][0]:+.2f} | {x['T']:+.1f}, w {x['wf']:.2f}" for x in o)+' |'); sys.exit()
if 'row' in op: # one line of the table in the solution: amplitude of k^w with prior .1 and free; one common b
    o={}; se={}; fx={}
    for iw in ('iw~.1','iw'):
        T[4]=iw; p=P(X); pn=P(X)
        fx[iw]=[p.test(x,2)['T'] for x in (1.1,1.2,1.3,1.4,1.5,1.6,1.7)]
        for w in ('tied',None):
            o[(iw,w)]=p.test(w,2); v=[]
            for truth in ('S2','S1'): pseudo(p,pn,o[(iw,w)],truth,w,2); v.append(pn.test(w,2)['T'])
            se[(iw,w)]=np.sqrt(max(v[0]-v[1],0)/2); print(f'd={D} {iw} w {w}: T of noise-free data S2 {v[0]:+.1f}, S1 {v[1]:+.1f}; alpha, b free: {o[(iw,w)]["af"]:.4f}({1e4*o[(iw,w)]["ef"]:.0f}), b {o[(iw,w)]["bf"][0]:+.3f}, gain {o[(iw,w)]["gain"]:.1f}',file=sys.stderr)
    K=[(iw,w) for w in ('tied',None) for iw in ('iw~.1','iw')]; g=lambda f: '; '.join(f(o[k]) for k in K)
    a=[o[k]['a2'] for k in K]; b=[o[k]['b1'][0] for k in K]; r=lambda v,n: f'{min(v):.{n}f}' if f'{min(v):.{n}f}'==f'{max(v):.{n}f}' else f'{min(v):.{n}f} to {max(v):.{n}f}'
    z=lambda v: '0.0' if abs(v)<.05 else f'{v:+.1f}'; rf=lambda v: f'{z(min(v))} to {z(max(v))}'
    print(f"| {D} | {ref:.4f}({1e4*er:.0f}) | {r(a,4)} | {r(b,2)} | {rf(fx['iw~.1'])}; {rf(fx['iw'])} | {o[K[0]]['T']:+.1f}; {o[K[1]]['T']:+.1f} | {o[K[2]]['T']:+.1f}; {o[K[3]]['T']:+.1f} | {r([se[k] for k in K],1)} |"); sys.exit()
if 'brieftab' in op:
    if op.get('iw','0.1')!='free': print('| prior width of the k^w amplitude | w | -2 ln L without slow term, above its minimum | alpha without slow term | T | alpha with one free slow amplitude b | b | fall of -2 ln L by the slow term |\n|---|---|---|---|---|---|---|---|')
else:
    print(f"d={D}, models {p.F.ms}, L={sorted({int(l) for l in p.F.L})}, {kmin} <= k <= {km}, {len(p.F.y)} points, slow exponent {q}, terms {T}")
    print('| exponent w | T = -2lnL(S1) + 2lnL(S2) | S2: no slow term, alpha free | S1: alpha = %.4f(%.0f), b free | alpha and b free |\n|---|---|---|---|---|'%(ref,1e4*er))
if 'fix' in op: # the same fixed w in both hypotheses, one line per w with both likelihoods
    o=[(x,p.test(float(x),2)) for x in op['fix'].split(',')]; m=min(v['L2'] for x,v in o)
    for x,v in o:
        if 'brieftab' in op: print(f"| {op.get('iw','0.1').replace('free','none')} | {x} | {v['L2']-m:.1f} | {v['a2']:.4f}({1e4*v['e2']:.0f}) | {v['T']:+.1f} | {v['af']:.4f}({1e4*v['ef']:.0f}) | {v['bf'][0]:+.2f} | {v['gain']:.1f} |")
        else: show(f"{x}: -2lnL S2 {v['L2']:.1f}, S1 {v['L1']:.1f}",v)
    sys.exit()
R={}
for w in ('tied',None):
    R[w]=p.test(w); print(f"| -2lnL, S2 {R[w]['L2']:.1f}, S1 {R[w]['L1']:.1f} | | | | |"); show(('tied to 2-2alpha' if w else 'free')+', b per model',R[w]); show(('tied to 2-2alpha' if w else 'free')+', one b',p.test(w,2))
if 'add' in op:
    Xn=Data(D,ms,[8,12,16,24,32,48,64,96,128,192,256])
    for t in op['add'].split(','):
        m,L,f=t.split(':'); L,L0=L.split('='); L,L0=int(L),int(L0); q0=(m,L0); Xn.sets[(m,L)]=Xn.sets[q0]; Xn.e[(m,L)]=Xn.e[q0]*float(f); Xn.y[(m,L)]=Xn.y[q0]; Xn.idx[(m,L)]=Xn.idx[q0]
    pn=P(Xn)
    for w in ('tied',None):
        for truth in ('S2','S1'): pseudo(p,pn,R[w],truth,w,1); show(f"forecast with {op['add']}, truth {truth}, w {'tied' if w else 'free'}",pn.test(w))
