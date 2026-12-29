# item 2: admissibility of the data in geom.py, by own finite differences
import sys, numpy as np; sys.path.insert(0,'/workspace/section11/checks/coupled_system'); sys.dont_write_bytecode=True
import geom as G
rng=np.random.default_rng(3)
def lap(F,x,h): e1=np.array([h,0]); e2=np.array([0,h]); return (F(x+e1)+F(x-e1)+F(x+e2)+F(x-e2)-4*F(x))/h**2
def R(x,h):  # scalar curvature of e^{2mu}|dZ|^2+b^2dphi^2
    return (-2*lap(G.mu,x,h)-2*lap(G.b,x,h)/G.b(x))*np.exp(-2*G.mu(x))
# near the circle: distance t, curvature at decreasing distance
for dc in (1e-3,1e-2,0.05,0.09,0.15,0.2,0.3,0.5,0.7,0.84):
    th=rng.uniform(0,2*np.pi,200); x=G.CC+(G.C0+dc)*np.c_[np.cos(th),np.sin(th)]; h=min(1e-4,dc/20)
    # geodesic curvature of dc=const is d/dt log(length) ; b/t
    print('dc=%.3f  max|R|=%.3g   b/t in [%.6f,%.6f]'%(dc,np.abs(R(x,h)).max(),(G.b(x)/G.tc(x)).min(),(G.b(x)/G.tc(x)).max()))
for d in (1e-3,1e-2,0.1,0.29,0.4,0.55,0.7,0.79):
    th=rng.uniform(0,2*np.pi,200); x=G.E+d*np.c_[np.cos(th),np.sin(th)]; h=d/300
    print('distance to e (in Z) %.3f: max|R|=%.3g, b=%.4f..%.4f, e^mu*3*d^(2/3)=%.6f'%(d,np.abs(R(x,h)).max(),G.b(x).min(),G.b(x).max(),(np.exp(G.mu(x))*3*d**(2/3)).max()))
# axis and Sigma: q flat and b=rho ?
x=np.c_[rng.uniform(1e-3,.8,4000),rng.uniform(-10,10,4000)]; x=x[G.sdf(x)<0]; print('near the arcs (rho<0.8): max|mu|=%.1e, max|b/rho-1|=%.1e'%(np.abs(G.mu(x)).max(),np.abs(G.b(x)/x[:,0]-1).max()))
for nm,d,z,a in (('Sigma1',G.d1,G.Z1,G.A1),('Sigma2',G.d2,G.Z2,G.A2)):
    th=rng.uniform(0,np.pi,4000); s=rng.uniform(0,.5,4000); x=np.array([0,z])+(a+s)[:,None]*np.c_[np.sin(th),np.cos(th)]; k=x[:,0]>1e-6; x=x[k]; s=s[k]
    kk=np.abs(G.mu(x))>1e-12; print(nm,': b/rho-1 max %.1e; mu=0 for d <= %.3f (support of K: d<=0.5); min distance of the support of K to e: %.3f, to Gamma_c: %.3f'%(np.abs(G.b(x)/x[:,0]-1).max(),s[kk].min() if kk.any() else .5,G.de(x).min(),G.dc(x).min()))
print('theta_+ of (g,K): H + tr_S K = 2/a - 2 psi with psi = 1/a at d=0:',[2/a-2*(1/a) for a in (G.A1,G.A2)])
r=max(np.hypot(*G.CC)+G.C0,np.hypot(*G.E),G.Z1+G.A1,-G.Z2+G.A2); print('largest r on Sigma, Gamma_c, e: %.3f < R0=%.1f < R3=%.1f; q=|dZ|^2,b=rho for r >= %.3f; R=%.3f > 4R0=%.1f; b(e)=%.2f'%(r,G.R0,G.R3,np.hypot(*G.CC)+G.C0+.85,G.R,4*G.R0,G.b(G.E[None])[0]))
x=np.c_[rng.uniform(0,8,400000),rng.uniform(-8,8,400000)]; x=x[(G.sdf(x)<-1e-3)&(G.de(x)>1e-2)]; print('max |R(g)| in the region r<8: %.3g'%np.abs(R(x,2e-4)).max())
# tube {b<=e^-ja}: components and exceptional orbit
bb=G.b(x); k=bb<=np.exp(-1); print('tube {b<=e^-1}: max rho near the arcs %.3f, max dc near the circle %.3f'%(x[k&(G.dc(x)>.86),0].max(),G.dc(x[k&(x[:,0]>.8)]).max()))
print('gamma_0 condition: (4*gamma*Ymax/M)^(1/gamma)=%.4f <= 1.25'%((4*55*8*G.R*np.exp(2)/3)**(1/55)))
