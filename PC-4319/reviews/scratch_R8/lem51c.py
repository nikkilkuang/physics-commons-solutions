import sys; sys.path.insert(0,'reviews/scratch_R8')
from glued import *
rng=np.random.default_rng(3)
def dirs(n):
    v=rng.normal(size=(n,3)); return (v/np.sqrt((v**2).sum(1))[:,None]).astype(LD)
print('Lemma 5.1(c): sup of w^j|d^j(g~-flat)|/(m/w+(|x|+w)^2), j=0,1,2; |x|<=1/2, dist>=4mu')
for name in ('gon3','octa','dodeca'):
    for m in (1e-10,1e-13):
        for s in (0.5,1.0,2.0):
            S=Setup(name,m,s)
            if 4*S.r1>S.beta*S.D: continue
            # near the hole 0 (nearest-centre cone) and generic points
            z=np.exp(rng.uniform(np.log(float(4*S.mu)),np.log(0.5),40000)).astype(LD); x1=S.q[0]+z[:,None]*dirs(40000)
            z=np.exp(rng.uniform(np.log(float(S.D)*1e-3),np.log(0.5),20000)).astype(LD); x2=z[:,None]*dirs(20000)
            x=np.concatenate([x1,x2]); R=np.sqrt((x**2).sum(1)); d=np.stack([np.sqrt(((x-q)**2).sum(-1)) for q in S.q])
            ok=(R<=0.5)&(d.min(0)>=4*S.mu)&(d.argmin(0)==0); x=x[ok]; R=R[ok]; w=np.minimum(1,S.m+d.min(0)[ok])
            X,rr,U,W,Ui,Wi,Hs=S.metric(x); b=S.m/w+(R+w)**2
            out=[]
            for e in (U-1,W-1): out.append([float((np.abs(e.v)/b).max()),float((w*np.abs(e.g).max(-1)/b).max()),float((w**2*np.abs(e.h).max((-1,-2))/b).max())])
            print('%-6s %6.0e %3.1f  spatial %s  tau-tau %s'%(name,m,s,np.round(out[0],2),np.round(out[1],2)))
