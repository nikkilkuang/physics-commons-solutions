from s13_onehole import *
for m in (1e-3,1e-4,1e-5,1e-6):
    print('m=%.0e'%m,' '.join('(deg %d, %d el/log-unit): %.2e'%(d,int(n),run(1,'even',m,-0.5,nper=n,deg=d)[0][0]) for d,n in ((6,7.),(8,14.),(8,24.))),flush=True)
