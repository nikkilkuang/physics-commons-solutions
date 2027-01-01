"""Maxima of S/S* along lines of constant (Omega1,Omega2), extrapolated to Omega1->1, against the merger values quoted in 6.6."""
import json,numpy as np,collections
D='scratch/review5/solution/data/'
R=json.load(open(D+'rows_rings.json'))['rows']; A=[dict(r,tag=t) for t in R for r in R[t]]
# all rings with O2 fixed: take running maximum in narrow bins of Omega1
for O2 in (0.,1.,1.2):
    L=[r for r in A if abs(r['O2']-O2)<1e-6 and r['O1']<1.25]
    G=collections.defaultdict(list)
    for r in L: G[round(r['O1'],4)].append(r)
    pts=[]
    for o in sorted(G):
        g=sorted(G[o],key=lambda r:r['kap']); i=int(np.argmax([r['ratio'] for r in g])); m=g[i]; pts.append((o,m['ratio'],m['kap'],len(g),g[0]['kap'],m['delta']+m['J1']+m['J2']))
    # keep the upper envelope
    env=[]
    for p in sorted(pts,key=lambda p:-p[0]):
        if p[3]>=1: env.append(p)
    best=[p for p in env if p[3]>=4]; 
    extra=sorted([p for p in env if p[0]<1.0295],key=lambda p:-p[1])[:6]
    print('\nOmega2=%.1f lines:'%O2)
    for p in best: print('   O1=%.4f e=%.4f max=%.4f at kappa=%.3f (n=%d, coldest %.3f) E=%.4g'%(p[0],p[0]-1,p[1],p[2],p[3],p[4],p[5]))
    print('   largest ratios with O1<1.0295:',[(p[0],round(p[1],4),round(p[2],3)) for p in extra])
    e=np.array([p[0]-1 for p in best]); y=np.array([p[1] for p in best])
    if extra and min(p[0] for p in extra)<min(e)+1-1e-4:
        q=max(extra,key=lambda p:p[1]); e=np.r_[e,q[0]-1]; y=np.r_[y,q[1]]
    o=np.argsort(e); e,y=e[o],y[o]; k=(e<0.11)
    print('   used e:',e[k].round(4),' y:',y[k].round(4))
    for p in (.25,1/3,.5,.75,1.):
        x=e[k]**p; c1=np.polyfit(x,y[k],1); c2=np.polyfit(x,y[k],2) if k.sum()>=4 else [np.nan]*3; c3=np.polyfit(x[:3],y[k][:3],1)
        print('   y=y0+c e^%.2f: linear y0=%.4f (rms %.1e), quadratic y0=%.4f (rms %.1e), last three points linear y0=%.4f'%(p,c1[-1],np.sqrt(np.mean((np.polyval(c1,x)-y[k])**2)),c2[-1],np.sqrt(np.mean((np.polyval(c2,x)-y[k])**2)),c3[-1]))
