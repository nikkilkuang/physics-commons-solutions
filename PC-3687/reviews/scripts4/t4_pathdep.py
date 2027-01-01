# 6.3(i): the order alpha_{n,i} of the pole of "f_n at t_i" depends on the path.
# Crossing symmetric toy numerator N = s t^2 + t s^2 + s + t + 1  (as polynomial in s: t s^2 + (t^2+1) s + (t+1))
import numpy as np, cmath
N=lambda s,t: s*t*t+t*s*s+s+t+1
def roots(t): return np.roots([t,t*t+1,t+1])
print('branch points (discriminant zeros):',np.round(np.roots([1,0,-2,-4,1]),5))
def follow(s,pts):
    for a,b in zip(pts,pts[1:]):
        for u in np.linspace(0,1,4001)[1:]:
            t=a+(b-a)*u; r=roots(t); s=r[np.argmin(abs(r-s))]
    return s
t0=-1.0+0j
r0=roots(t0); print('zeros at t0=-1:',r0)
eps=1e-3
for s in r0:
    direct=follow(s,[t0,-eps+0j])
    around=follow(s,[t0,-0.5+0.4j,0.6+0.4j,0.6-0.4j,-0.5-0.4j,-0.5+0.0j,-eps+0j])   # once around t*=0.2253 (and around t=0), then to 0
    # path around t*=0.2253 only: pass between 0 and t*
    around2=follow(s,[t0,-0.3+0.3j,0.6+0.3j,0.6-0.3j,0.1-0.3j,0.1+0.0j,0.1+0.05j,-eps+0.05j,-eps+0j])
    print('germ with f(t0)=%s: direct path to t=-0.001: |f|=%.3f ; path around the branch point 0.2253 first: |f|=%.3f'%(np.round(s,4),abs(direct),abs(around2)))
