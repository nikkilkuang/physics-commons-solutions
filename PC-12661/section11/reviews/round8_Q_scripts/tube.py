import sys, numpy as np; sys.path.insert(0,'/workspace/section11/checks/coupled_system'); sys.dont_write_bytecode=True
import geom as G
th=np.linspace(0,2*np.pi,721); m=1e9
for dc in np.linspace(1e-3,0.55,300):
    x=lambda s: G.CC+(G.C0+dc+s)*np.c_[np.cos(th),np.sin(th)]; db=(G.b(x(1e-6))-G.b(x(-1e-6)))/2e-6; m=min(m,db.min())
print('min of d b/d(dc) for dc<=0.55 (tube b<=e^-1 ends at dc<=0.511): %.3f > 0'%m)
u=np.linspace(1e-3,1-1e-3,200001); s=G.smooth(u); print('max slope of the step chi_0: %.6f (allowed: 2)'%np.max(np.diff(s)/np.diff(u)))
# concavity and bounds of the C^1 version of ctilde, convexity of varpi
M=3.0; y=np.linspace(0,8,80001); c=np.where(y<=M,y,np.where(y>=2*M,1.5*M,y-(y-M)**2/(2*M))); print('ctilde: concave',np.diff(c,2).max()<1e-12,' nondecreasing',np.diff(c).min()>=-1e-15,' max',c.max(),'<= 2M')
