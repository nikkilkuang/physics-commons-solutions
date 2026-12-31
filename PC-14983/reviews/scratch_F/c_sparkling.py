import random, sys, importlib.util, os, math, time
here=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('bnet',os.path.join(here,'b_network.py'))
b=importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
from mpmath import mp, mpf, log, exp
mp.dps=9000
l=[float(z) for z in sys.argv[1:4]]; rng=random.Random(3)
net=b.Net(l,0.0,rng); eta=12*max(l); b.prop5(net,eta)
xE=net.g['IS1']
lamg=float(net.lam['S1']*net.lam['S2']*net.lam['M']); lamgp=float(net.lam['S1']*net.lam['S2']*net.lam["M'"])
print('lambda(gamma)',lamg,'lambda(gamma\')',lamgp,'phi',math.log(lamg)/abs(math.log(lamgp)))
def count(eps):
    """number of passages of w (w') before it changes side at S1 (S2); None if it never does within the precision"""
    net.g['IS1']=xE+eps
    n=0;a,x='IS1',mpf(0)
    for _ in range(300):
        if a=='IS1':
            t=x-xE
            if t<=eps: break
            n+=1
        r=net.step(a,x)
        if r[0] in('hit',None): n=('end',r,n);break
        a,x=r
    else: n=('never',n)
    m=0;a,x="S2I'",net.g["S2I'"]     # w' backwards; S2-out is at 0 on S2I'
    # y=eps-t ; w' hits S2-out when it arrives at S2I' with x=0; it changes side when x>=0
    for _ in range(300):
        if a=="S2I'":
            if x>=0: break
            m+=1
        r=net.back(a,x)
        if r[0] in('hit',None): m=('end',r[0],m);break
        a,x=r
    else: m=('never',m)
    return n,m
t0=time.time()
for K in (150,300,600,1200,2400,4800,9600):
    if time.time()-t0>40: break
    e=exp(-mpf(K))
    n,m=count(e)
    print('ln 1/eps',K,'nu',n,'nu\'',m,'| lnln/ln lam:',round(math.log(K)/math.log(lamg),2),round(math.log(K)/abs(math.log(lamgp)),2),' eps<0:',count(-e))
