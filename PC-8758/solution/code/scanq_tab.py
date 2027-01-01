#!/usr/bin/env python3
"""tabulate existing dpq scans at d=5 (no new runs)"""
import sys,glob,re,numpy as np,collections
sys.path.insert(0,'./src'); from rd import read
D=5; z=lambda *n:'P'+'.'.join(map(str,list(n)+[0]*(D-len(n))))
def me(a,c,k,n=12):
    x=a[:,0,c.index(k)]; m=len(x)//n*n
    if m==0: return x.mean(),x.std()/max(1,len(x))**.5
    b=x[:m].reshape(n,-1).mean(1); return x.mean(),b.std(ddof=1)/np.sqrt(n)
G=collections.defaultdict(dict)
for f in sorted(glob.glob('./data/scan5/q*.bin')):
    m=re.match(r'.*/q(.*)_L(\d+)\.bin',f)
    try: d,c,a=read(f)
    except Exception as e: print(f,e); continue
    G[m.group(1)][int(m.group(2))]=(c,a)
modes=[(1,),(1,1),(1,1,1),(1,1,1,1),(1,1,1,1,1),(2,),(2,1),(2,1,1),(2,1,1,1),(2,2),(2,1,1,1,1),(2,2,1)]
for k in G:
    Ls=sorted(G[k]); print('==',k,'n',{L:len(G[k][L][1]) for L in Ls},'w2',{L:round(me(G[k][L][1],G[k][L][0],'w2')[0],3) for L in Ls})
    for a,b in zip(Ls[:-1],Ls[1:]):
        s=f'  {a}->{b}: '
        for n in modes:
            try: x,y=me(G[k][a][1],G[k][a][0],z(*n)),me(G[k][b][1],G[k][b][0],z(*n))
            except ValueError: continue
            s+=f"{''.join(map(str,n))}:{np.log(y[0]/x[0])/np.log(b/a):.3f}({1e3*np.hypot(x[1]/x[0],y[1]/y[0])/np.log(b/a):.0f}) "
        print(s)
    for L in Ls:
        c,a=G[k][L]; print(f'  L={L} P2/P1111={me(a,c,z(2))[0]/me(a,c,z(1,1,1,1))[0]:.3f} P21/P11111={me(a,c,z(2,1))[0]/me(a,c,z(1,1,1,1,1))[0]:.3f}')
