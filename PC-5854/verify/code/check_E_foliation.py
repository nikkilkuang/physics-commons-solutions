"""E. The slices t~* = const, compactified. Units M = a = 1, x = r - 1. (E1) the conformal inverse metric Sigma g^{-1} in the
coordinates (t~*, z, theta, phi~*) extends smoothly to z = 0 at both ends, is Lorentzian there, the end is null, and the slices
are uniformly spacelike. (E2) the literal f of the paper cannot rise fast enough on [3M,4M]; an additive constant repairs it."""
import sympy as sp
r,th,z=sp.symbols('r theta z',positive=True)
S=r**2+sp.cos(th)**2; D=(r-1)**2; s2=sp.sin(th)**2
# Sigma * g^{-1} in Boyer-Lindquist (t,r,theta,phi)
gtt=-((r**2+1)**2-D*s2)/D; gtp=-2*r/D; gpp=(D-s2)/(D*s2); grr=D; gthth=sp.Integer(1)
# check that it is the inverse of g/Sigma
g=sp.zeros(4); 
g[0,0]=-(1-2*r/S); g[0,3]=g[3,0]=-2*r*s2/S; g[3,3]=((r**2+1)**2-D*s2)*s2/S; g[1,1]=S/D; g[2,2]=S
G=sp.zeros(4); G[0,0]=gtt; G[0,3]=G[3,0]=gtp; G[3,3]=gpp; G[1,1]=grr; G[2,2]=gthth
ok=sp.simplify(g*G/S-sp.eye(4))==sp.zeros(4); print('E0 inverse metric:',ok)
def comps(ft,fp,zz,inv):
    """tau = t + ft(r), phi* = phi + fp(r), z = zz(r); inv: r in terms of z"""
    dt=sp.diff(ft,r); dp=sp.diff(fp,r); dz=sp.diff(zz,r)
    c={'tt':gtt+grr*dt**2,'tz':grr*dt*dz,'zz':grr*dz**2,'tp':gtp+grr*dt*dp,'pz':grr*dp*dz,'pp':gpp+grr*dp**2}
    return {k:sp.simplify(sp.cancel(sp.together(v)).subs(r,inv)) for k,v in c.items()}
x=r-1
rs=x+2*sp.log(x)-2/x
near_H=comps(rs-x,-1/x,x,1+z)                     # t~* = v - x + const, r <= 17/8
near_I=comps(-(r+2*sp.log(r)-3/r),sp.Integer(0),1/x,1+1/z)
for n,c in (('H+',near_H),('scri+',near_I)):
    print(n,{k:sp.factor(sp.simplify(v)) for k,v in c.items()})
    lim={k:sp.simplify(sp.limit(v,z,0)) for k,v in c.items()}; print('   at z=0:',lim)
    okz=sp.simplify(c['zz']-z**2)==0; ok&=okz and lim['tz']!=0
    # Lorentzian at z=0: determinant of (t,z,p) block times sin^2 (theta-direction is 1)
    d=sp.Matrix([[lim['tt'],lim['tz'],lim['tp']],[lim['tz'],lim['zz'],lim['pz']],[lim['tp'],lim['pz'],lim['pp']]]).det()
    print('   det at z=0 (negative = Lorentzian):',sp.simplify(d),'  g^zz = z^2:',okz)
f=lambda q:q+2*sp.log(q)-3/q
rise=sp.integrate(sp.apart((r**2+1)/(r-1)**2,r),(r,3,4))
print('E2 f(4)-f(3) with the literal cut-off = %.4f ; largest rise of a spacelike graph on [3,4] (axis) = %.4f'%(float(f(4)),float(rise)))
# with constant c_f = 5: slope bound for r >= 4
F=sp.lambdify((r,th),sp.sqrt((r**2+1)**2-D*s2)/D-(1+2/r+3/r**2)); 
import numpy as np
R=np.concatenate([np.linspace(4,50,2000),np.logspace(np.log10(50),4,500)]); TH=np.linspace(0,np.pi/2,60)
print('   min over r>=4 of r^2*(slope bound - f\') =',min((R**2*F(R,t)).min() for t in TH),' f(4)-5 =',float(f(4))-5)
print('ALL PASS' if ok else 'SOME CHECK FAILED')
