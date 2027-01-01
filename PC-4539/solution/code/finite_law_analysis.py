"""Analysis of finite_law.py: the law of K at finite (N,t), without assuming two branches (solution.md, 5.3).
Every run r (M_r walkers) gives an unbiased estimate of Z(s) P_s(K-bin) for every s: reweighting of its walkers by e^{(s_run-s)K}.  Guides differ only in the part of the law they sample well.
Estimate: mean over all runs, weighted with M_r ('pool').  Check: for every bin the guide with the largest mean ('max'), because a guide that samples a bin badly is typically too low there.
Empty bins between sampled ones are filled by linear interpolation of ln P.
For every s on a wide grid: the deepest minimum of ln P between two maxima and the ratio of the weights on its two sides.  s_eq = bias of equal weight.
  depth b = depth of the minimum below the lower maximum;  a = the same with the minimum replaced by the largest value that any single run gives there (mean over the runs replaced by their maximum).  a <= b.  Both for 20, 30 and 45 bins: 'lo' = smallest a, 'hi' = largest b.
  share_*: largest share of one run in the weight of each side and of the minimum;  nmin: number of runs within a factor e^3 of the largest at the minimum.
  lo3: smallest a if the run with the largest weight on the frozen side, the one on the active side, or both are left out.
  U = 1-<d^4>/(3<d^2>^2), d = K-<K> at s_eq (Binder cumulant of the activity: 2/3 for two sharp peaks, 0 for a Gaussian).
  Errors: bootstrap over the runs of each guide.  e_eq = hypot(bootstrap, |pool-max|/2, spread over the bin widths).
  v_fr, v_act: variance of the ln-weight of each side between runs with the same guide (guides that sample this side well).  The mean of a few log-normal numbers is typically too low by at most v/2: e_pop = max(v_fr,v_act)/2/(N t (k_act-k_fr)).
usage: finite_law_analysis.py out.json file.json [file.json ...]   (all runs of the same (model,T,L,t) are used together; identical runs are counted once)"""
import sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
DIP=1.5; np.seterr(divide='ignore',invalid='ignore')
def lse(a,ax=0): m=np.max(a,ax); mm=np.where(np.isfinite(m),m,0); return np.where(np.isfinite(m),mm+np.log(np.exp(a-np.expand_dims(mm,ax)).sum(ax)),-np.inf)
def raw(p,runs,NB):
    """per run: ln weight and mean K of the raw K-bins, and their bin among NB bins"""
    N=p['L']**2; Nt=N*p['t']; kmax=max(r['k']+4*r['sd'] for r in runs); ed=np.linspace(0,kmax*1.05,NB+1); o=[]
    for r in runs:
        K=np.array(r['h'],float); c=np.array(r['c'],float); g=c>0; K=K[g]; o.append((np.log(r['M'])+r['lnZ']+np.log(c[g]),K,np.minimum(np.digitize(K/Nt,ed)-1,NB-1),r['s']))
    return ed,Nt,o
def tab(R,G,NB):
    """ln(M w) for (run, s, bin) and the mean of K"""
    A=np.full((len(R),len(G),NB),-np.inf); Q=np.zeros_like(A)
    for i,(l,K,b,s0) in enumerate(R):
        for u in np.unique(b): j=b==u; w=l[j][None,:]+(s0-G)[:,None]*K[j][None,:]; A[i,:,u]=lse(w,1); Q[i,:,u]=(np.exp(w-A[i,:,u][:,None])*K[j]).sum(1)
    return A,Q
def fill(y):
    I=np.where(np.isfinite(y))[0]
    if not len(I): return y.copy()
    z=np.interp(np.arange(len(y)),I,y[I]).astype(float); z[:I[0]]=-np.inf; z[I[-1]+1:]=-np.inf; return z
