"""brute-force S* (Nelder-Mead over all Kerr-AdS5 seeds) for the largest ratios and a random sample; counts of stored records"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from own import *
OUT=sys.argv[2]; rng=np.random.default_rng(5)
for fn in ('rings_own.json','sats_own.json'):
    A=[dict(r,t=t) for t,L in json.load(open(OUT+'/'+fn)).items() for r in L]; A.sort(key=lambda r:-r['ratio']); S=A[:6]+[A[i] for i in rng.choice(len(A),30,replace=False)]; w=[]
    for r in S: b=brute(r['d'],r['J1'],abs(r['J2']),3); w.append(b/r['Sst']-1)
    print(fn,'brute/own-1: min %.1e max %.1e'%(min(w),max(w)),'top6',['%.1e'%v for v in w[:6]],'phases of all',{p:sum(r['phase']==p for r in A) for p in (0,1,2)})
