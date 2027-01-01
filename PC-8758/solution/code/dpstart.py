# start-up of the zero-temperature polymer: w2(t) from a flat start against the stationary value of the production runs (burn-in there: 3 L^z).
# usage: dpstart.py run D L sweeps every chains runs (raw files in data/chk/start) | dpstart.py raw (-> data/chk/red/start_d<D>_L<L>.npz) | dpstart.py (table). Runs of 1 January 2027, 06:04 to 06:07 UTC: run 5 16 700 14 16 40; run 6 12 500 10 16 40
import sys,glob,os,subprocess; sys.path.insert(0,'./src')
import numpy as np
from rd import read
O='./data/chk/start'; GEO={(5,16):('2,2,2,2,2',16,3,14),(5,24):('2,2,2,2,2',24,4,16),(6,12):('2,2,2,2,2,2',12,2,8),(6,16):('2,2,2,2,2,2',16,3,16)}
if len(sys.argv)>1 and sys.argv[1]=='raw':
    for D,L in sorted(GEO):
        F=sorted(glob.glob(f'{O}/d{D}_L{L}_*.bin')); X=[]
        for f in F: d,c,a=read(f); X.append(a[:,:,c.index('w2')].T)
        if X: n=min(x.shape[1] for x in X); X=np.concatenate([x[:,:n] for x in X]); np.savez_compressed(f'./data/chk/red/start_d{D}_L{L}.npz',w2=X.astype(np.float32),t=np.arange(1,n+1)*int(d['every'])); print(D,L,X.shape)
    sys.exit()
if len(sys.argv)>1:
    D,L,n,ev,ch,rn=[int(x) for x in sys.argv[2:8]]; s,M,K,n2=GEO[D,L]; os.makedirs(O,exist_ok=True); P=[]
    for c in range(ch):
        cmd=' ; '.join(f'bin2/dp_d{D} -L {L} -s {s} -T 1 -M {M} -K {K} -n2 {n2} -burn 0 -n {n//ev} -every {ev} -noise 3 -seed {860000000+D*10000000+L*100000+4099*(c*rn+r)} -o {O}/d{D}_L{L}_{c*rn+r:04d}.bin > /dev/null' for r in range(rn))
        P.append(subprocess.Popen(['bash','-c',cmd],cwd='.'))
    print('exit codes',sorted({p.wait() for p in P})); sys.exit()
print('| d | L | samples | time since the flat start / L^z | w2 | minus the stationary value | in errors |\n|---|---|---|---|---|---|---|')
for D,L in sorted(GEO):
    p=f'./data/chk/red/start_d{D}_L{L}.npz'
    if not os.path.exists(p): continue
    z=np.load(p); X=z['w2'].astype(float); u=z['t']/L**(2-1/D); z=np.load(f'./data/red/d{D}mdp3_L{L}.npz'); B=z['B'][:,[str(x) for x in z['cols']].index('w2')]; W=z['W']; s=(B*W).sum()/W.sum(); k=len(W); es=np.sqrt(((W*(B-s))**2).sum()*k/(k-1))/W.sum()
    for lo,hi in ((.17,.24),(.45,.55),(.9,1.1),(1.4,1.6),(1.8,2.2),(2.4,2.6),(2.7,3.3),(3.3,4.1),(4.1,5.3)):
        q=(u>=lo)&(u<hi)
        if not q.any(): continue
        y=X[:,q].mean(1); m,e=y.mean(),y.std(ddof=1)/np.sqrt(len(y)); e2=np.hypot(e,es); print(f'| {D} | {L} | {len(X)} | {u[q][0]:.2f} to {u[q][-1]:.2f} | {m:.2f}({100*e:.0f}) | {m-s:+.2f}({100*e2:.0f}) | {(m-s)/e2:+.1f} |')