def peaks(y):
    """(left maximum, minimum, right maximum, depth) for the deepest minimum"""
    y=fill(y); I=np.where(np.isfinite(y))[0]
    if len(I)<3: return None,None,None,0.0
    lo,hi=I[0],I[-1]; z=y[lo:hi+1]; L=np.maximum.accumulate(z); R=np.maximum.accumulate(z[::-1])[::-1]; d=np.minimum(L,R)-z; j=int(np.argmax(d))
    return (None,None,None,0.0) if d[j]<=0 else (lo+int(np.argmax(z[:j+1])),lo+j,lo+j+int(np.argmax(z[j:])),float(d[j]))
def law(A,Q,lm,idx,how,gid):
    """ln Z P(bin) and mean K, arrays (s, bin), from the runs idx"""
    a=A[idx]; q=Q[idx]
    if how=='pool': y=lse(a); w=np.where(np.isfinite(y),np.exp(a-np.where(np.isfinite(y),y,0)),0); return y-np.log(np.exp(lm[idx]).sum()),(w*q).sum(0)
    Y=[];K=[]
    for g in np.unique(gid[idx]): i=idx[gid[idx]==g]; y,k=law(A,Q,lm,i,'pool',gid); Y.append(y); K.append(k)
    Y=np.array(Y); K=np.array(K); i=Y.argmax(0)[None]; return np.take_along_axis(Y,i,0)[0],np.take_along_axis(K,i,0)[0]
def moments(y,K,Nt): w=np.where(np.isfinite(y),np.exp(y-y[np.isfinite(y)].max()),0); w/=w.sum(); m=(w*K).sum(); d=K-m; v=(w*d*d).sum(); return m/Nt,v/Nt,1-(w*d**4).sum()/(3*v*v) if v>0 else 0
def crossing(Y,G):
    """bias of equal weight on both sides of the deepest minimum (deeper than DIP): s, grid index, depth; None if there is none"""
    q=[peaks(y) for y in Y]; D=np.array([v[3] for v in q]); R=np.array([lse(y[v[1]+1:])-lse(y[:v[1]+1]) if v[3]>DIP else np.nan for y,v in zip(Y,q)]); k=np.where(np.isfinite(R[:-1])&np.isfinite(R[1:])&(R[:-1]>0)&(R[1:]<=0))[0]
    if not len(k): return None,D
    i=k[np.argmax(np.minimum(D[k],D[k+1]))]; return (G[i]+(G[i+1]-G[i])*R[i]/(R[i]-R[i+1]),int(i)),D
