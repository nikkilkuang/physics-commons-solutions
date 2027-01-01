#!/usr/bin/env python3
"""plan step D2 (d = 4, m = 1): widths of the restricted solid-on-solid model with random sequential updates (src/rsq.c) against sublattice updates (data/red_w, as in the other width fits at d = 4) and against the two published fits
 (2000: cond-mat/0005105, Table 2, random sites; 2013: arXiv:1210.2512, Table II). Writes data/rsq/red/d4m1r_L<L>.npz in the format of data/red for src/pubfit4.py.
 usage: rsqtab.py raw   (reads data/rsq/b*_L<L>_*.txt, writes the npz files)    rsqtab.py   (table from the npz files)"""
import sys,glob,re,os,numpy as np
W0='./data/rsq/'
if len(sys.argv)>1 and sys.argv[1]=='raw':
    os.makedirs(W0+'red',exist_ok=True); F={}
    for f in sorted(glob.glob(W0+'b[0-9]_L*_*.txt')): F.setdefault(int(re.search(r'_L(\d+)_',f)[1]),[]).append(f)
    for L,fs in sorted(F.items()):
        R=[]
        for f in fs:
            a=np.array([[float(x) for x in l.split()] for l in open(f) if len(l.split())==6]); R.append(a[:-1] if len(a)>2 and a[-1,0]<.5*a[0,0] else a)
        a=np.concatenate(R); np.savez_compressed(W0+f'red/d4m1r_L{L}.npz',cols=np.array(['w2','w3','w4','P1.0.0.0','v']),B=a[:,1:6],W=a[:,0],runs=len(fs)); print(L,len(fs),'runs',len(a),'blocks')
    sys.exit()
def mean(p,cols):
    z=np.load(p); c=[str(x) for x in z['cols']]; W=z['W']; o=[]
    for q in cols: B=z['B'][:,c.index(q)]; mu=(B*W).sum()/W.sum(); n=len(W); o.append((mu,np.sqrt(((W*(B-mu))**2).sum()*n/(n-1))/W.sum()))
    return o
f2000=lambda L:.170*L**(2*.255)*(1+.37*L**-.98); f2013=lambda L:.171*L**(2*.2537)*(1+.37*L**-1.11)
print('| L | w2, random sites | w2, sublattices | ratio of w2 | random sites / fit of 2000 | random sites / fit of 2013 | sublattices / fit of 2000 | sublattices / fit of 2013 |\n|---|---|---|---|---|---|---|---|')
g=lambda a,b:f'{a:.4f}({1e4*b:.0f})'; C=('w2','w3','w4'); X=[]; w34=[]
for L in (8,12,16,24,32):
    p=W0+f'red/d4m1r_L{L}.npz'
    if not os.path.exists(p): continue
    r=mean(p,C); s=mean(f'./data/red_w/d4m1_L{L}.npz',C); q=[(a/b,abs(a/b)*np.hypot(ea/a,eb/b)) for (a,ea),(b,eb) in zip(r,s)]; X.append((L,)+q[0]); w34.append(f'L = {L}: '+', '.join(g(*v) for v in q[1:])); h=lambda v,f:g(v[0][0]/f(L),v[0][1]/f(L))
    print(f'| {L} | {r[0][0]:.5f}({1e5*r[0][1]:.0f}) | {s[0][0]:.5f}({1e5*s[0][1]:.0f}) | '+g(*q[0])+f' | {h(r,f2000)} | {h(r,f2013)} | {h(s,f2000)} | {h(s,f2013)} |')
print('\nratios of w3 and w4: '+'; '.join(w34))
X=np.array(X); L,y,e=X.T; w=1/e**2; m=(w*y).sum()/w.sum(); print(f'ratio of w2 constant: {m:.4f}({1e4*w.sum()**-.5:.0f}), chi^2 {(w*(y-m)**2).sum():.1f} for {len(y)-1}')
for p in (1.,1.5):
    A=np.array([np.ones(len(L)),L**-p]).T; N=A.T@(A*w[:,None]); b=np.linalg.solve(N,A.T@(w*y)); V=np.linalg.inv(N); print(f'ratio = r + c L^-{p}: r = {b[0]:.4f}({1e4*V[0,0]**.5:.0f}), c = {b[1]:+.3f}({1e3*V[1,1]**.5:.0f}), chi^2 {(w*(y-A@b)**2).sum():.1f} for {len(y)-2}')
