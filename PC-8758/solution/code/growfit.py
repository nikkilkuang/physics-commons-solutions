#!/usr/bin/env python3
"""Growth-regime fits (step K6). For each model and observable (w2: p=2, third cumulant k3: p=3) the infinite-system cumulant from a flat start is
   y(t) = A t^(p b) [1 + sum_j c_j (t/31)^-e_j] + C ,  b = al/(2-al), z = 2-al (al+z=2 exact)
 A and C free; c_j with prior width pw (0 = free). Terms: l = 2(1-al)/z, 1 = 1, k = 2/z, q = 4(1-al)/z, r = relative t^(-2b) (for k3: the slow term that is C in w2), sX = X/z (slow term k^X).
 The zero mode missing in a finite system is restored per run: s2 + dH^2, m3 + 3 dH s2 + dH^3. Neighbouring times (t, t+3, ..) are averaged, model values likewise. Covariance from the runs.
 usage: growfit.py D [-tmin=50] [-tmax=] [-terms=l,1,k] [-pw=.3] [-obs=w|k|wk] [-ref=.3135] [-C0] [-v] m:pattern [m:pattern ..]"""
import sys,numpy as np; sys.path.insert(0,'./src'); import grlib
from scipy.stats import chi2 as X2
def groups(t):
    g=[]
    for i,x in enumerate(t):
        if g and x-t[g[-1][0]]<=8.5 and x-t[g[-1][0]]<.2*t[g[-1][0]]: g[-1].append(i)
        else: g.append([i])
    return g
class Set:
    def __init__(s,t,a,obs,tmin,tmax):
        N=len(a); dH=(a[:,:,1]-a[:,:,1].mean(0))*np.sqrt(N/(N-1)); s2=a[:,:,2]; z={'w':s2+dH**2,'k':a[:,:,3]+3*dH*s2+dH**3}; g=[q for q in groups(t) if t[q[0]]>=tmin and t[q[-1]]<=tmax+9]; s.T=[t[q] for q in g]; s.N=N
        Y=np.concatenate([np.stack([z[o][:,q].mean(1) for q in g],1) for o in obs],1); s.y=Y.mean(0); s.V=np.cov(Y.T)/N; s.obs=obs; p=len(s.y); s.hart=(N-p-2)/(N-1); s.W=np.linalg.inv(s.V)*s.hart; s.A={o:None for o in obs}; s.Y=Y
def expo(nm,al):
    z=2-al; b=al/z
    return {'l':2*(1-al)/z,'1':1.,'k':2/z,'q':4*(1-al)/z,'r':2*b}[nm] if nm[0]!='s' else float(nm[1:])/z
def design(S,al,terms,noC=False):
    n=len(S.T); b=al/(2-al); B=[]; pr=[]; no=len(S.obs); av=lambda f:np.array([np.mean(f(t)) for t in S.T])
    for i,o in enumerate(S.obs):
        p={'w':2,'k':3}[o]; Z=lambda v:np.concatenate([v if j==i else np.zeros(n) for j in range(no)])
        B.append(Z(av(lambda t:t**(p*b)))); pr.append((o,None))
        if not noC: B.append(Z(np.ones(n))); pr.append((o,None))
        for e in terms[o]: B.append(Z(av(lambda t:t**(p*b)*(t/31)**-expo(e,al)))); pr.append((o,e))
    return np.array(B).T,pr
def solve(S,al,terms,pw,noC=False):
    X,pr=design(S,al,terms,noC); A={o:S.A[o] for o in S.obs}
    for it in range(4):
        P=np.array([0. if (e is None or not pw or A[o] is None) else 1/(pw*A[o])**2 for o,e in pr]); F=X.T@S.W@X+np.diag(P); sc=np.sqrt(np.diag(F)); c=np.linalg.solve(F/np.outer(sc,sc),X.T@S.W@S.y/sc)/sc
        for k,(o,e) in enumerate(pr):
            if e is None and (k==0 or pr[k-1][0]!=o): A[o]=c[k]
    S.A=A; r=S.y-X@c; return r@S.W@r,(P*c*c).sum(),c,pr,r
def fit(Ss,terms,pw,noC=False,lo=.1,hi=.6):
    f=lambda al:sum(sum(solve(S,al,terms,pw,noC)[:2]) for S in Ss)
    g=np.linspace(lo,hi,51); v=[f(x) for x in g]; i=int(np.argmin(v)); x=g[i]; h=.004
    for _ in range(12):
        a,b,c=f(x-h),f(x),f(x+h); d2=(a+c-2*b)/h**2
        if d2<=0: h*=1.5; continue
        dx=np.clip((a-c)/2/h/d2,-.03,.03); x+=dx
        if abs(dx)<1e-6: break
        h=min(.004,max(3e-4,.5/np.sqrt(d2/2)))
    return x,np.sqrt(2/d2),f
