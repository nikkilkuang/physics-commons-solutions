import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np, warnings; warnings.filterwarnings('ignore')
import scan_thin_saturn as st
from gg_entropy import kerr,delta,_bh
ix={k:i for i,k in enumerate(st.NAMES)}
# (1) location of the maximum of M_r/J_r from the author's own Saturn formulas
for rp,a,b,x0 in ((.1,0,0,4.034),(1.,0,0,6.082),(.3,.09,.09,2.962),(1.,.5,.3,3.160),(2.,.9,0,4.869)):
    y=np.linspace(x0*.9,x0*1.1,4001)-1; o=np.ones_like(y); best=None
    for i,r in st.saturns(rp*o,o,(1-a)*o,o,(1-b)*o,y,1e-3*o,0*o,o):
        if len(i):
            q=r[:,ix['Mr']]/r[:,ix['Jr']]; # keep the branch with larger M/J continuity
            j=np.argmax(q); print('r+=%.2f a=%.2f b=%.2f: max of M_r/J_r = %.6f at x/x+=%.3f (ends %.6f %.6f), eps there arbitrary (ratio independent of r0)'%(rp,a,b,q[j],r[j,ix['x']]/rp**2,q[0],q[-1]))
# (2) exchange ring -> hole along r0 -> (1-e) r0: sign for |Omega_c|<=1
rng=np.random.default_rng(11); n=400000; s=st.sample(n,rng); R=np.concatenate([o[1] for o in st.saturns(*s,10**rng.uniform(-4,np.log10(.3),n),0*np.ones(n),np.ones(n))]); c=lambda k:R[:,ix[k]]
O2c=np.abs(c('b'))*(1+c('rp')**2)/(c('rp')**2+c('b')**2); k=(np.abs(c('O1c'))<=1)&(O2c<=1)
dS=(c('Mr')-c('O1c')*c('Jr'))/c('Tc')-2*c('Sr'); hot=c('Tr')>=c('Tc')
print('Saturns with |Omega_c|<=1: %d; T_r>=T_c: %d, negative dS among them: %d; T_r<T_c: %d, negative among them: %d'%(k.sum(),(k&hot).sum(),(k&hot&(dS<=0)).sum(),(k&~hot).sum(),(k&~hot&(dS<=0)).sum()))
print('check 2F=M_r-Omega_r J_r=2 T_r S_r: max rel dev %.1e'%np.nanmax(np.abs((c('Mr')-(1+c('w'))*c('Jr'))/(2*c('Tr')*c('Sr'))-1)[np.abs(c('Jr'))*(1+c('w'))<1e6*c('Tr')*c('Sr')]))