def sides(y,K,j,Nt): m=lambda sl: float((np.exp(y[sl]-np.max(y[sl]))*np.where(np.isfinite(y[sl]),K[sl],0)).sum()/np.exp(y[sl]-np.max(y[sl])).sum()/Nt); return m(slice(0,j+1)),m(slice(j+1,len(y)))
class Pt:
    def __init__(s,p,runs,NB):
        s.NB=NB; s.ed,s.Nt,s.R=raw(p,runs,NB); s.lm=np.log([r['M'] for r in runs]); k=[(r['aa'],r['af'],r['x'],r['M'],r['s']) for r in runs]; u=sorted(set(k)); s.gid=np.array([u.index(q) for q in k]); s.all=np.arange(len(runs))
    def scan(s,G,idx=None,how='pool'): A,Q=tab(s.R,G,s.NB); Y,K=law(A,Q,s.lm,s.all if idx is None else idx,how,s.gid); return crossing(Y,G)+(Y,K)
    def fine(s,s1,idx=None,how='pool',dk=None,h=None):
        """equal weight near s1 on a fine grid, and everything measured there"""
        h=h or 12/(s.Nt*(dk or .02)); G=np.linspace(s1-h,s1+h,81); A,Q=tab(s.R,G,s.NB); I=s.all if idx is None else idx; Y,K=law(A,Q,s.lm,I,how,s.gid); c,D=crossing(Y,G)
        if c is None: return None
        se,i=c; G2=np.array([se]); A2,Q2=tab(s.R,G2,s.NB); y,k=law(A2,Q2,s.lm,I,how,s.gid); y=y[0]; k=k[0]; a,j,b,d=peaks(y)
        if j is None: return None
        one=(A2[I,0,:]-s.lm[I][:,None]); env=fill(one.max(0)); lo=min(y[a],y[b])-env[a:b+1].min(); kf,ka=sides(y,k,j,s.Nt); W=A2[I,0,:]; sh=lambda sl:(lambda v:(float(np.exp(v.max()-lse(v))),int(I[np.argmax(v)]),int((v>v.max()-3).sum())))(lse(W[:,sl],1)) if np.isfinite(W[:,sl]).any() else (1.0,-1,0)
        def scat(sl):
            v=lse(one[:,sl],1); g=s.gid[I]; q=[v[g==h] for h in np.unique(g)]; q=[x[np.isfinite(x)] for x in q]; m=[lse(x)-np.log(len(x)) if len(x) else -np.inf for x in q]; q=[x for x,y in zip(q,m) if y>max(m)-2 and len(x)>1]; return float(sum(((x-x.mean())**2).sum() for x in q)/sum(len(x)-1 for x in q)) if q else float('nan')
        C=np.array([moments(u,v,s.Nt)[1] for u,v in zip(Y,K)]); return dict(v_fr=scat(slice(0,j+1)),v_act=scat(slice(j+1,s.NB)),s_eq=float(se),hi=d,lo=float(lo),k_dip=float(.5*(s.ed[j]+s.ed[j+1])),sampled=bool(np.isfinite(y[j])),kf=kf,ka=ka,U=float(moments(y,k,s.Nt)[2]),lnZ=float(lse(y)),chi=float(C.max()),s_chi=float(G[C.argmax()]),fr=sh(slice(0,j+1)),act=sh(slice(j+1,s.NB)),mn=sh(slice(j,j+1)),law=[round(float(v),2) if np.isfinite(v) else None for v in y])
def sstar(p):
    import make_tables as mt; b=mt.best(mt.load(*(mt.TE if p.get('model')=='tensor' else mt.SC)),p['T'],p['L'],0); return b['l']+np.log(p['T']) if b else None
def point(a):
    n,p=a; rng=np.random.default_rng([int(round(1e4*p['T'])),p['L'],int(round(10*p['t'])),int(p.get('model')=='tensor')]); runs=[r for r in p['runs1'] if r['lnZ']>-1e200]; s0=min(r['s'] for r in runs); s1=max(r['s'] for r in runs); W=.3*max(.3,p['T'])**.5; P=Pt(p,runs,30)
    o=dict(model=p.get('model','scalar'),T=p['T'],L=p['L'],t=p['t'],s_run=s0,sinf=sstar(p),n=len(runs)); G=np.unique(np.concatenate([np.linspace(s0-.25*W,s1+W,161),np.linspace(s0-.03*W,s1+.1*W,61)])); c,D,Y,K=P.scan(G)
    km=np.array([moments(y,k,P.Nt)[0] for y,k in zip(Y,K)]); C=np.array([moments(y,k,P.Nt)[1] for y,k in zip(Y,K)]); ip=int(C.argmax()); o.update(maxdip=float(D.max()),s_chi=float(G[ip]),chi=float(C[ip]),km=float(km[ip]),kscan=[float(km[0]),float(km[-1])],sscan=[float(G[0]),float(G[-1])],edges=P.ed.tolist()); gs=[np.where(P.gid==g)[0] for g in np.unique(P.gid)]; bs=lambda: np.concatenate([rng.choice(g,len(g)) for g in gs])
    f=None
    if c is not None: y=Y[c[1]]; j=peaks(y)[1]; kf,ka=sides(y,K[c[1]],j,P.Nt); f=P.fine(c[0],dk=max(ka-kf,.02*ka)) or P.fine(c[0],h=.05*W)
    if f is None:                                                            # one peak at every s?  (bootstrap: fraction of samples with a minimum deeper than DIP at equal weight)
        fr=np.mean([P.scan(G[::2],bs())[0] is not None for _ in range(200)]); o.update(two=False,frac2=float(fr),law=[round(float(v),2) if np.isfinite(v) else None for v in Y[ip]]); return o
    o.update(two=True,**f); dk=f['ka']-f['kf']; B=[P.fine(f['s_eq'],bs(),dk=dk/3) for _ in range(100)]; B2=[b for b in B if b]; sd=lambda k:float(np.std([b[k] for b in B2])) if len(B2)>5 else float('nan'); o.update(frac2=len([b for b in B2 if b['hi']>=3])/len(B),e_boot=sd('s_eq'),e_kf=sd('kf'),e_ka=sd('ka'),e_hi=sd('hi'),e_U=sd('U'),e_chi=sd('chi'))
    m=P.fine(f['s_eq'],how='max',dk=dk/3); o['s_max']=m['s_eq'] if m else None; V=[f]
    for NB in (20,45): v=Pt(p,runs,NB).fine(f['s_eq'],dk=dk/3); V+=[v] if v else []
    o.update(lo=min(v['lo'] for v in V),hi=max(v['hi'] for v in V),nbins=len(V)); sp=np.ptp([v['s_eq'] for v in V])/2; o['e_eq']=float(np.sqrt(o['e_boot']**2+(.5*(m['s_eq']-f['s_eq']))**2+sp**2 if m else o['e_boot']**2+sp**2)); L=[]
    for drop in ((f['fr'][1],),(f['act'][1],),(f['fr'][1],f['act'][1])): v=P.fine(f['s_eq'],np.setdiff1d(P.all,drop),dk=dk/3); L.append(v['lo'] if v else 0.0)
    o['lo3']=float(min(L)); o['e_pop']=float(np.nanmax([f['v_fr'],f['v_act'],0])/2/(P.Nt*dk)); o['shift']=float(abs(f['s_eq']-s0)*P.Nt*dk); return o
