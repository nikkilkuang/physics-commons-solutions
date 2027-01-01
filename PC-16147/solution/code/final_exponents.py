"""Final sector exponents with the rule written down in log.md (2026-12-31 08:11). Not blind at d/R=6 (fits of older lists had been seen), blind at d/R=8 and 10.
usage: final_exponents.py d [Kmax] [--irr A2,E,..] [--json out.json] [--nocorr] [--freeb] [--ext] [--C c1,c2,c3]
 --nocorr: the same rule without the sector correction, for comparison only; --freeb: the same 18 fits with the additive constant b as a free parameter (no use of the sector correction at all); --ext: include the extension files (larger K); --C: other strips than those of the rule"""
import sys, json, argparse, numpy as np
from analyze import *
import fit_all
from fit_all import gather, CHI
from fit_harm import fit_harm, solve
RULE={6:(0.60,0.65,0.70),8:(0.48,0.52,0.56),10:(0.405,0.44,0.47)}
def period_average(k,r,b,P):
    """1+s from averages of ln(rho-b) over full log-periods: all pairs of windows of length P separated by j*P (largest possible j), mean over start points"""
    x=np.log(k); y=np.log(r-b); g=np.linspace(x[0],x[-1],6000); yg=np.interp(g,x,y); I=np.concatenate([[0],np.cumsum((yg[1:]+yg[:-1])/2*np.diff(g))]); av=lambda a:(np.interp(a+P,g,I)-np.interp(a,g,I))/P
    j=int((x[-1]-x[0])/P)-1
    if j<1: return np.nan,np.nan,0
    a=np.linspace(x[0],x[-1]-(j+1)*P,25); s=(av(a+j*P)-av(a))/(j*P); return s.mean(),(s.max()-s.min())/2,j
def run(d,irr,Kmax=1e12,nb=200,freeb=False):
    P=np.log(3)/DH[d]; res=[]; per=[]; nz={}
    for C in RULE[d]:
        for km in (300,1000,3000):
            k,r,n=gather(d,irr,C,km,Kmax)
            if len(k)<16: continue
            if km==300: s,h,j=period_average(k,r,CHI[irr]*(d-2)/(4*np.pi),P); per.append((C,s,h,j)); nz[C]=(int(n.sum()),float(k[0]),float(k[-1]),len(k))
            for J in (2,3): f=fit_harm(k,r,J,d,irr,nb,freeb=freeb); res.append((C,km,J,f['s'],f['sb'],f['rms'],f['r1'],[float(a) for a in f['amp']],f['b']))
    if not res: return None          # no lists for this sector
    v=np.array([x[3] for x in res]); sb=np.array([x[4] for x in res]); out=dict(d=d,irr=irr,s=float(np.median(v)),stat=float(np.median(sb)),syst=float(v.std()),lo=float(v.min()),hi=float(v.max()),nfits=len(v),fits=res,period=per,zeros=nz,b=float(np.median([x[8] for x in res])),blo=float(min(x[8] for x in res)),bhi=float(max(x[8] for x in res))); out['err']=float(np.hypot(out['stat'],out['syst'])); return out
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('d',type=int); ap.add_argument('Kmax',type=float,nargs='?',default=1e12); ap.add_argument('--irr',default='A2,E,T1,T2,A1'); ap.add_argument('--json'); ap.add_argument('--nocorr',action='store_true'); ap.add_argument('--freeb',action='store_true'); ap.add_argument('--ext',action='store_true'); ap.add_argument('--C'); a=ap.parse_args(); fit_all.EXT=a.ext
    if a.C: RULE[a.d]=tuple(float(c) for c in a.C.split(','))
    O={}
    if a.nocorr: CHI.update({k:0 for k in CHI}); print('WITHOUT the sector correction')
    if a.freeb: print('additive constant b FREE in every fit')
    print(f"d/R={a.d}: prediction 1+D_H={1+DH[a.d]:.4f}; posing paper's value {1+{6:.2354,8:.2063,10:.1888}[a.d]:.4f}\n| sector | 1+s | stat | syst | total | range of the 18 fits | (1+s-1-D_H)/total | period averages (C: value+-half range) | zeros, K range at the largest C |\n|---|---|---|---|---|---|---|---|---|")
    for irr in a.irr.split(','):
        o=run(a.d,irr,a.Kmax,freeb=a.freeb)
        if o is None: continue
        O[irr]=o; C=RULE[a.d][-1]; z=o['zeros'].get(C,(0,0,0,0))
        print(f"| {irr} | {1+o['s']:.4f} | {o['stat']:.4f} | {o['syst']:.4f} | {o['err']:.4f} | {1+o['lo']:.4f}-{1+o['hi']:.4f} ({o['nfits']}) | {(o['s']-DH[a.d])/o['err']:+.1f} | "+', '.join(f"{c}: {1+s:.4f}+-{h:.4f} (j={j})" for c,s,h,j in o['period'])+f" | {z[0]}, {z[1]:.3g}-{z[2]:.3g} ({z[3]} pts) |"+(f" b: median {o['b']:+.3f} ({o['blo']:+.3f} to {o['bhi']:+.3f}) |" if a.freeb else ''),flush=True)
    if a.json: json.dump(O,open(a.json,'w'),indent=1)
