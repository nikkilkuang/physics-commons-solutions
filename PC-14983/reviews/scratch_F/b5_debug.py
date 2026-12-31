import random, sys, importlib.util, os
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('bnet',os.path.join(here,'b_network.py'))
b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
from mpmath import mp, mpf, log, exp
mp.dps=4000
rng=random.Random(3)
for l,mult in (([4.842,0.513,4.261],80),([2.807,0.569,4.519],60),([4.0,2.0,2.95],80)):
    net=b.Net(l,0.002,rng); eta=mult*max(l); b.prop5(net,eta)
    print('l',l,'eta',eta)
    for name,start,back in (('w',('IS1',mpf(0)),False),("w'",("S2I'",net.g["S2I'"]),True)):
        a,x=start; out=[]
        for _ in range(12):
            r=(net.back if back else net.step)(a,x)
            if r[0] in ('hit',None): out.append(r); break
            a,x=r
            # level w.r.t. E or E2/E3 whichever is on the section
            ref={"S2I'":mpf(0),"I'I":net.D("I'","S2I'",'L',-net.g["S2I'"]),'IS1':net.g['IS1'],'S1M':mpf(0),'MI':mpf(0),'IS2':net.g['IS2'],
                 "S1I'":mpf(0),"I'M'":net.g["I'M'"],"M'S2":mpf(0)}[a]
            lev=-net.l[b.line[a]]*log(abs(x-ref))
            out.append((a,'+' if x>ref else '-',float(lev/eta)))
        print(name,out)
