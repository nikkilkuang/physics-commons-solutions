"""Lemma 4.2 of solution.md for the unit ball with the flat metric (H' = -2): the error of the half-space potential in Fermi coordinates.
Checks |Lap_{g'} phi - Lap_flat phi| <= C (1+|y|/beta)^-3 for phi = beta U(y/beta) uniformly in beta,
and that the source of U is nonnegative."""
import numpy as np
def N(r):   return np.where(r>=1,2/np.maximum(r,1e-300),2*(15-10*r**2+3*r**4)/8)
def N1(r):  return np.where(r>=1,-2/np.maximum(r,1e-300)**2,2*(-20*r+12*r**3)/8)
def N2(r):  return np.where(r>=1,4/np.maximum(r,1e-300)**3,2*(-20+36*r**2)/8)
def derivs(x,z):        # U(x,z) = N(|y-e|)-N(|y+e|), x = |x| >= 0; returns U, U_x, U_z, U_xx, U_zz
    out=[0]*5
    for sgn,c in ((1,2.0),(-1,-2.0)):
        a=z-c; r=np.sqrt(x*x+a*a); r=np.maximum(r,1e-12)
        n,n1,n2=N(r),N1(r),N2(r)
        out[0]=out[0]+sgn*n; out[1]=out[1]+sgn*n1*x/r; out[2]=out[2]+sgn*n1*a/r
        out[3]=out[3]+sgn*(n2*x*x/r**2+n1*(1/r-x*x/r**3)); out[4]=out[4]+sgn*(n2*a*a/r**2+n1*(1/r-a*a/r**3))
    return out
r=np.linspace(0,1,2001); np.seterr(all='ignore'); print("min of the charge density -Lap N on [0,1]:",float(np.min(-(N2(r)+2*N1(np.maximum(r,1e-9))/np.maximum(r,1e-9)))))
worst=[]
for beta in (0.1,0.03,0.01,0.003,0.001):
    rad=np.geomspace(beta*1e-2,0.6,1500)[:,None]; ang=np.linspace(1e-4,np.pi/2,400)[None,:]
    th=rad*np.sin(ang); z=rad*np.cos(ang)                 # theta = distance in S^2, z = 1-|Y|
    U,Ux,Uz,Uxx,Uzz=derivs(th/beta,z/beta)
    # phi = beta U(y/beta): phi_x = Ux, phi_xx = Uxx/beta
    lap_flat=(Uxx+Uzz)/beta+Ux/th
    lap_g=Uzz/beta-2/(1-z)*Uz+(1-z)**-2*(Uxx/beta+Ux/np.tan(th))
    worst.append(float(np.max(np.abs(lap_g-lap_flat)*(1+rad/beta)**3)))
print("sup |Lap_g' phi - Lap phi| (1+|y|/beta)^3 for beta = .1,.03,.01,.003,.001:",[round(w,2) for w in worst])
# uniform in beta: the sup converges for beta -> 0
assert all(a>=b for a,b in zip(worst,worst[1:])) and worst[-1]>0.9*worst[2]
print("PASS bump check")
