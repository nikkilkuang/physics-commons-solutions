"""Theorem 1.4(ii) of Borghini-Mazzieri II against the finite-element areas in solution/code/fem/out/zero_*_m1e-3_p3.txt (read only).
kappa_a=1/(4m), kappa_c=1. N_max is not in the output; it is taken from the leading order with the normalisation kappa_c=1:
N=(1+2nm)(1 - m sum_b 1/|x-q_b| - |x|^2/2), because far from the holes the metric is Schwarzschild-de Sitter of mass nm."""
import json,sys,glob,math,numpy as np
from scipy.optimize import minimize,brentq
sys.path.insert(0,'reviews/scratch_R9')
from check_penrose import sets
P=dict(sets()); P={'square':P['4-gon'],'octa':P['octahedron']}
def kminus(mu):
    r=min(t.real for t in np.roots([-1,0,1,-2*mu]) if abs(t.imag)<1e-12 and t.real>0)
    return (1-3*r*r)/(2*r)/math.sqrt(1-3*mu**(2/3)),r
for f in sorted(glob.glob('solution/code/fem/out/zero_*_m1e-3_p3.txt')):
    for line in open(f):
        if 'RESULT' not in line: continue
        d=json.loads(line.split('RESULT',1)[1]); p=P[d['config']]; n=len(p); m=d['m']; q=d['R']*p
        W=lambda x:m*(1/np.linalg.norm(x-q,axis=1)).sum()+x@x/2
        rng=np.random.default_rng(2)
        wmin=min(minimize(lambda z:W(d['R']*z)/d['D']**2,rng.normal(size=3)*.8,method='BFGS').fun for _ in range(60))*d['D']**2
        Nmax=(1+2*n*m)*(1-wmin)
        ca=(1+2*n*m)*(1-m*(1/np.linalg.norm(q[0]-q[1:],axis=1)).sum()-d['R']**2/2)
        mu=brentq(lambda t:kminus(t)[0]-1/(4*m*Nmax),m/4,4*m); bound=4*math.pi*kminus(mu)[1]**2/(16*math.pi*m*m)
        A=np.mean(d['hole_areas_over_16pi_m2'])
        print(f"{d['config']:7s} m={m} n={n}: |S_a|/(16 pi m^2) finite elements {A:.5f}, formula c_a^2 {ca**2:.5f}; bound 4 pi r_-^2/(16 pi m^2) = {bound:.5f}; holds: {A<bound}")
        s=(4*math.pi*d['cosm_area_over_4pi']*3-4*math.pi)+n/(4*m)*(3*16*math.pi*m*m*A-4*math.pi)
        print(f"        Ambrozio's sum = {s:.1f} < 0: {s<0};  8 pi - pi n/m = {8*math.pi-math.pi*n/m:.1f}")
