# analysis helpers: load all runs of a model/size, block-average, provide means + covariance by jackknife blocks
import glob,os,sys,numpy as np
sys.path.insert(0,'./src'); from rd import read
def alias_ok(c,L,M):
    if not c.startswith('P') or L==M: return True
    return max(int(v) for v in c[1:].split('.'))<=(M/4 if L//M>=4 else M/5)
def alias_factor(fn,cols,L,M):
    """correction for residual aliasing of block averages (aliascorr.py); 1 for runs with one site per block and for columns that are not mode powers"""
    import re; f=np.ones(len(cols)); q=re.match(r'.*/d(\d)m([0-9a-z]+)_L\d+_',fn)
    if L==M or not q: return f
    from aliascorr import factor
    D,m=int(q.group(1)),q.group(2); m_='0' if m[0]=='0' else '1'  # full-spectrum runs exist for m=0 and m=1; other models use m=1
    return np.array([factor(D,m_,L,M,orbit(c)) if c[0]=='P' else 1.0 for c in cols])
def clusters(seeds):
    """runs of one set whose seeds differ by a multiple of 4 and by less than 512 share random streams (generator lanes are seeded with consecutive splitmix64 outputs):
    they are correlated and must be treated as one unit. returns a cluster label per run. (Runs started after 2026-12-31 09:33 UTC have seeds spaced by 4099: every run is its own cluster.)"""
    lab=list(range(len(seeds)))
    for a in range(len(seeds)):
        for b in range(a):
            if (seeds[a]-seeds[b])%4==0 and abs(seeds[a]-seeds[b])<512:
                x,y=lab[a],lab[b]; lab=[min(x,y) if v in (x,y) else v for v in lab]
    return lab
def load(pattern,skip=0.0,nblk=None,corr=True,blen=20.0,maxblk=64):
    """returns L, cols, blocks [nblocks, ncol], weights, info. Blocks are time blocks of at least blen L^z (z=2-1/D), at most maxblk per run; runs of one cluster (shared random streams)
    are averaged at equal times, so that every block is an independent unit; replicas inside one run are independent. Files with 8 and more replicas: one block per replica (or nblk)."""
    F=[];L=None;info=[]
    for fn in sorted(glob.glob(pattern)):
        try: d,c,a=read(fn)
        except Exception as e: print('skip',fn,e); continue
        if a.shape[0]<2: continue
        L=int(d['L']); ok=[k for k,x in enumerate(c) if alias_ok(x,L,int(d['M']))]; x=a[:,:,ok]; x=x*alias_factor(fn,[c[k] for k in ok],L,int(d['M'])) if corr else x; F.append((fn,[c[k] for k in ok],x,int(d['seed']),int(d['every']),int(d['D'])))
    if not F: return L,None,np.array([]),np.array([],float),info
    cols=[x for x in F[0][1] if all(x in f[1] for f in F)]; B=[];W=[]; lab=clusters([f[3] for f in F])
    for fn,c,a,*_ in F: info.append((os.path.basename(fn),a.shape[0],a.shape[1]))
    for l in sorted(set(lab)):
        G=[(a[:,:,[c.index(x) for x in cols]][int(skip*a.shape[0]):],ev,D) for (fn,c,a,sd,ev,D),q in zip(F,lab) if q==l]; n=max(g[0].shape[0] for g in G); R=G[0][0].shape[1]; ev,D=G[0][1:]
        if nblk: k=min(nblk,n) if R<8 else 1
        elif R>=8 and len(G)==1: k=max(1,min(maxblk//R,int(n*ev/(blen*L**(2-1/D)))))
        else: k=max(2,min(maxblk,int(n*ev/(blen*L**(2-1/D)))))
        m=-(-n//k)
        for b in range(k):
            xs=[g[0][b*m:(b+1)*m] for g in G]; w=sum(len(x) for x in xs)
            if w<0.3*m*len(G): continue # nearly empty last block
            if len(G)==1:
                for r in range(R): B.append(xs[0][:,r].mean(0)); W.append(w)
            else: B.append(sum(x.mean(1).sum(0) for x in xs if len(x))/w); W.append(w*R) # shared streams can also pair different replicas: average all of them
    return L,cols,np.array(B),np.array(W,float),info
def orbit(c): return tuple(int(x) for x in c[1:].split('.'))
def mean_err(B,W):
    m=(B*W[:,None]).sum(0)/W.sum(); n=len(W); e=np.sqrt(((W[:,None]*(B-m))**2).sum(0)*n/(n-1))/W.sum(); return m,e
def shell_series(cols,B,mult,groups):
    """combine orbit columns into groups: weighted log-average is avoided (bias); use fixed-weight sums of P_n * |n|^(p)"""
    out=[]
    for g in groups: out.append(sum(B[:,cols.index('P'+'.'.join(map(str,o)))]*w for o,w in g))
    return np.array(out).T
if __name__=='__main__':
    # quick table: python3 ana.py D m L1 L2 ...
    D,m=int(sys.argv[1]),sys.argv[2]; Ls=[int(x) for x in sys.argv[3:]]; prev=None
    names=['w2','w3','w4','P'+'.'.join(['1']+['0']*(D-1)),'P'+'.'.join(['1','1']+['0']*(D-2)),'P'+'.'.join(['1','1','1']+['0']*(D-3)),'P'+'.'.join(['2']+['0']*(D-1)),'P'+'.'.join(['2','1']+['0']*(D-2)),'P'+'.'.join(['2','1','1']+['0']*(D-3)),'P'+'.'.join(['2','2']+['0']*(D-2)),'P'+'.'.join(['3']+['0']*(D-1))]
    res={}
    for L in Ls:
        l,c,B,W,info=load(f'./data/d{D}/d{D}m{m}_L{L}_*.bin')
        if not len(B): continue
        mu,e=mean_err(B,W); res[L]={n:(mu[c.index(n)],e[c.index(n)]) for n in names if n in c}
        print(f'L={L:3d} files={len(info)} blocks={len(B)} '+' '.join(f'{n}={res[L][n][0]:.5g}({res[L][n][1]/res[L][n][0]*100:.2f}%)' for n in names if n in res[L]))
    print('2*alpha_eff between sizes (w2,|w3|^(2/3),P..):')
    ks=sorted(res)
    for a in ks:
        for b in ks:
            if b in (2*a,int(1.5*a)) and b!=a:
                s=[]
                for n in names:
                    if n in res[a] and n in res[b]:
                        x,ex=res[a][n];y,ey=res[b][n]; p={'w3':2/3,'w4':0.5}.get(n,1.0); s.append(f'{n}:{p*np.log(y/x)/np.log(b/a):.3f}({p*np.hypot(ex/x,ey/y)/np.log(b/a):.3f})')
                print(f'  {a}->{b} '+' '.join(s))