def show(r):
    h='%s T=%.1f L=%2d r0t=%6.1f n=%2d: '%(r['model'],r['T'],r['L'],r['t'],r['n'])
    if not r['two']: return h+'ONE peak for s in [%.3f,%.3f] (k from %.3f to %.3f); deepest minimum %.1f; two peaks in %.2f of the bootstrap samples; chi_max*r0=%.3g at s=%.4f, k=%.3f'%(*r['sscan'],*r['kscan'],r['maxdip'],r['frac2'],r['chi'],r['s_chi'],r['km'])
    return h+'s_eq=%.4f(%.0f) [max-over-guides %s] depth %.1f-%.1f at k=%.3f%s  K_fr/N=%.1f(%.1f) k_act=%.3f(%.3f) U=%.2f r0chi=%.3g  shares fr %.2f act %.2f min %.2f (runs %d,%d,%d)  depth without the largest runs %.1f  two peaks in %.2f of the samples  var of ln w: fr %.1f act %.1f e_pop %.4f'%(r['s_eq'],1e4*r['e_eq'],'%.4f'%r['s_max'] if r['s_max'] else '-',r['lo'],r['hi'],r['k_dip'],'' if r['sampled'] else ' (interp.)',r['kf']*r['t'],r['e_kf']*r['t'],r['ka'],r['e_ka'],r['U'],r['chi'],r['fr'][0],r['act'][0],r['mn'][0],r['fr'][2],r['act'][2],r['mn'][2],r['lo3'],r['frac2'],r['v_fr'],r['v_act'],r['e_pop'])
if __name__=='__main__':
    G={}; [G.setdefault((p.get('model','scalar'),p['T'],p['L'],p['t']),[]).append(p) for f in sys.argv[2:] for p in json.load(open(f)) if p.get('runs1')]; P=[dict(v[0],runs1=list({(r['lnZ'],r['k'],r['M']):r for p in v for r in p['runs1']}.values())) for _,v in sorted(G.items())]; H=[]
    from multiprocessing import Pool
    with Pool(int(os.environ.get('NP','4'))) as pool:
        for r in pool.imap(point,list(enumerate(P))): H.append(r); print(show(r),flush=True)
    json.dump(H,open(sys.argv[1],'w'))
