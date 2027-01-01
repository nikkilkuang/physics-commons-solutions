"""Weight of the frozen histories at fixed bias s as a function of the observation time (solution.md, 5.3): Z_fr(s,t) e^{N r0 t} ~ t^{-alpha_+ N} with Lambda(alpha_+ N) = e^s/T, Lambda from alpha_plus.json.
Runs: finite_law.job with x=0 (guide that freezes at once), s above s_eq(t) for all t used, so that frozen histories dominate Z.  M = 6000, and 24000 for the longest time.
usage: freeze_exponent.py run out.json nproc | freeze_exponent.py table out.json"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
C=[(6,.5,.47,(40,80,160,320,640)),(6,1.,.97,(100,200,400,800,1600)),(6,2.,1.56,(250,500,1000,2000,4000)),(8,.5,.47,(40,80,160,320,640)),(8,1.,.97,(100,200,400,800,1600)),(8,2.,1.56,(250,500,1000,2000,4000))]
def lnLambda(L,f='../data/alpha_plus.json'):
    R=[r for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f))) if r['L']==L]; a=sorted({r['alpha'] for r in R}); y=np.array([np.mean([r['lnL'] for r in R if r['alpha']==q]) for q in a]); x=np.array(a)+1/L**2
    c=np.polyfit(np.concatenate([x,1-x]),np.concatenate([y,y]),6); g=np.linspace(x[0],.5,4000); return g,np.polyval(c,g)
def table(f):
    R=json.load(open(f)); rng=np.random.default_rng(1); lme=lambda z:z.max()+np.log(np.exp(z-z.max()).mean())
    print('| L | T | s | r₀t | ln(Z_fr e^{N r₀ t})/N | K_fr/N | slope/N (last three times) | −α₊ |'); print('|'+'---|'*8)
    for L,T,s,ts in C:
        y=[];e=[];k=[]
        for t in ts:
            G={}
            for r in R:
                if (r['L'],r['T'],r['t'],r['M'])==(L,T,t,6000) and r['lnZ']>-1e200: G.setdefault(r['af'],[]).append(r)
            b=max(G.values(),key=lambda q:lme(np.array([r['lnZ'] for r in q]))); z=np.array([r['lnZ'] for r in b]); y.append(lme(z)); e.append(np.std([lme(z[rng.integers(0,len(z),len(z))]) for _ in range(300)])); w=np.exp(z-z.max()); k.append((w*[r['k'] for r in b]).sum()/w.sum()*t)
        N=L*L; x=np.log(ts); y=np.array(y)/N; e=np.array(e)/N; W=1/np.maximum(e[-3:],.003); c,V=np.polyfit(x[-3:],y[-3:],1,w=W,cov='unscaled'); g,l=lnLambda(L); q=1-g[np.argmin(abs(l-(s-np.log(T))))]
        print('| %d | %g | %.2f | %s | %s | %s | %.2f(%.0f) | −%.2f |'%(L,T,s,', '.join('%d'%t for t in ts),', '.join('%.2f(%.0f)'%(a,max(1,100*b)) for a,b in zip(y,e)),', '.join('%.1f'%v for v in k),c[0],max(1,100*V[0,0]**.5),q))
if __name__=='__main__':
    if sys.argv[1]=='table': table(sys.argv[2]); sys.exit()
    import finite_law as fl; from multiprocessing import Pool; fl.epm.G2(6,64,fl.V); fl.epm.G2(8,64,fl.V); K={.5:(4.25,1.0),1.:(2.05,.33),2.:(1.43,.12)}
    J=[dict(L=L,T=T,t=t,s=s,M=M,k0=K[T][0],ka=K[T][1],kmax=40./t,aa=.3,af=a,x=0.0,nc=-6,seed=77+1000*i+100*j+10*q+r+5*(M>6000),point=0) for i,(L,T,s,ts) in enumerate(C) for j,t in enumerate(ts) for q,a in enumerate((.65,.8)) for M in ((6000,24000) if t==ts[-1] else (6000,)) for r in range(4 if M<=6000 else 2)]; J.sort(key=lambda j:-j['M']*j['L']**4); R=[]
    with Pool(int(sys.argv[3])) as p:
        for r in p.imap_unordered(fl.job,J): r=dict(r); r.pop('h'); r.pop('c'); R.append(r)
    json.dump(R,open(sys.argv[2],'w')); table(sys.argv[2])
