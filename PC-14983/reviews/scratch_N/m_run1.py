import sys; sys.path.insert(0,'reviews/scratch_N')
from m_ode import *
t0=time.time()
F=Field((-0.6,0.3,1.3),(0.0,2.2),(1.0,3.4),(2.0,1.0,2.2),0.0)
r=F.raw(); print('integrable field: max gap',max(abs(u-s) for u,s in r.values()),'time',round(time.time()-t0,1))
print({n:round(F.lam(n),6) for n in F.sad},' expected M,I\' l1/l2=2, S l3/l1=1.1, I,M\' l2/l3=0.454545')
# Jacobian of the nine gaps with respect to the nine coefficients
def b(a):
    F.set(a); r=F.raw(); return np.array([r[n][0]-r[n][1] for n in F.names])
h=1e-6; J=np.array([(b(h*np.eye(9)[k])-b(-h*np.eye(9)[k]))/(2*h) for k in range(9)]).T
sv=np.linalg.svd(J/np.abs(J).max(axis=0))[1]; print('singular values of the scaled 9x9 matrix of derivatives of the gaps:',np.round(sv,5)); print('time',round(time.time()-t0,1))
