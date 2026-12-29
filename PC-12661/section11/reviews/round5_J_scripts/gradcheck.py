import subprocess,sys,numpy as np,types
src=open('markov_interior2.py').read().split("t0=time.time(); best=None")[0]
for what in ('max','zbar','crit','b22_1.3'):
    sys.argv=['x','30','7',what,'1']; ns={}; exec(compile(src,'m','exec'),ns)
    rng=np.random.default_rng(3); x=rng.uniform(-5,1,ns['nc']+ns['M']); J,G=ns['obj'](x); G=np.asarray(G); err=0; sc=np.abs(G).max()
    for i in rng.integers(0,len(x),25):
        e=np.zeros_like(x); e[i]=1e-5; d=(ns['obj'](x+e)[0]-ns['obj'](x-e)[0])/2e-5; err=max(err,abs(d-G[i]))
    print(what,"value",-J,"largest gradient error / largest gradient",err/sc)
