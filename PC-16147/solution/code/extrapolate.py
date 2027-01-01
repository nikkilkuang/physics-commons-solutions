"""Out-of-sample test of the growth law with the extension lists. The model density (section 6.1, constant b fixed at the prediction) is fitted for K <= 1.15e6 only and then
compared with the counts in the new windows, K = 1.27e6 - 1.15e7 (for T1 and T2 at d/R = 6 up to 4.85e6). (a) exponent fitted (the 18 fits of the rule); (b) exponent held at a given value, only the amplitude and the
harmonics fitted: 1+d_H, neighbouring values, and the value of the posing paper. Printed: observed/predicted density in the new decade (mean of the logarithm over the
windows; median over the 18 fits, range in brackets) and the scatter of the single windows about their mean.     In the sums T1+T2 and A2+T2 the sector
constant cancels; there b = 0 whatever the constant is.     Below the table: the single windows against the prediction with the exponent 1+d_H (summary and list).     With --freeb the constant is a free parameter in all these fits (the variant that defines the quoted errors).
In (b) the squares of the relative deviations density/model - 1 are minimized, because this problem is linear; with --log the squares of ln(density) - ln(model) are minimized instead, as in (a) and in the rule.
usage: extrapolate.py d [--irr A2,E,T1,T2,T1+T2,A2+T2] [--freeb] [--log] [--fit 1.2e6] [--new 1.2e6,1.2e7]     --fit: upper end of the fitted range, --new: range of the new windows"""
import argparse, glob, numpy as np
from scipy.optimize import least_squares
import fit_all
from analyze import *
from fit_all import gather, CHI
from fit_harm import design, solve
from final_exponents import RULE
OLD={6:.2354,8:.2063,10:.1888}
def rho(d,irr,C,km,Kx):
    """density of one sector or of a sum of sectors on the common grid (as far as all of them reach)"""
    g=[gather(d,i,C,km,Kx) for i in irr.split('+')]; n=min(len(x[0]) for x in g); g=[[y[:n] for y in x] for x in g]; k=g[0][0]; assert all(np.allclose(x[0],k,rtol=1e-3) for x in g); return k,sum(x[1] for x in g),sum(x[2] for x in g)
LOG=False
def logfit(X,c,b,y):
    """Gauss-Newton iteration from the relative least-squares solution c to the minimum of sum (ln(X c + b) - y)^2"""
    if not LOG: return c
    q=lambda c:np.sum((np.log(X@c+b)-y)**2)
    for _ in range(200):
        f=X@c+b; h=np.linalg.lstsq(X/f[:,None],np.log(f)-y,rcond=None)[0]; t=1.
        while t>1e-6 and ((X@(c-t*h)+b).min()<=0 or q(c-t*h)>q(c)): t/=2
        if t<=1e-6 or np.abs(X@h/f).max()<1e-12: break
        c=c-t*h
    return c
