# one-off: ana.load() keeps the common columns of all files and drops Fourier modes that are not alias-safe (block side bs=L/M>=2 needs max n_i <= M/5 for bs<4, <= M/4 for bs>=4)
s=open('./src/ana.py').read()
i=s.index('def load('); j=s.index('def orbit(')
new='''def alias_ok(c,L,M):
    if not c.startswith('P') or L==M: return True
    return max(int(v) for v in c[1:].split('.'))<=(M/4 if L//M>=4 else M/5)
def load(pattern,skip=0.0,nblk=8):
    """returns L, cols, blocks [nblocks, ncol] (block means over time for every file x replica), weights"""
    F=[];L=None;info=[]
    for fn in sorted(glob.glob(pattern)):
        try: d,c,a=read(fn)
        except Exception as e: print('skip',fn,e); continue
        if a.shape[0]<2: continue
        L=int(d['L']); ok=[k for k,x in enumerate(c) if alias_ok(x,L,int(d['M']))]; F.append((fn,[c[k] for k in ok],a[:,:,ok]))
    if not F: return L,None,np.array([]),np.array([],float),info
    cols=[x for x in F[0][1] if all(x in f[1] for f in F)]; B=[];W=[]
    for fn,c,a in F:
        a=a[:,:,[c.index(x) for x in cols]]; n=a.shape[0]; a=a[int(skip*n):]; n=a.shape[0]
        k=min(nblk,n) if a.shape[1]<8 else 1; m=n//k
        for b in range(k):
            x=a[b*m:(b+1)*m]
            for r in range(a.shape[1]): B.append(x[:,r].mean(0)); W.append(m)
        info.append((os.path.basename(fn),n,a.shape[1]))
    return L,cols,np.array(B),np.array(W,float),info
'''
open('./src/ana.py','w').write(s[:i]+new+s[j:])
