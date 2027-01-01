#!/usr/bin/env python3
"""local exponents of the surface width, alpha_w = ln[w2(L2)/w2(L1)]/(2 ln(L2/L1)), for the main models (finding B1 of the full review: the width of m = 1 at d = 4 has local exponents at or above 1/4, although the direction-averaged low modes have not).
 w2 = weighted mean of the block means in data/red_w (all runs of a set; data/red where there is no such file); error: scatter of the block means. published fit of arXiv:1210.2512: w2 = A L^(2 alpha)(1 + B L^-omega), alpha = 0.2537, omega = 1.11, B from Table II.
 usage: widthexp.py > solution/tables/widthexp.txt"""
import os,json,re,numpy as np
R='./data/red/'; RW='./data/red_w/'; J={}; P={4:[(24,48),(32,64),(48,96),(64,96),(64,128),(96,128),(96,192)],5:[(16,32),(24,48),(32,64),(48,64)],6:[(12,24),(16,32),(24,32),(24,48),(32,48)]}
def w2(d,m,L):
    f=next((q for q in (RW+f'd{d}m{m}_L{L}.npz',R+f'd{d}m{m}_L{L}.npz') if os.path.exists(q)),None)
    if f is None: return None
    z=np.load(f,allow_pickle=False)
    c=[str(x) for x in z['cols']]; x=z['B'][:,c.index('w2')]; w=z['W'].astype(float); mu=(x*w).sum()/w.sum(); n=len(x); e=np.sqrt(((w*(x-mu))**2).sum())/w.sum()*np.sqrt(n/(n-1)); return mu,e
print('| d | model | L1 -> L2: local exponent of the width |\n|---|---|---|')
for d in P:
    for m in (1,0):
        o=[]
        for a,b in P[d]:
            A,B=w2(d,m,a),w2(d,m,b)
            if A is None or B is None: continue
            c=2*np.log(b/a); v,e=np.log(B[0]/A[0])/c,np.hypot(A[1]/A[0],B[1]/B[0])/c; o.append(f'{a} -> {b}: {v:.4f}({1e4*e:.0f})'); J.setdefault(f'd{d}m{m}',{}).update({f'e{a}_{b}':v,f's{a}_{b}':e,f'd{a}_{b}':1e4*e})
        print(f'| {d} | m = {m} | '+'; '.join(o)+' |')
print('\nSingle modes with k <= 0.8 at the smaller size, same pairs of sizes (data/red): number of local exponents, number above 1/d, number above 1/d by more than 2 of their errors, and the largest one with an error below 0.004 (d = 4), 0.007 (d = 5) or 0.013 (d = 6)\n\n| d | model | number | above 1/d | by more than 2 errors | largest one: mode n, sizes, value |\n|---|---|---|---|---|---|')
def modes(d,m,L):
    try: z=np.load(R+f'd{d}m{m}_L{L}.npz',allow_pickle=False)
    except FileNotFoundError: return {}
    w=z['W'].astype(float); o={}
    for i,c in enumerate(str(x) for x in z['cols']):
        if re.fullmatch(r'P\d+(\.\d+)*',c):
            x=z['B'][:,i]; mu=(x*w).sum()/w.sum(); n=len(x); o[tuple(int(v) for v in c[1:].split('.'))]=(mu,np.sqrt(((w*(x-mu))**2).sum())/w.sum()*np.sqrt(n/(n-1)))
    return o
for d in P:
    for m in (1,0):
        n=u=s2=0; best=None
        for a,b in P[d]:
            A,B=modes(d,m,a),modes(d,m,b)
            for v in A:
                q=sum(t*t for t in v)
                if v not in B or q==0 or 2*np.pi*q**.5/a>.8: continue
                c=2*np.log(b/a); y,e=np.log(B[v][0]/A[v][0])/c,np.hypot(A[v][1]/A[v][0],B[v][1]/B[v][0])/c; n+=1; u+=y>1/d; s2+=y>1/d+2*e
                if e<{4:.004,5:.007,6:.013}[d] and (best is None or y>best[0]): best=(y,e,v,a,b)
        J[f'd{d}m{m}'].update(modes=n,above=u,above2=s2,mmax=best[0],emax=best[1],emaxd=1e3*best[1]); print(f"| {d} | m = {m} | {n} | {u} | {s2} | ({','.join(map(str,best[2]))}), {best[3]} -> {best[4]}: {best[0]:.4f}({1e4*best[1]:.0f}) |")
json.dump(J,open('./solution/tables/headline_wexp.json','w'),indent=1,default=float)
