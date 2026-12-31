# for every branch triple m1<m2<m3<=M: find all (lambda,C) with equal psi on the three branches (multi-start 2D Newton, floating point). usage: d M part nparts
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from branch import *
import itertools
d,M,part,np_=map(int,sys.argv[1:5]); Z=zeros(d,M+1)
for idx,(a,b,c) in enumerate(itertools.combinations(range(1,M+1),3)):
    if idx%np_!=part: continue
    sol=[]
    def F(v):
        l,C=1/(1+np.exp(-v[0])),np.exp(v[1]); S=[sigma(d,Z,m,C,l) for m in (a,b,c)]; p=[psi(d,s,C,l) for s in S]; k=l**2*S[1]**d/S[1]**(d-2)
        return [(p[0]-p[1])*k,(p[1]-p[2])*k]
    for l0 in (.06,.09,.13,.2,.3,.42):
        for c0 in (.02,.06,.15,.3,.6):
            C0=c0*Z[b]**d
            try:
                r,info,ok,_=fsolve(F,[np.log(l0/(1-l0)),np.log(C0)],full_output=True,xtol=1e-13)
                if ok==1 and max(abs(info['fvec']))<1e-9:
                    l,C=1/(1+np.exp(-r[0])),np.exp(r[1])
                    if not any(abs(l-q[0])<1e-7 for q in sol): sol.append((l,C))
            except Exception: pass
    for l,C in sol: print(d,a,b,c,'%.12f %.10f'%(l,C),' '.join('%.10f'%sigma(d,Z,m,C,l) for m in (a,b,c)),flush=True)
    if not sol: print(d,a,b,c,'NONE',flush=True)
