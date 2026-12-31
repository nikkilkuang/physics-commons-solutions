"""The 20 held-out background events above the 1e-5 threshold (v5 ensemble of the trial seeds): objects after cleaning, soft term, leading classes."""
import sys;sys.path.insert(0,'/workspace/code')
import numpy as np, torch, data, synth, cmp2
torch.set_num_threads(2)
rs=['D1v5-w-s1000','D1v5-w-s1001','D1v5-w-s1002'];L=sum(np.load(f'/workspace/runs/{r}/logr.npz')['bkg'].astype(np.float64) for r in rs)/3
s=cmp2.lse(L,np.zeros(8),.5);o=np.argsort(-s)[:200];x=np.load('ho_bkg.npy',mmap_mode='r');X=torch.from_numpy(np.array(x[o]));c=data.clean(X);sf=synth.Synth._soft(c);sf=torch.sqrt((sf**2).sum(1))
cls='A1,A2,A3,O2,O3,S,K,V'.split(',')
for k in range(20):
    e=c[k];f=lambda a,b:' '.join(f'({e[3*i]:.0f},{e[3*i+1]:.1f},{e[3*i+2]:.1f})' for i in range(a,b) if e[3*i]>0)
    print(f'{s[o[k]]:.2f} MET {e[0]:.0f} soft {sf[k]:.0f} | e {f(1,5)} | mu {f(5,9)} | jets {f(9,19)} | '+' '.join(f'{n}:{v:.1f}' for n,v in zip(cls,L[o[k]])))
print('soft term of the top 200: median %.0f, 90 %% %.0f; all held-out: '%(sf.median(),sf.quantile(.9)),end='');A=data.clean(torch.from_numpy(np.array(x[:200000])));q=synth.Synth._soft(A);q=torch.sqrt((q**2).sum(1));print('median %.0f, 90 %% %.0f'%(q.median(),q.quantile(.9)))
