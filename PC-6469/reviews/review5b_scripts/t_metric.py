from mymetric import *
import sys
# sanity: AdS5 in ring coordinates: trivial functions -> R_ab=-4g_ab
r=MRing(sys.argv[1]); g=lambda z:r.metric(z[0],z[1],1,trivial=True); z=jnp.array([-.9,-(r.sl+(-r.yh))/2]); print('AdS check',local(g,z)[:2])
