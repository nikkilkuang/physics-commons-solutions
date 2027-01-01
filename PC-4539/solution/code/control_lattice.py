"""Positive control on the lattice (solution.md, 5.10): scalar model with the cusp of the barrier rounded over the width w = 0.1 (|sigma| -> sqrt(sigma^2+w^2)-w in the rates only; library libguide2_rw.so = guide2.c compiled with -DRW=0.1f).
Event chain at fixed e = T(psi/r0+1), improved proposals, guide (X+x0)^{-alpha N} with x0 = e N, scan of alpha.  A finite population lowers ln rho~, so for every (T,L,e) the guide with the largest ln rho~ gives the dominant state.
First-order transition at e* > 0: two branches s(e), one found with small alpha (active, large X/N), one with large alpha (quiet, small X/N), which cross at e*; the activity jumps there.  No transition: k(e) is continuous and the curves for different L agree.
Other rate laws (environment variable CTL): CTL=p14: barrier exponent 1/4, cusp kept (negative control: k must vanish for e -> 0 at high T);  CTL=two: both yield directions contribute to the rate (no cusp);  CTL=none: the model itself, for comparison.
Starts (environment variable CTL_START): 'guide' (default; quiet start for alpha >= .25, active start otherwise) or 'both' (every guide from both starts).
usage: control_lattice.py run out.json nproc L M nu T e1,e2,... a1,a2,... [T e.. a..]  (T = inf allowed)  |   control_lattice.py table|summary|small|strong file.json [file.json ...]"""
import os,sys,json; VAR=os.environ.get('CTL','rw'); os.environ['GUIDE2LIB']='libguide2.so' if VAR=='none' else 'libguide2_%s.so'%VAR; os.environ.setdefault('OMP_NUM_THREADS','1'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, guide2 as g2, epm
def job(j):
    L,T,e,a,st,M,nu,seed=j; N=L*L; rng=np.random.default_rng(seed); W=np.zeros((M,N),np.float32)
    if st=='act':                                                              # start: unbiased steady state, stresses times 0.7
        T0=T or 5.0; s=epm.init_sigma(L,rng); tm=epm.run_ev(L,T0,s,seed,40*N,'OBc')/40
        for m in range(M):
            if m%max(1,M//40)==0: epm.run_K(L,T0,s,int(rng.integers(1<<62)),3*tm,1,'OBc')
            W[m]=s
        W*=.7
    else: W=rng.normal(0,.03,(M,N)).astype(np.float32); W-=W.mean(1)[:,None]   # start: small random stresses
    nb=30; o=g2.gchain2(L,0 if T is None else 1,T or 1.0,e*N,W,nu*N,nb,seed*7919+1,a*N,x0=e*N,lam=0.0,nc=-6); h=nb//3; r=dict(var=VAR,L=L,T=T,e=e,a=a,start=st,M=M,nu=nu,seed=seed,rc=o['rc'])
    if o['rc']: return r
    l=o['lnrho'][h:]; ob=o['obs'][h:-4].mean(0); return dict(r,l=float(l.mean()),err=float(l.reshape(-1,4).mean(1).std()/(len(l)/4)**.5),kT=float(1/ob[0]),x=float(ob[1]),q=[float(v) for v in np.percentile(o['xf'],[5,25,50,75,95])])
def rows(R):
    """per (T,L,e): dominant guide, and the best guide of the other branch if the activities along alpha show a gap of more than a factor 3"""
    o=[]
    for T,L,e in sorted({(r['T'],r['L'],r['e']) for r in R if not r['rc']},key=lambda q:(q[0] or 1e9,)+q[1:]):
        G={}; [G.setdefault(r['a'],[]).append(r) for r in R if (r['T'],r['L'],r['e'])==(T,L,e) and not r['rc']]; q=[(a,np.mean([r['l'] for r in v])+np.log(T or 1),np.mean([r['err'] for r in v])/len(v)**.5,np.mean([r['kT'] for r in v])) for a,v in sorted(G.items())]
        b=max(q,key=lambda u:u[1]); lo=[u for u in q if u[3]<b[3]/3 or (u[3]>3*b[3])]; c=max(lo,key=lambda u:u[1]) if lo else None; o.append((T,L,e,b,c,q))
    return o
def table(R):
    print('| T | L | e | s, T k/r₀ (dominant guide; α) | best guide with an activity different by more than a factor 3 |'); print('|---|---|---|---|---|'); f=lambda u:'%.4f(%.0f), %.3f (%.2f)'%(u[1],max(1,1e4*u[2]),u[3],u[0]) if u else ''
    for T,L,e,b,c,_ in rows(R): print('| %s | %d | %g | %s | %s |'%('∞' if T is None else '%g'%T,L,e,f(b),f(c)))
def summary(R,F=2.5):
    """for every (T,L): where the dominant branch changes (activities of the dominant guides at neighbouring e differ by more than a factor F and both branches are seen at both e): crossing point and activities on both sides; otherwise the range of k"""
    print('| T | L | transition at e* | s* | T k/r₀, active side | T k/r₀, quiet side |'); print('|'+'---|'*6); W=rows(R)
    for T,L in sorted({(w[0],w[1]) for w in W}):
        w=[x for x in W if x[:2]==(T,L)]; hit=None
        for u,v in zip(w[:-1],w[1:]):
            if v[3][3]<F*u[3][3]: continue
            kc=(u[3][3]*v[3][3])**.5; br=lambda q,act:max([g for g in q if (g[3]>kc)==act],key=lambda g:g[1],default=None); a1,q1,a2,q2=br(u[5],True),br(u[5],False),br(v[5],True),br(v[5],False)
            if None in (a1,q1,a2,q2): continue
            d1,d2=a1[1]-q1[1],a2[1]-q2[1]
            if d1<0<=d2: f=-d1/(d2-d1); m=lambda x,y:x+f*(y-x); hit=(m(u[2],v[2]),m(a1[1],a2[1]),m(a1[3],a2[3]),m(q1[3],q2[3]),np.hypot(a1[2],q1[2])/2+abs(m(q1[1],q2[1])-m(a1[1],a2[1])))
        if hit: print('| %g | %d | %.4f | %.3f | %.2f | %.3f |'%(T,L,hit[0],hit[1],hit[2],hit[3]))
        else: print('| %g | %d | none: k changes smoothly | | %s | |'%(T,L,', '.join('%.3f (e = %g)'%(x[3][3],x[2]) for x in w)))
def small(F):
    """approach to e = 0 (control C): T k/r0 of the dominant guide (largest ln rho~) for every e, for exponent 1/4 and for the model itself; '-> 0': the population runs to X = 0 (T k/r0 < 0.003).
    Growth rate of the localised state: gap_table.py (M -> infinity), plus ln 6 for the exponent 1/4 (scale symmetry)"""
    import gap_table; loc=gap_table.loc(); A=sum([json.load(open(f)) for f in F],[]); es=sorted({r['e'] for r in A},reverse=True); print('| exponent | T | L | '+' | '.join('e = %g'%e for e in es)+' | log ρ̃ at e = 0 | log ρ̃_loc |'); print('|'+'---|'*(5+len(es)))
    for var,nm,dl in (('p14','¼',np.log(6)),('none','3/2 (model)',0.)):
        W=rows([r for r in A if r['var']==var])
        for T,L in sorted({(w[0],w[1]) for w in W},key=lambda q:(q[0] or 1e9,q[1])):
            d={w[2]:w[3] for w in W if w[:2]==(T,L)}; g=lambda e:'' if e not in d else '→ 0' if e==0 and d[e][3]<.003 else '%.3f'%d[e][3]
            print('| %s | %s | %d | '%(nm,'∞' if T is None else '%g'%T,L)+' | '.join(g(e) for e in es)+' | %s | %.3f |'%('%.4f(%.0f)'%(d[0][1]-np.log(T or 1),max(1,1e4*d[0][2])) if 0 in d else '',loc[L]['x']+dl))
def strong(R):
    """the model itself at e = 0 with guides up to alpha = 0.55, from both starts: ln rho~, T k/r0 (active start / quiet start)"""
    al=sorted({r['a'] for r in R}); print('| T | L | '+' | '.join('α = %.2f'%a for a in al)+' |'); print('|'+'---|'*(2+len(al)))
    for T,L in sorted({(r['T'],r['L']) for r in R}):
        c=[]
        for a in al: v={r['start']:r for r in R if (r['T'],r['L'],r['a'])==(T,L,a) and not r['rc']}; c.append(' / '.join('%.3f, %.3f'%(v[s]['l'],v[s]['kT']) for s in ('act','quiet') if s in v))
        print('| %g | %d | '%(T,L)+' | '.join(c)+' |')
if __name__=='__main__':
    if sys.argv[1]=='strong': strong(sum([json.load(open(f)) for f in sys.argv[2:]],[])); sys.exit()
    if sys.argv[1]=='small': small(sys.argv[2:]); sys.exit()
    if sys.argv[1]=='summary': summary(sum([json.load(open(f)) for f in sys.argv[2:]],[])); sys.exit()
    if sys.argv[1]=='table': table(sum([json.load(open(f)) for f in sys.argv[2:]],[])); sys.exit()
    from multiprocessing import Pool; out,npr,L,M,nu=sys.argv[2],*[int(v) for v in sys.argv[3:7]]; epm.G2(L,64,'OBc'); fl=lambda s:[float(x) for x in s.split(',')]; A=sys.argv[7:]; J=[]
    st=os.environ.get('CTL_START','guide'); TF=lambda x:None if x=='inf' else float(x)
    for i in range(0,len(A),3): J+=[(L,TF(A[i]),e,a,b,M,nu,10000*L+100*i+len(J)+37*n) for n,(e,a,b) in enumerate((e,a,b) for e in fl(A[i+1]) for a in fl(A[i+2]) for b in (('act','quiet') if st=='both' else ('quiet' if a>=.25 else 'act',)))]
    R=[]
    with Pool(npr) as p:
        for n,r in enumerate(p.imap_unordered(job,J,chunksize=1)):
            R.append(r)
            if n%20==19: json.dump(R,open(out,'w')); print(n+1,len(J),flush=True)
    json.dump(R,open(out,'w')); table(R)
