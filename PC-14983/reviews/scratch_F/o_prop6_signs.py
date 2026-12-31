# Prop. 6 (1): enumerate all 3^5 sign patterns of (g1,g2,g3,g4,eps) near a point of Sigma in my own network model
# (left/right rules derived by hand in b_network.py).  For each pattern: find all connections between the six saddles
# by following the ten used outgoing separatrices, and decide membership in D, C and (F1)-(F4).
import random, sys, itertools, time, os, importlib.util
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('bnet',os.path.join(here,'b_network.py'))
b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
from mpmath import mp, mpf, exp
mp.dps=1500; TOL=mpf(10)**(-1450)
def follow(net,a,n):
    x=mpf(0)
    for _ in range(n):
        v=b.arrows[a][1]; xi=x-net.g[a]
        if abs(xi)<TOL: return ('hit',v)
        L,R=b.rule[(v,a)]
        if xi>0:
            if not L: return ('leaves',None)
            a,x=L,net.D(v,a,'L',xi)
        else:
            if not R: return ('leaves',None)
            a,x=R,-net.D(v,a,'R',-xi)
        if abs(x)<TOL: return ('underflow',a)
    return ('stays',None)
def inD(conn):
    V=['M','S1','I',"I'",'S2',"M'"]
    for s1,s2 in itertools.permutations(V,2):
        ms=[m for m in V if m not in (s1,s2) and (s1,m) in conn and (m,s2) in conn]
        if len(ms)>=2: return True,(s1,s2,tuple(ms))
    return False,None
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1); t0=time.time(); npt=0;stats={'patterns':0,'D':0,'C':0}
viol=[]
while time.time()-t0<45 and npt<int(sys.argv[2]) :
    while True:
        l=[rng.uniform(1,3) for _ in range(3)]
        if l[2]**2>1.3*l[0]*l[1] and l[0]**2>1.3*l[1]*l[2]: break
    net=b.Net(l,0.002,rng); b.prop5(net,12*max(l)); base=dict(net.g); npt+=1
    for pat in itertools.product((-1,0,1),repeat=5):
        d=[s*exp(-mpf(rng.uniform(60,250))) for s in pat]
        net.g=dict(base); net.g['S1M']+=d[0]; net.g['IS2']+=d[1]; net.g["I'M'"]+=d[2]; net.g["M'S2"]+=d[3]; net.g['IS1']+=d[4]
        conn=set()
        for a in b.arrows:
            r=follow(net,a,13)
            if r[0]=='hit': conn.add((b.arrows[a][0],r[1]))
        D,which=inD(conn); stats['patterns']+=1
        if D: stats['D']+=1
        if D!=(pat[:4]==(0,0,0,0)): viol.append(('D',l,pat,conn))
        if D and which[:2]!=('S1','S2'): viol.append(('names',which))
        if D and (('S2','S1') in conn)!=(pat[4]==0): viol.append(('C',l,pat,conn))
        if D and ('S2','S1') in conn: stats['C']+=1
        for (u,v) in conn:
            if v=='I' and u!='I': viol.append(('F1',pat,u,v))
            if u=="I'" and v!="I'": viol.append(('F3',pat,u,v))
print('base points',npt,stats,'violations',len(viol),'time %.1f'%(time.time()-t0)); print(viol[:5])
