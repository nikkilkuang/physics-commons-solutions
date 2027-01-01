"""Check of the two-level analysis (twolevel7.py) without a fit; idea of the reviewer of report M3b1.
At xi=0 the winding number is conserved, and the two lowest levels of the sector of the energy operator do not mix.  At the KT point both belong to one SU(2) quintet; their distance gap0(N) there is the splitting by the lattice.
The basis used for xi>0 (energy level of the Ashkin-Teller line, marginal-operator level) and the basis at xi=0 are related by a permutation of the three SU(2) axes, i.e. a rotation by 120 degrees of the two-dimensional space: the lattice splitting gap0 appears as
  delta = -gap0/2,  2M = (sqrt3/2) gap0,  so  M = (sqrt3/4) gap0(N, T_KT)        (leading order at small xi, no parameter).
With this M the measured distance gap(xi,N) gives delta = +-(gap^2-4M^2)^(1/2) and S = (gap-delta)/2; the sign is that for which delta+gap0/2, the splitting due to the distance from the KT point, continues the values of the rows L>=16 (linear in ln l), where M is small.
usage: twolevel0.py  -> DATA/record7/twolevel0.json, table on stdout"""
import sys,os,json,glob,math
import numpy as np
from atdata import DATA
TKT=.6599; G={}
for g,pat,key,n in (('d','prod/d*_0.0.jsonl','A1','N'),('r','row/r*_0.0.jsonl','p0','L')):
    for f in glob.glob(os.path.join(DATA,pat)):
        q=sorted((d['T'],abs(d[key][1]-d[key][0]) if g=='d' else abs(d[key][2]-d[key][1]),d[n]) for d in map(json.loads,open(f)))
        if len(q)<3 or q[0][2]<8: continue
        T=np.array([a[0] for a in q]); v=[a[1] for a in q]; best=None      # sign of the distance: it increases with T; of the sign patterns with one change of sign take the one with the smallest second difference
        for s in range(len(q)):
            w=np.array([(-1 if i<s else 1)*a for i,a in enumerate(v)]); c=np.polyfit(T-TKT,w,2)
            if best is None or abs(c[0])<best[0]: best=(abs(c[0]),w,c)
        c=best[2]; r=[x for x in np.roots(c) if abs(x.imag)<1e-12 and abs(x.real)<.004]; G[g,q[0][2]]=dict(gap0=float(c[2]),Tcross=float(TKT+min((x.real for x in r),key=abs)) if r else None)
if __name__=='__main__':
    L=json.load(open(os.path.join(DATA,'twolevel.json')))['levels']; O=[]; R2=2**.5
    for xi in (.001,.005):
        base=[(math.log(n),math.sqrt(max(L[f'{xi:g} r {n}']['gap']**2-.75*G['r',n]['gap0']**2,0.))+G['r',n]['gap0']/2) for n in (16,18,20)]; a,b=np.polyfit([x for x,_ in base],[y for _,y in base],1)
        for (g,n),q in sorted(G.items()):
            k=f'{xi:g} {g} {n}'; l=n*R2 if g=='d' else n
            if k not in L or l<15.9: continue
            M=3**.5/4*q['gap0']; gap=L[k]['gap']; d=math.sqrt(max(gap*gap-4*M*M,0.)); s=min((1,-1),key=lambda s:abs(s*d+q['gap0']/2-(a*math.log(l)+b))); d*=s; O.append(dict(xi=xi,g=g,n=n,gap=gap,gap0=q['gap0'],M0=M,M=L[k]['M'],delta0=d,delta=L[k]['delta'],S0=(gap-d)/2,S=L[k]['S'],err=L[k]['err'],real=gap>2*abs(M)))
            o=O[-1]; print(f"xi={xi:g} {g} {n}: gap0={1e5*q['gap0']:.0f}  M={1e5*M:.0f} (two-level fit {1e5*o['M']:.0f})  delta={1e5*d:+.0f} ({1e5*o['delta']:+.0f})  S={1e5*o['S0']:.1f} (fit {1e5*o['S']:.1f} +- {1e5*o['err']:.1f})  difference/error {(o['S0']-o['S'])/o['err']:+.1f}{'' if o['real'] else '  gap<2M'}")
    for (g,n),q in sorted(G.items()): print(f"xi=0, {g} {n}: the two levels cross at T={q['Tcross']}")
    json.dump(dict(levels=O,cross={f'{g} {n}':q['Tcross'] for (g,n),q in G.items()},gap0={f'{g} {n}':q['gap0'] for (g,n),q in G.items()}),open(os.path.join(DATA,'record7/twolevel0.json'),'w'))