def report(Ss,names,terms,pw,tag,noC=False,ref=None,verbose=False):
    al,e,f=fit(Ss,terms,pw,noC); R=[solve(S,al,terms,pw,noC) for S in Ss]; ch=sum(r[0] for r in R); pp=sum(r[1] for r in R); nd=sum(len(S.y) for S in Ss); npar=1+sum(sum(1 for o,x in r[3] if x is None or not pw) for r in R); dof=nd-npar
    s=f"{tag:34s} alpha {al:.4f}({e*1e4:3.0f}) chi2 {ch:6.1f}+{pp:4.1f}/{dof} (p={X2.sf(ch,max(dof,1)):.3f})"
    if ref: s+=f"  chi2 at {ref}: {f(ref)-f(al):+6.1f}"
    out=[]
    for n,r in zip(names,R):
        c,pr=r[2],r[3]; A=None; q=[]
        for k,(o,x) in enumerate(pr):
            if x is None and (k==0 or pr[k-1][0]!=o): A=c[k]; q.append(f"{o}: A {A:.4f}")
            elif x is None: q.append(f"C/A {c[k]/A:+.3f}")
            else: q.append(f"{x} {c[k]/A:+.3f}")
        out.append(f"m={n} "+' '.join(q))
    print(s+'  | '+'; '.join(out)); 
    if verbose:
        for S,n,r in zip(Ss,names,R): print('   residuals/error m='+n,np.round(r[4]/np.sqrt(np.diag(S.V)),1))
    return al,e,ch,dof
def main(argv):
    D=int(argv[0]); o={'tmin':'50','tmax':'1e9','terms':'l,1,k','pw':'.3','obs':'w','ref':''}; fl=set(); files=[]
    for a in argv[1:]:
        if a.startswith('-'):
            k=a[1:].split('='); 
            if len(k)>1: o[k[0]]=k[1]
            else: fl.add(k[0])
        else: files.append(a.split(':',1))
    D_={}; 
    for m,p in files: H,t,a=grlib.load(p); assert int(H['D'])==D; D_[m]=(t,a); print(f"m={m}: L={H['L']} runs {len(a)} times {t[0]:.0f}-{t[-1]:.0f}")
    def go(tag,ms,tmin,tmax,tw,pw,obs,noC=False,tk=None):
        Ss=[Set(*D_[m],obs,tmin,tmax) for m in ms]; T={'w':tw,'k':tk if tk is not None else tw}
        try: return report(Ss,ms,T,pw,tag,noC,float(o['ref']) if o['ref'] else None,'v' in fl)
        except np.linalg.LinAlgError as x: print(tag,'failed',x)
    ms=list(D_); tw=o['terms'].split(',') if o['terms'] else []; tmin=float(o['tmin']); tmax=float(o['tmax']); pw=float(o['pw'])
    if 'all' in fl:
        T3=['l','1','k']; go('primary: w2, t>=50, l,1,k prior .3',ms,50,1e9,T3,.3,'w')
        for m in ms: go(f'  m={m} alone',[m],50,1e9,T3,.3,'w')
        for tm in (32,80,100,160,200): go(f'  t>={tm}',ms,tm,1e9,T3,.3,'w')
        for tx in (2000,3200): go(f'  t<={tx}',ms,50,tx,T3,.3,'w')
        go('  prior .1',ms,50,1e9,T3,.1,'w'); go('  prior 1',ms,50,1e9,T3,1.,'w'); go('  terms l,1 free',ms,50,1e9,['l','1'],0,'w'); go('  terms l,k free',ms,50,1e9,['l','k'],0,'w'); go('  term l free, t>=100',ms,100,1e9,['l'],0,'w'); go('  no term, t>=200',ms,200,1e9,[],0,'w')
        go('  terms l,1,k,q prior .3',ms,50,1e9,T3+['q'],.3,'w'); go('  + slow k^1 prior .3',ms,50,1e9,T3+['s1'],.3,'w'); go('  no constant C (published form)',ms,50,1e9,['l','1'],0,'w',True); go('  no constant, no term, t>=200',ms,200,1e9,[],0,'w',True)
        go('k3 (l,1,k + C3)',ms,50,1e9,T3,.3,'k'); go('k3 (l,1,k,r + C3)',ms,50,1e9,T3+['r'],.3,'k'); go('w2+k3',ms,50,1e9,T3,.3,'wk',False,T3+['r']); go('w2+k3 t>=100',ms,100,1e9,T3,.3,'wk',False,T3+['r'])
    else: go(f"{o['obs']} t>={tmin:.0f} {o['terms']} pw {pw}",ms,tmin,tmax,tw,pw,o['obs'],'C0' in fl)
if __name__=='__main__': main(sys.argv[1:])
