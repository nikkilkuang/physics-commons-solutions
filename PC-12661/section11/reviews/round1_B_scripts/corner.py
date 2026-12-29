# (1) Pole: is "Y>0 as before" automatic from Lemma B.3(a)?  Model: constant metric on the quarter plane {d>=0,t>=0}, Gamma={t=0}, sigma={d=0},
#     qbar = A dd^2 + 2B dd dt + C dt^2.  rho=0 on Gamma, conormal derivative 0 on sigma, rho>0 inside.  In isothermal coordinates the corner has angle beta,
#     and rho = r^{pi/(2 beta)} * cos-type: exponent pi/(2 beta).  rho is differentiable with nonzero gradient only if beta=pi/2 (B=0).
import numpy as np
def corner(A,B,C):
    # map (d,t)-> isothermal: columns of a square root of the metric
    L=np.linalg.cholesky(np.array([[A,B],[B,C]])).T      # |L v|^2 = q(v,v)
    e_sigma=L@np.array([0,1.]); e_gamma=L@np.array([1.,0]) # directions of sigma (d=0) and Gamma (t=0)
    return np.arccos(e_sigma@e_gamma/np.linalg.norm(e_sigma)/np.linalg.norm(e_gamma))
for f_d,f_t in ((1.0,0.0),(1.0,0.5),(3.0,1.0)):
    be=corner(1+f_d**2,f_d*f_t,1+f_t**2)
    print('grad f=(f_d,f_t)=(%.1f,%.1f): corner angle %.2f deg, rho ~ dist^%.4f at the pole'%(f_d,f_t,np.degrees(be),np.pi/(2*be)))
print('=> h\'(0)!=0 in the chart w of Lemma B.1 holds in ALL cases (inputs included), but d rho != 0 at the pole needs f_t=0 on sigma.')
# (2) Gamma cap dB_R from outside: the segment (0,z)-(rho,z) leaves {r>=R}
R=1.0; rho,z=0.3,0.97
print('point (%.2f,%.2f): r=%.4f>=R; the point (0,z) has r=%.2f<R -> the segment argument of Lemma B.7 is not available outside'%(rho,z,np.hypot(rho,z),z))
