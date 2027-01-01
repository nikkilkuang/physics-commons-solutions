"""Close pairs of zeros in the duplicate test of zeros.py (_merge). Positions of one zero from two expansion points differ by 1e-7 to 1e-3. Here the two positions of a real close pair get random errors of up to 1e-4, 3e-4 or 1e-3,
and _merge must return both true zeros. The same with double entries (four positions for the two zeros). Counted: right; wrong, but the number is not 2, so that the comparison with the winding number notices it; wrong with the right number.
usage: test_pairs.py [trials]"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys, numpy as np, zeros
from scipy.spatial import cKDTree
from semiop import SemiOp
from close_pairs import zero
N=int(sys.argv[1]) if len(sys.argv)>1 else 30; rng=np.random.default_rng(1); E=(1e-4,3e-4,1e-3); tot=np.zeros((len(E),3),int)
print(f"right / wrong, noticed by the count / wrong, not noticed; {2*N} trials each (half of them with double entries)\n| list | k | distance of the pair | eigenvalues | "+' | '.join(f'errors up to {e:g}' for e in E)+" |\n|"+'---|'*(len(E)+4))
for name,mqn in (('d10_T2_ext_6_7',(5,1,4)),('d10_T2_log_5_6',(4,1,4)),('d10_A2_ext_6_7',(5,1,4)),('d8_E_log_5_6',(4,1,4))):
    q=np.load(f'../data/{name}.npz'); z=q['z']; P=np.c_[z.real,z.imag]; s,j=cKDTree(P).query(P,k=2); i=int(np.argmin(s[:,1])); za,zb=z[i],z[j[i,1]]; c=(za+zb)/2; S=SemiOp(float(q['d']),*mqn)
    mu,A=zeros.reduced_block(S,str(q['irr']),c,0.7); lb=S.lmean; T=np.array([zero(A,lb,x-c) for x in (za,zb)]); D=abs(T[0]-T[1]); R=np.zeros((len(E),3),int)
    for n,e in enumerate(E):
        for copies in (1,2):
            for _ in range(N):
                x=np.concatenate([T+e*rng.uniform(0,1,2)*np.exp(2j*np.pi*rng.uniform(0,1,2)) for _ in range(copies)]); y=zeros._merge(x[rng.permutation(len(x))],zeros.PAIR,A,lb,lambda x:True,lambda x:False)
                R[n,0 if len(y)==2 and max(abs(T[:,None]-y[None]).min(1))<1e-8 else 1 if len(y)!=2 else 2]+=1
    tot+=R; print(f"| {name} | {c.real:.4f} | {D:.2e} | {len(mu)} | "+' | '.join('/'.join(map(str,r)) for r in R)+" |",flush=True)
print("| all | | | | "+' | '.join('/'.join(map(str,r)) for r in tot)+" |"); sys.exit(int(tot[:,2].sum()>0))
