# Prop. 6 (1): random perturbations (all nine gaps) of a point of Sigma in the honest model.
# For every sample: signs of g1..g4, itineraries of the 8 non-free separatrices of S1,S2,M,M'; check the case distinction of the paper
import random, math, mpmath as mp
from honest import *
from honest_run import sample_l
from collections import Counter
mp.mp.dps=400
def gam_side(a,x):  # side of arrow a on which the corner towards x lies
    return side(a,x)
stats=Counter(); bad=0; nS=0
for seed in range(300):
    rng=random.Random(seed); l,mg=sample_l(rng,'bulk'); eta=mp.mpf(max(30/mg,60)); kap=mp.mpf('0.5')
    if eta>200: continue
    m0=Model(l,{v:0 for v in INL},rnd_K(rng,3),eta,kap)
    base=dict(m0.u); 
    for rep in range(40):
        nS+=1
        small=min(abs(v) for v in base.values() if v!=0)
        m0.u={a:base[a]+(mp.mpf(rng.uniform(-1,1))*small*mp.mpf(10)**(-rng.randint(3,20))) for a in base}
        m=m0
        # gaps of E1 (S1->M), E2 (M->..I..->S2 on I->S2), E3 (S1->..I'..->M' on I'->M'), E4 (M'->S2): position of W^u(source)-W^s(target)
        g1=m.u[('S1','M')]; g4=m.u[("M'",'S2')]
        t=m.fwd(('M','I'),m.u[('M','I')]); assert t[0]==('I','S2'); g2=t[1]
        t=m.fwd(('S1',"I'"),m.u[('S1',"I'")]); assert t[0]==("I'","M'"); g3=t[1]
        # interior sides: gamma interior at M: corner (from S1,to I); at S2 (from I, to I'); gamma' interior at M' (from I', to S2); at S2 (from M', to I')
        in1=side(('S1','M'),'I'); in2=side(('I','S2'),"I'"); in3=side(("I'","M'"),'S2'); in4=side(("M'",'S2'),"I'")
        def fw(a,y): return m.fwd(a,y)
        def chk(name,g,inn,arrow,backpath):
            """inner: W^s(target) followed backwards must leave through a free separatrix of the source; outer: W^u(source) leaves via free of target"""
            if g*inn>0:
                a=arrow;y=mp.mpf(0)
                for b in backpath:
                    t=m.bwd(a,y)
                    if t[0]!=b: return False,(name,'inner',t[0],b)
                    if b[0]=='x': return True,None
                    a,y=t
                return True,None
            else:
                t=m.fwd(arrow,g); return t[0]=='free',(name,'outer',t)
        for name,g,inn,arrow,bp in [('g1',g1,in1,('S1','M'),['free']),('g2',g2,in2,('I','S2'),[('M','I'),'free']),('g3',g3,in3,("I'","M'"),[('S1',"I'"),'free']),('g4',g4,in4,("M'",'S2'),['free'])]:
            a=arrow;y=mp.mpf(0); ok=True
            if g*inn>0:
                for b in bp:
                    t=m.bwd(a,y)
                    if t[0]!=b: ok=False;break
                    if b!='free': a,y=t
                stats[(name,'inner: W^s(target) backwards leaves by the free incoming separatrix of the source',ok)]+=1
            else:
                t=m.fwd(arrow,g); ok=(t[0]=='free'); stats[(name,'outer: W^u(source) leaves by the free outgoing separatrix of the target',ok)]+=1
            bad+=not ok
print('perturbed fields',nS,'violations of the case distinction:',bad)
for k in sorted(stats): print(k,stats[k])
