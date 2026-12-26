"""Symbolic identities and independent numerical tests of the band comparison."""
import numpy as np
import sympy as s
from scipy.integrate import quad

r, r0, h, k, m, w, aprime = s.symbols('r r0 h k m w aprime', positive=True)
d = (k*r+(1-h**2/4)*r**3)/2
c = k/r**2+3*(1-h**2/4)
A = w*r**2
assert s.simplify(s.diff(d, r)-r**2*c/2) == 0
assert s.simplify(s.diff(d, h)+h*r**3/4) == 0
assert s.simplify(s.diff(d, r)*r*aprime/(2*A)+s.diff(d,h)-r**3*(c*aprime/A-h)/4) == 0
hk_squared = 4*(1+k/r**2-2*m/r**3)
assert s.simplify(d.subs(h**2,hk_squared)-m) == 0
hk = s.sqrt(hk_squared)
assert s.simplify(c.subs(h,hk)-r*hk*s.diff(hk,r)/2) == 0
print("Symbolic mass derivative, area conversion, and Kottler identities passed.")

# Force a compactly decaying positive scalar excess in an areal metric.
# In ds^2 = dr^2 / (r^2+k-2M(r)/r) + r^2 h_k it is 4M'(r)/r^2.
for curvature, a in [(0, 0.8),(-1, 0.8),(-1,1.3)]:
    horizon_mass = (a**3+curvature*a)/2
    mass_fn = lambda x: horizon_mass+0.04*(1-np.exp(-2*(x-a)))
    f = lambda x: x*x+curvature-2*mass_fn(x)/x
    x = 2.1
    step = 1.0e-4
    # Independent proper-distance warped-product curvature formula.
    fprime = (f(x+step)-f(x-step))/(2*step)
    Rplus6 = 6-2*fprime/x+2*(curvature-f(x))/x**2
    defect = quad(lambda t: 0.08*np.exp(-2*(t-a)),a,x)[0]
    h_outer = 2*np.sqrt(f(x))/x
    m_outer = (curvature*x+(1-h_outer**2/4)*x**3)/2
    err = abs(Rplus6-4*0.08*np.exp(-2*(x-a))/x**2)
    assert err < 1.e-8 and abs(m_outer-horizon_mass-defect)<1.e-12
    print(f"k={curvature:2d}, a={a:.1f}, m(horizon)={horizon_mass:.8f}, "
          f"outer mass minus horizon mass={defect:.8f}, curvature check error={err:.3e}")

# Test the normalized Jacobi speed for a sign-changing potential on a flat
# torus. Restrict to one angle. In the continuum J(1+b cos(x))=c exactly.
# q=1-(1+c)/(1+b cos(x)), so -mean(q)=(1+c)/sqrt(1-b^2)-1.
from scipy.linalg import eigh, solve

amplitude = 0.38
for c0 in [0.0, 0.15]:
    n = 192
    dx = 2*np.pi/n
    x = np.arange(n)*dx
    exact_speed = 1+amplitude*np.cos(x)
    potential = 1-(1+c0)/exact_speed
    neg_laplacian = (2*np.eye(n)-np.roll(np.eye(n),1,axis=0)
                     -np.roll(np.eye(n),-1,axis=0))/dx**2
    J = neg_laplacian-np.diag(potential)
    eig, vec = eigh(J,subset_by_index=[0,0])
    if c0 == 0:
        speed = vec[:,0]/np.mean(vec[:,0])
        constant = 0
    else:
        response = solve(J,np.ones(n),assume_a='pos')
        speed = response/np.mean(response)
        constant = 1/np.mean(response)
    speed_error = np.max(np.abs(speed-exact_speed))
    assert np.min(speed)>0 and speed_error < 5.e-5
    assert abs(constant-c0)<1.e-5 and constant < -np.mean(potential)
    assert abs(-np.mean(potential)-((1+c0)/np.sqrt(1-amplitude**2)-1)) < 1.e-12
    print(f"Jv={c0:.2f}, discrete lambda_1={eig[0]:.8f}, "
          f"speed sup error={speed_error:.3e}, stability upper bound={-np.mean(potential):.8f}")
