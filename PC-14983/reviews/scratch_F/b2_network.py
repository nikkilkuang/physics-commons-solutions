# refined run: stop when the distance to E falls below the working precision
import random, sys
import importlib.util, os
spec=importlib.util.spec_from_file_location('bnet',os.path.join(os.path.dirname(os.path.abspath(__file__)),'b_network.py'))
b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
from mpmath import mp, mpf, log, exp
mp.dps=2500
floor_=mpf(10)**(-1500)
def run(net,start,back,maxn=400):
    """follow; record the distances to E on S2I' (forward) or IS1 (backward) until floor_"""
    a,x=start; seq=[a]; d=[]
    for _ in range(maxn):
        r=(net.back if back else net.step)(a,x)
        if r[0] in ('hit',None): return seq,d,r[0] if r[0] else 'left'
        a,x=r; seq.append(a)
        if (not back and a=="S2I'"): d.append(x)
        if (back and a=='IS1'): d.append(net.g['IS1']-x)
        if d and abs(d[-1])<floor_: return seq,d,'floor'
    return seq,d,'maxn'
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 7)
bad=0;cnt=0;mult=float(sys.argv[2]) if len(sys.argv)>2 else 80
import time; t0=time.time()
while time.time()-t0<45 and cnt<400:
    while True:
        l=[rng.uniform(0.5,5) for _ in range(3)]
        if l[2]**2>1.05*l[0]*l[1] and l[0]**2>1.05*l[1]*l[2]: break
    net=b.Net(l,0.002,rng); b.prop5(net,mult*max(l))
    seq,d,end=run(net,('IS1',mpf(0)),False)
    ok1= end in('floor','maxn') and all(t>0 for t in d) and all(d[i+1]<d[i] for i in range(len(d)-1)) and seq[:6]==['IS1','S1M','MI','IS2',"S2I'","I'I"] and set(seq)=={'IS1','S1M','MI','IS2',"S2I'","I'I"}
    seq2,d2,end2=run(net,('IS2',mpf(0)),False)
    ok2= end2=='maxn' and set(seq2)<={'IS2',"S2I'","I'I"}
    seq3,d3,end3=run(net,("S2I'",net.g["S2I'"]),True)
    ok3= end3 in('floor','maxn') and all(t>0 for t in d3) and all(d3[i+1]<d3[i] for i in range(len(d3)-1)) and set(seq3)=={"S2I'","M'S2","I'M'","S1I'",'IS1',"I'I"}
    seq4,d4,end4=run(net,("S1I'",net.g["S1I'"]),True)
    ok4= end4=='maxn' and set(seq4)<={"S1I'",'IS1',"I'I"}
    cnt+=1
    if not(ok1 and ok2 and ok3 and ok4):
        bad+=1; print('FAIL l=',[round(t,3) for t in l],ok1,ok2,ok3,ok4,end,end2,end3,end4,len(d),len(d3),'coeffs',round(l[2]/l[1]-1,3),round(l[2]**2/(l[0]*l[1])-1,3),round(l[0]/l[1]-1,3),round(l[0]**2/(l[1]*l[2])-1,3))
print('trials',cnt,'failures',bad)
