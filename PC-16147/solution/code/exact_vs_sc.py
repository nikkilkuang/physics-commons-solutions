"""exact minus semiclassical positions, all matched poles: k*Re(diff), k*Im(diff) by range of k, and counts at several C.
usage: exact_vs_sc.py d [folder, default ../data]  (uses all data/exact_d{d}_* files with the complete semiclassical list or the scref_* reference near high k)
Semiclassical zeros without partner are listed only if they lie more than 0.05 inside the window."""
import sys, glob, os, numpy as np
from cmp_lists import match
d=sys.argv[1]; D=os.path.join(sys.argv[2],'') if len(sys.argv)>2 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data',''); tot=[0,0,0]
for f in sorted(glob.glob(D+f'exact_d{d}_*.npz')):
    q=np.load(f); irr=str(q['irr']); k0,k1=float(q['k0']),float(q['k1']); e=q['z']; ref=D+f'scref_d{d}_{irr}_{k0:g}.npz'; full=sorted(glob.glob(D+f'd{d}_{irr}_full_*.npz')); g=ref if os.path.exists(ref) and k0>0 else (full[0] if full else None)
    if g is None: print(os.path.basename(f),'no semiclassical list yet'); continue
    s=np.load(g)['z']; s=s[(s.real>k0-0.4)&(s.real<=k1+0.4)]; i,j,D0=match(e,s,0.25 if k0==0 else 0.05); dz=e[i]-s[j]; k=e[i].real; C=float(q['C']); ue=[x for n,x in enumerate(e) if n not in set(i)]; us=[x for n,x in enumerate(s) if n not in set(j) and k0+0.05<x.real<=k1-0.05]
    tot[0]+=len(e); tot[1]+=len(i); print(f"{os.path.basename(f)}: {len(e)} exact, matched {len(i)}, median k|diff|={np.median(k*abs(dz)):.3f}; unmatched exact {np.round(ue,3).tolist()}, semiclassical {np.round(us,3).tolist()}  [{os.path.basename(g)}]")
    for a,b in ((0,5),(5,20),(20,50),(50,100),(100,200),(400,3000)):
        m=(k>a)&(k<=b)
        if m.sum(): print(f"     {a:4d}<k<={b:<4d} n={m.sum():3d}  k*Re diff: median {np.median(k[m]*dz[m].real):+.3f} [{(k[m]*dz[m].real).min():+.3f},{(k[m]*dz[m].real).max():+.3f}]   k*Im diff: median {np.median(k[m]*dz[m].imag):+.3f}, median |.| {np.median(abs(k[m]*dz[m].imag)):.3f}, max |.| {abs(k[m]*dz[m].imag).max():.3f}")
print('total exact poles',tot[0],'matched',tot[1])
