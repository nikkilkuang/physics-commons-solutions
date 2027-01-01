"""Unbiased activity k(0) and Fano factor F = chi_s(0)/k(0) in the temperature range of arXiv:2305.00219 (T <= 0.05), and the location of the transition line there:
s*_N >= -log(1-r0)/k_N(0) = (r0/k_N(0))(1+O(r0)) exactly (solution.md, (F2)); k changes between s = 0 and s* by a relative amount of order s* F (linear response).
Rejection-free runs; time t_n of blocks of n events; k = n/<t_n>/N, F = n Var(t_n)/<t_n>^2.   usage: k0_lowT.py nproc out.json"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, tens
from multiprocessing import Pool
KER=('cs1','comp5'); TS=(0.05,0.04,0.03,0.025,0.02,0.018,0.015); NB=12; NR=16
def job(a):
    mod,L,T,c=a; rng=np.random.default_rng([int(1e4*T),L,c,77]); N=L*L; sd=lambda:int(rng.integers(1<<62)); n=50*N
    if mod=='scalar':
        s=epm.init_sigma(L,rng); f=lambda T,m:epm.run_ev(L,T,s,sd(),m,'OBc')
    else:
        s=tens.init(L,rng,0.0); f=lambda T,m:tens.ev(L,T,s,sd(),m,KER)
    for x in (0.3,0.1,0.05,0.03,0.02):
        if x>T: f(x,20*N)
    f(T,100*N); return mod,L,T,[f(T,n) for _ in range(NB)]
if __name__=='__main__':
    t0=time.time(); LS=(16,32,64); [epm.G2(L,64,'OBc') for L in LS]; [tens.table(L,*KER) for L in LS]; R={}
    with Pool(int(sys.argv[1])) as p:
        for m,L,T,t in p.imap_unordered(job,[(m,L,T,c) for L in LS for m in ('scalar','tensor') for T in TS for c in range(NR if L<64 else NR//2)]): R.setdefault((m,L,T),[]).append(t)
    out=[]
    for m in ('scalar','tensor'):
        for T in TS:
            for L in LS:
                t=np.array(R[(m,L,T)]); N=L*L; n=50*N; kr=n/N/t.mean(1); k=n/N/t.mean(); ek=kr.std(ddof=1)/len(kr)**.5; F=n*t.var(ddof=1)/t.mean()**2; eF=F*(2/t.size)**.5
                out.append(dict(model=m,T=T,L=L,k0=float(k),ek0=float(ek),F=float(F),eF=float(eF),log10_s_low=float(-1/T/np.log(10)-np.log10(k)))); q=out[-1]; print('%s T=%.3f L=%d k(0)=%.4g(%.1g) F=%.3g(%.1g)  s*>=r0/k(0)=10^%.2f  s*F=10^%.1f'%(m,T,L,k,ek,F,eF,q['log10_s_low'],q['log10_s_low']+np.log10(F)))
    json.dump(out,open(sys.argv[2],'w')); print('%.0fs'%(time.time()-t0))
