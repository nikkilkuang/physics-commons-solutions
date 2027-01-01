"""All lists of semiclassical zeros: strip, runs, windows, zeros, failed windows; totals for the lists used for the results (../data), the wide strips (../data/wide) and the second determinations (../data/second).
Last line: number of pairs of zeros closer than s in the lists of the first two groups. Zeros that repel each other give a number proportional to s^4, double entries would be an excess at small s.
usage: list_summary.py"""
import glob, os, numpy as np
from scipy.spatial import cKDTree
D='../data/'; T={}; S=np.array((1e-4,3e-4,5e-4,7e-4,1e-3,1.5e-3,2e-3,3e-3)); NP=np.zeros(len(S),int); NZ=NL=0
print("| list | C | points | windows | half width | zeros | failed windows | range of k |\n|"+'---|'*8)
for g,name in (('','used for the results'),('wide/','wide strips'),('second/','second determinations')):
    for f in sorted(glob.glob(f'{D}{g}d[0-9]*_*_*.npz'),key=lambda f:(int(os.path.basename(f)[1:].split('_')[0]),os.path.basename(f))):
        q=np.load(f)
        if 'runs' not in q.files or 'half' not in q.files: continue
        R=q['runs']; h=float(q['half']); n=int(round((R[:,1]-R[:,0]).sum()/(2*h))); z=len(q['z']); b=len(q['bad']); t=T.setdefault(name,[0,0,0,0,0,0]); d,irr=os.path.basename(f).split('_')[:2]
        for i,v in enumerate((1,n,z,b)): t[i]+=v
        if R[0,0]>1.2e6: t[4]+=n; t[5]+=z
        if g!='second/': x=q['z']; P=np.c_[x.real-x.real.mean(),x.imag]; p=cKDTree(P).query_pairs(S[-1],output_type='ndarray'); r=np.hypot(*(P[p[:,0]]-P[p[:,1]]).T); NP+=np.array([(r<s).sum() for s in S]); NZ+=z; NL+=1
        print(f"| {f[len(D):-4]} | {float(q['C']):g} | {len(R)} | {n} | {h:g} | {z} | {b} | {R[0,0]:.6g} - {R[-1,1]:.6g} |")
for name,t in T.items(): print(f"{name}: {t[0]} lists, {t[1]} windows, {t[2]} zeros, {t[3]} failed windows; of these above K = 1.2e6: {t[4]} windows, {t[5]} zeros")
print(f"pairs of zeros closer than s in {NL} lists with {NZ} zeros: "+', '.join(f"{n} (s = {s:g})" for n,s in zip(NP,S))+"; the law s^4 with the number below 0.0015 gives "+', '.join(f"{NP[5]*(s/S[5])**4:.1f}" for s in S))
