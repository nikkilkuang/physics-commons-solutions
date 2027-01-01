import sys; sys.dont_write_bytecode=True
sys.path.insert(0,'scratch/review9c/solution/code')
import numpy as np
from gg_entropy import kerr,sstar
# sample of check_prop6.py: which holes are in it?
g=np.random.default_rng(6); n=400000; r=10**g.uniform(-2,1.5,n); ea,eb=10**g.uniform(-4,0,n),10**g.uniform(-4,0,n); a,b=(1-ea)*g.choice([-1,1],n),(1-eb)*g.choice([-1,1],n)
E,Ja,Jb,Sc,Tc,Oa,Ob=kerr(r,abs(a),abs(b),ea,eb)
ok=(Tc>0)&(abs(Oa)<=1)&(abs(Ob)<=1)
print('holes passing',ok.sum(),'min r',r[ok].min(),'r quantiles 0.1%,1%,5%',np.quantile(r[ok],[.001,.01,.05]),'number with r<0.5',(ok&(r<.5)).sum(),'r<0.7',(ok&(r<.7)).sum(),'r<1',(ok&(r<1)).sum())
print('T range',Tc[ok].min(),Tc[ok].max(),' max|Oa|',Oa[ok].max(), 'fraction 1-|Oa|<1e-3:',np.mean((1-Oa[ok])<1e-3))
