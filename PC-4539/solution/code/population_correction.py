"""Finite-population correction of ln rho~ by the second cumulant (solution.md, 4.2 and E.8), test on the scalar model.
The population dynamics gives an unbiased estimate of the average product of weights over any number of events n: E[prod_t wbar_t] = <prod_t w_t>, wbar_t = mean weight of the population at event t, for every population size M.
Hence ln rho~ = lim (1/n) ln E[exp S_n], S_n = sum_t ln wbar_t, and with the cumulants of S_n:  ln rho~ = m + D/2 + ...,  m = mean of ln wbar_t (the usual estimate), D = lim Var(S_n)/n.
D is measured from block averages: D(b) = b Var(mean over b events), for growing b.
usage: population_correction.py OUT.json nproc [L T(or inf) nu]      runs the test: guides X^{-alpha N} with several alpha and M
       population_correction.py table [FILE]
       population_correction.py adapted OUT.json nproc      long runs with the guide of solution.md 5.1
       population_correction.py adapted [FILE]              tables of these runs, and D/2 = C N/M for the entries of the table of s*
       population_correction.py scalar      D/2 for the runs of solution.md 5.1 at L >= 32 (guided_E0_q.json) with the guide exponent used there (+-.015), from their block errors: D = err^2 x number of events"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, scan_guided as sg
from multiprocessing import Pool
def diffusion(x,n,sizes=(1,2,4,8,16)):
    """x: averages of ln wbar over successive blocks of n events (stationary part).  Returns D(b) for blocks of b, b in sizes (at least 6 blocks)"""
    out=[]
    for k in sizes:
        m=len(x)//k
        if m<6: break
        y=np.asarray(x)[len(x)-m*k:].reshape(m,k).mean(1); out.append((k*n,float(k*n*y.var(ddof=1)),m))
    return out
def job(a):
    L,T,al,M,nu,seed=a; N=L*L; rng=np.random.default_rng(seed); mode,TT=(0,1.0) if T is None else (1,T); W=sg.start(L,mode,TT,.3 if T is None else .45,M,rng,'OBc'); t0=time.time(); o=epm.gchain(L,mode,TT,0.0,W,nu*N,nu,int(rng.integers(1<<62)),al*N,nc=12); x=o['lnrho'][nu//6:]
    return dict(L=L,T=T,alpha=al,M=M,nu=nu,seed=seed,m=float(x.mean()),D=diffusion(x,N,(1,2,4,8,16,32)),kT=float(1/o['obs'][nu//6:-5,0].mean()),sec=time.time()-t0)
def table(f):
    R=json.load(open(f)); print('| T | L | α | M | uncorrected log ρ̃ | D/2 from blocks of 4, 8, 16, 32 events per site | corrected | T k/r₀ |'); print('|'+'---|'*8)
    for r in sorted(R,key=lambda r:(r['L'],-(r['T'] or 99),r['alpha'],r['M'])):
        d=[q[1]/2 for q in r['D']]; n=len(d); c=d[4]; e=c*(2/(r['D'][4][2]-1))**.5; s=(2*c/(r['nu']*5/6*r['L']**2))**.5; print('| %s | %d | %.2f | %d | %.4f(%.0f) | %s | %.4f(%.0f) | %.3f |'%('∞' if r['T'] is None else '%g'%r['T'],r['L'],r['alpha'],r['M'],r['m'],1e4*s,', '.join('%.4f'%x for x in d[2:]),r['m']+c,1e4*np.hypot(e,s),r['kT']))
def scalar():
    import make_tables as mt
    Q=[r for r in mt.load('guided_E0_q.json') if r['e']==0 and r['L']>=32]; Q=[r for r in Q if abs(r['alpha']-mt.best(Q,r['T'],r['L'],0)['a'])<.0151]; print('| T | L | M | runs | D/2 |'); print('|---|---|---|---|---|')
    for T,L,M in sorted({(r['T'] or 99,r['L'],r['M']) for r in Q}): v=[r for r in Q if (r['T'] or 99,r['L'],r['M'])==(T,L,M)]; print('| %s | %d | %d | %d | %.4f |'%('∞' if T==99 else '%g'%T,L,M,len(v),np.mean([r['err']**2*r['nu']*L*L*(27/40)/2 for r in v])))
AD=[(.2,.03),(.3,.10),(.5,.25),(.7,.32),(1.0,.40),(2.0,.50),(5.0,.54),(None,.57)]      # T and the guide exponent used at L=16 in solution.md 5.1
def job_ad(a):
    """long run with the guide of solution.md 5.1 (X^{-alpha N} and adapted one-body part); block averages over one event per site"""
    import guide2 as g2
    L,T,al,M,nu,seed=a; N=L*L; rng=np.random.default_rng(seed); mode,TT=(0,1.0) if T is None else (1,T); W=sg.start(L,mode,TT,.3 if T is None else .45,M,rng,'OBc'); t0=time.time(); g2.load_q(T)
    o=g2.gchain2(L,mode,TT,0.0,W,nu*N,nu,int(rng.integers(1<<62)),al*N,x0=0.0,lam=1.0,nc=-6); h=max(8,nu//10); x=o['lnrho'][h:]; n=len(x)
    return dict(L=L,T=T,alpha=al,M=M,nu=nu,seed=seed,rc=o['rc'],m=float(x.mean()),D=diffusion(x,N,(1,2,4,8,12,16,24,32)),kT=float(1/o['obs'][h:-5,0].mean()),x=[float('%.6g'%v) for v in x],sec=time.time()-t0)
def dest(r,B=(2,4,8)):
    """D/2, mean over blocks of 2, 4 and 8 events per site, and its relative error"""
    d=[(q[1]/2,q[2]) for q in r['D'] if q[0]//r['L']**2 in B]; return np.mean([q[0] for q in d]),(2/(np.mean([q[1] for q in d])-1))**.5
def at(r,b): return next((q[1]/2 for q in r['D'] if q[0]==b*r['L']**2),float('nan'))
def adapted(f):
    """long runs with the guide of 5.1, and D/2 = C N/M for the entries of the table of s*; C from the run with the smallest N/M"""
    import make_tables as mt
    R=json.load(open(f)); Q=mt.load(*mt.SC); key=lambda r:r['T'] or 99; c={}; sm=lambda x:'%.5f'%x
    print('| T | α | L | M | N/M | uncorrected log ρ̃ | D/2 from blocks of 1 / 2–8 / 16 events per site | corrected | log ρ̃ of §5.1 (same L) | C = (D/2)·M/N |'); print('|'+'---|'*10)
    for r in sorted(R,key=lambda r:(key(r),r['L'],r['M'])):
        N=r['L']**2; d,e=dest(r); s=(2*d/(len(r['x'])*N))**.5; b=mt.best(Q,r['T'],r['L'],0); c.setdefault(key(r),[]).append((N/r['M'],d*r['M']/N)); E=np.hypot(s,d*e)
        print('| %s | %.2f | %d | %d | %.2f | %.5f(%.0f) | %s / %s(%.0f) / %s | %.5f(%.0f) | %.5f(%.0f) | %.5f |'%('∞' if r['T'] is None else '%g'%r['T'],r['alpha'],r['L'],r['M'],N/r['M'],r['m'],max(1,1e5*s),sm(at(r,1)),sm(d),max(1,1e5*d*e),sm(at(r,16)) if at(r,16)==at(r,16) else '–',r['m']+d,max(1,1e5*E),b['l'],max(1,1e5*b['e']),d*r['M']/N))
    print(); T=sorted(c); C={t:min(c[t])[1] for t in T}; S=(16,24,32,48,64); print('| T | C | '+' | '.join('L = %d'%L for L in S)+' |'); print('|'+'---|'*(2+len(S)))
    for t in T:
        o=[]
        for L in S: b=mt.best(Q,None if t==99 else t,L,0); o.append('%.5f (%d)'%(C[t]*L*L/b['M'],b['M']) if b else '')
        print('| %s | %.5f | %s |'%('∞' if t==99 else '%g'%t,C[t],' | '.join(o)))
if __name__=='__main__':
    if sys.argv[1]=='scalar': scalar(); sys.exit()
    if sys.argv[1]=='adapted':
        if len(sys.argv)<4: adapted(sys.argv[2] if len(sys.argv)>2 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/population_correction_adapted.json')); sys.exit()
        J=[(32,T,al,1200,64,8800+i) for i,(T,al) in enumerate(((1.0,.40),(None,.58)))]+[(16,T,al,M,400,8810+10*i+j) for i,(T,al) in enumerate(AD) for j,M in enumerate((300,600))]; J.sort(key=lambda j:-j[0]**2*j[3]*j[4]); R=[]; t0=time.time()
        for L in (16,32): epm.G2(L,64,'OBc')
        with Pool(int(sys.argv[3])) as p:
            for r in p.imap_unordered(job_ad,J,chunksize=1): R.append(r); json.dump(R,open(sys.argv[2],'w')); print('%4.0fs'%(time.time()-t0),{k:v for k,v in r.items() if k not in ('D','x')},[round(q[1]/2,5) for q in r['D']],flush=True)
        sys.exit()
    if sys.argv[1]=='table': table(sys.argv[2] if len(sys.argv)>2 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/population_correction.json')); sys.exit()
    L=int(sys.argv[3]) if len(sys.argv)>3 else 8; T=None if len(sys.argv)<5 or sys.argv[4]=='inf' else float(sys.argv[4]); nu=int(sys.argv[5]) if len(sys.argv)>5 else 600
    J=[(L,T,al,M,nu,7000+10*i+j) for i,al in enumerate((.35,.5) if T is None else (.2,.35)) for j,M in enumerate((25,50,100,200,400,800))]; J.sort(key=lambda j:-j[3]); epm.G2(L,64,'OBc'); R=[]; t0=time.time()
    with Pool(int(sys.argv[2])) as p:
        for r in p.imap_unordered(job,J,chunksize=1): R.append(r); json.dump(R,open(sys.argv[1],'w')); print('%4.0fs'%(time.time()-t0),{k:v for k,v in r.items() if k!='D'},[round(q[1]/2,4) for q in r['D']],flush=True)
