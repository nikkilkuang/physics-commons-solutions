"""Reproduction of all exponents published in Figs. 6, 7 and 8 of the posing paper (arXiv:1008.0718v1): least-squares fits of a k^alpha to N(k), 0 < k <= k_max, d/R = 6, 8 and 10, sectors A1 and A2.
The curves were digitized from the vector PDF files (digitize_fig678.py -> data/posing_paper_fig678_digitized.json).
Printed: published value / same fit to the lists used here, the range of the published exponents, and the median and the largest difference over all points of the published curve."""
import json, numpy as np
from repro_fig6 import fit, D
from analyze import G0
pub=json.load(open(D+'posing_paper_fig678_digitized.json')); CT=(1.1,1.2,1.3,1.4,1.5); A=[]; RNG={}; n=0; BAD={}
print("| d/R | sector | fit range | "+' | '.join(f'C~ = {c:g}' for c in CT)+" | published curve: lowest, highest value | difference over the whole curve: median, largest |\n"+'|---'*(len(CT)+5)+'|')
for d,irr,f in ((6,'A1','fig06a'),(6,'A2','fig06b'),(8,'A1','fig07a'),(8,'A2','fig07b'),(10,'A1','fig08a'),(10,'A2','fig08b')):
    z=np.load(D+f'd{d}_{irr}_full_1e4.npz')['z']
    for K in sorted(pub[f],key=int):
        X,Y=map(np.array,pub[f][K]); o=np.argsort(X,kind='stable'); X,Y=X[o],Y[o]; h=np.array([fit(z,c*G0[d]/2,int(K)) for c in X]); e=abs(h-Y); A+=list(e); n+=1; w=e>.007; BAD.update({(d,irr,K):(int(w.sum()),X[w].min(),X[w].max(),(h-Y)[w].min(),(h-Y)[w].max())} if w.any() else {}); RNG.setdefault((d,irr),[]).extend([Y.min(),Y.max()])
        print(f"| {d} | {irr} | k <= {K} | "+' | '.join(f'{np.interp(c,X,Y):.3f} / {fit(z,c*G0[d]/2,int(K)):.3f}' for c in CT)+f" | {Y.min():.2f}, {Y.max():.2f} | {np.median(e):.4f}, {e.max():.4f} |",flush=True)
A=np.array(A); print(f"{n} curves, {len(A)} points: difference median {np.median(A):.4f}, 99 % below {np.quantile(A,.99):.4f}, largest {A.max():.4f}; published range: "+', '.join(f'd/R = {d} {i}: {min(v):.2f} to {max(v):.2f}' for (d,i),v in RNG.items())+"\ndifference above 0.007: "+'; '.join(f'd/R = {d}, {i}, k <= {K}: {m} points, C~ = {a:.3f} to {b:.3f}, here minus published {s:+.4f} to {t:+.4f}' for (d,i,K),(m,a,b,s,t) in BAD.items()))
