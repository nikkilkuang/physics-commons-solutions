# the logged parameter boxes of inner.cpp tile [0,1]x[0,1/4] exactly (rational arithmetic), none is open; the logged tasks of outer.cpp are all different and all proved
# usage: check_tiling.py ; reads results/*.log of run_all.sh
import re
from fractions import Fraction as Q
for f in ("inner.log","inner_fine.log"):
    n=dict.fromkeys("PXFS",0); B=[]
    for l in open("results/"+f):
        t=l.split()
        if t and t[0] in n and len(t)>=5:
            n[t[0]]+=1
            if t[0] in "PX": B.append(tuple(Q(float(x)) for x in t[1:5]))
    ks=sorted({b[0] for b in B}|{b[1] for b in B}); ps=sorted({b[2] for b in B}|{b[3] for b in B}); ki={v:i for i,v in enumerate(ks)}; pi={v:i for i,v in enumerate(ps)}; c={}
    for a,b,p,q in B:
        for i in range(ki[a],ki[b]):
            for j in range(pi[p],pi[q]): c[i,j]=c.get((i,j),0)+1
    whole=(ks[0],ks[-1],ps[0],ps[-1])==(0,1,0,Q(1,4)) and len(c)==(len(ks)-1)*(len(ps)-1) and max(c.values())==1 and sum((b-a)*(q-p) for a,b,p,q in B)==Q(1,4)
    print(f,"proved",n["P"],"no admissible parameter",n["X"],"open",n["F"],"halved",n["S"],"- exact tiling of [0,1]x[0,1/4]:",whole)
for f,N in (("outer_p0-0.2.log",32*16*16),("outer_p0.2-0.25.log",32*20*16),("outer_x_p0.2-0.25.log",45*23*21),("outer_xi_p0.12-0.25.log",37*41*15)):
    T=[l for l in open("results/"+f) if l.startswith("T ")]; d=max(int(re.search(r"depth (\d+)",l).group(1)) for l in T)
    print(f,"tasks",len(T),"of",N,"different",len({l.split(":")[0] for l in T}),"proved",sum(": proved" in l for l in T),"open",sum(": NOT" in l for l in T),"max depth",d)
