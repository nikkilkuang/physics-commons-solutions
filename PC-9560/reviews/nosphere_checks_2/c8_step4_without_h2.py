"""c8: the chain of Step 4 in the example of c4 (two equal necks at height +-h, wall = totally geodesic plane, R=0, H_S=0) for h -> 0.  Everything that Step 4 uses holds in the limit
(tiny cap over D, sphere class with g(1) >= s, g(0.7) -> 0.7 s) except the isoperimetric inequality (h2): D is almost a closed sphere.  So (4d) must fail there, and it does."""
import numpy as np, sys
src=open('reviews/nosphere_checks_2/c4_neck_disc.py').read(); exec(src.split("ok=True\n# (m1")[0])
for h in (0.15,0.07,0.03,0.015):
    # heights: lambda decreasing in z1; scan
    zs=h+np.concatenate([np.linspace(.12,.9,60)])
    T=family(1,1,h,zs); lam=T[:,1]; G=T[:,3]+lam*T[:,2]; s=T[:,2]
    k=np.argmax(lam); T=T[k:]; lam=lam[k:]; G=G[k:]; s=s[k:]           # branch from lambda_max downwards
    f=lambda y,l: np.interp(l,lam[::-1],y[::-1])
    s5=f(s,.5); S5=f(T[:,3],.5); l5=f(T[:,4],.5)
    print(f'h={h}: s:=|D| at lambda=1/2: {s5:.1f}, cap |Sigma|/s={S5/s5:.3f}, l^2/(3 pi s)={l5**2/(3*np.pi*s5):.4f};  g(0.7)/s={f(G,.7)/s5:.3f}, lambda_max={lam.max():.3f}, g(lambda_max)/s={G[0]/s5:.3f}; '
          f's^+(0.9)/s={f(s,.9)/s5:.3f}  (bound of (4g) would be {1.031*np.exp(.0075)*((1.7/.3)*(.1/1.9))**.73:.3f})')