def fixed(k,y,J,P,b,s,freeb=False):
    """amplitude and harmonics (and the constant, if freeb) at a fixed exponent s (linear in all parameters)"""
    if freeb:
        D=lambda q:np.hstack([q[:,None]**s*np.hstack([np.ones((len(q),1)),design(np.log(q),J,P)]),np.ones((len(q),1))]); X=D(k); n=k[0]**s; X[:,:-1]/=n; w=np.exp(-y)
        for _ in range(3): c=np.linalg.lstsq(X*w[:,None],np.exp(y)*w,rcond=None)[0]; w=1/(X@c)
        c=logfit(X,c,0.,y)
        return lambda q:D(q)[:,:-1]@c[:-1]/n+c[-1]
    X=k[:,None]**s*np.hstack([np.ones((len(k),1)),design(np.log(k),J,P)]); w=np.exp(-y)
    for _ in range(3): c=np.linalg.lstsq(X*w[:,None],(np.exp(y)-b)*w,rcond=None)[0]; f=X@c+b; w=1/f           # relative least squares
    c=logfit(X,c,b,y)
    return lambda q:q[:]**s*(np.hstack([np.ones((len(q),1)),design(np.log(q),J,P)])@c)+b
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('--irr',default='A2,E,T1,T2,T1+T2,A2+T2'); ap.add_argument('--freeb',action='store_true'); ap.add_argument('--log',action='store_true'); ap.add_argument('--fit',type=float,default=1.2e6); ap.add_argument('--new',default='1.2e6,1.2e7'); a=ap.parse_args(); d=a.d; LOG=a.log; N0,N1=[float(x) for x in a.new.split(',')]; g3=lambda x:f'{x:.3g}'.replace('e+0','e'); P=np.log(3)/DH[d]; S=[('1+s = %.4f (1+d_H)'%(1+DH[d]),DH[d]),('%.3f'%(1+DH[d]-.02),DH[d]-.02),('%.3f'%(1+DH[d]+.02),DH[d]+.02),('%.4f (posing paper)'%(1+OLD[d]),OLD[d])]
    print(f"d/R={d}: observed/predicted density for {g3(N0)} < K < {g3(N1)}, fits on K <= {g3(a.fit/1.2*1.15)}{', constant free in all fits' if a.freeb else ''}{', fits at fixed exponents with least squares of the logarithm' if a.log else ''}\n| sector | exponent fitted | "+' | '.join(n for n,_ in S)+" | scatter of the single points | new points, zeros, largest K |\n|"+'---|'*(len(S)+4))
    single=[]
    for irr in a.irr.split(','):
        if not all(glob.glob(DATA+f'd{d}_{i}_ext_*.npz') for i in irr.split('+')): continue
        b=sum(CHI[i] for i in irr.split('+'))*(d-2)/(4*np.pi); R={n:[] for n in ('fit',)+tuple(n for n,_ in S)}; sc=[]; W=[]
        for C in RULE[d]:
            for km in (300,1000,3000):
                fit_all.EXT=a.fit>1.3e6; k,r,_=rho(d,irr,C,km,a.fit); fit_all.EXT=True; K,Rn,nn=rho(d,irr,C,km,N1); new=K>N0; K,Rn,nn=K[new],Rn[new],nn[new]
                for J in (2,3):
                    y=np.log(r); p,_,_=solve(k,y,J,P,b,freeb=a.freeb); pr=np.exp(p[0]+p[1]*(np.log(K)-np.log(k).mean()))*(1+design(np.log(K),J,P)@p[2:2+2*J])+(p[-1] if a.freeb else b); e=np.log(Rn/pr); R['fit'].append(e.mean()); sc.append(e.std())
                    for n,s in S: u=np.log(Rn/fixed(k,y,J,P,b,s,a.freeb)(K)); R[n].append(u.mean()); W+=[u] if n==S[0][0] else []
        q=lambda v:f"{np.exp(np.median(v)):.3f} ({np.exp(min(v)):.3f}-{np.exp(max(v)):.3f})"
        kx=f"{K[-1]:.3g}".replace('e+0','e')
        print(f"| {irr} | {q(R['fit'])} | "+' | '.join(q(R[n]) for n,_ in S)+f" | {100*np.median(sc):.1f} % | {len(K)}, {int(nn.sum())}, {kx} |",flush=True)
        w=100*(np.exp(np.median(W,0))-1); h=len(w)//2; single.append(f"{irr}: {(w<0).sum()} of {len(w)} windows below the prediction, lowest {w.min():+.1f} %, highest {w.max():+.1f} %; mean of the lower half of the new range {w[:h].mean():+.1f} %, of the upper half {w[h:].mean():+.1f} %; mean by strip, C = {', '.join(f'{c:g}: {100*(np.exp(np.median([u.mean() for u in W[6*i:6*i+6]]))-1):+.1f} %' for i,c in enumerate(RULE[d]))}\n   deviation of every window in %, K: "+', '.join(f'{g3(k)}: {x:+.1f}' for k,x in zip(K,w)))
    print(f"single windows, exponent {1+DH[d]:.4f} (1+d_H), median of the 18 fits:\n"+'\n'.join(single))
