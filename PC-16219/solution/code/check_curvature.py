"""Curvature identities used for statement (N) (curvature blow-up at the first singularity).

Metric -Omega^2 du dv + r^2 dS^2 with general functions Omega(u,v), r(u,v).
(K1) sectional curvature of the tangent planes of the symmetry spheres = 2m/r^3, 1-2m/r = -4 r_u r_v/Omega^2
(K2) Kretschmann = 4 (2m/r^3)^2 + (64/(r^2 Omega^4)) [ (r_uv)^2 + H_u H_v ] + 4 K_Q^2,
     H_u = Omega^2 d_u(r_u/Omega^2), H_v = Omega^2 d_v(r_v/Omega^2), K_Q = Gauss curvature of -Omega^2 du dv.
     By Raychaudhuri (1.1) H_u H_v = r^2 (d_u phi)^2 (d_v phi)^2 >= 0, so Kretschmann >= 4 (2m/r^3)^2.
(K3) Schwarzschild test of the formula: 48 M^2/r^6.
(K4) numerical test of the interpolation |w|^3 <= 8 C X (statement below) on random functions.
Usage: python3 code/check_curvature.py
"""
import sympy as sp, numpy as np, sys
u,v,th,ph=sp.symbols('u v theta phi')
O=sp.Function('O')(u,v); r=sp.Function('r')(u,v)      # O = Omega^2
x=[u,v,th,ph]
g=sp.zeros(4); g[0,1]=g[1,0]=-O/2; g[2,2]=r**2; g[3,3]=r**2*sp.sin(th)**2
gi=g.inv()
Gam=[[[sp.simplify(sum(gi[a,d]*(sp.diff(g[d,b],x[c])+sp.diff(g[d,c],x[b])-sp.diff(g[b,c],x[d])) for d in range(4))/2)
       for c in range(4)] for b in range(4)] for a in range(4)]
def Rup(a,b,c,d):
    e=sp.diff(Gam[a][b][d],x[c])-sp.diff(Gam[a][b][c],x[d])
    e+=sum(Gam[a][c][k]*Gam[k][b][d]-Gam[a][d][k]*Gam[k][b][c] for k in range(4))
    return sp.simplify(e)
R={}
for a in range(4):
    for b in range(4):
        for c in range(4):
            for d in range(4):
                R[a,b,c,d]=Rup(a,b,c,d)
Rl=lambda a,b,c,d: sum(g[a,k]*R[k,b,c,d] for k in range(4))
Rlow={(a,b,c,d):sp.simplify(Rl(a,b,c,d)) for a in range(4) for b in range(4) for c in range(4) for d in range(4)}
# raise all indices; g is diagonal up to the (u,v) block
conj={0:(1,gi[0,1]),1:(0,gi[0,1]),2:(2,gi[2,2]),3:(3,gi[3,3])}
Kr=0
for (a,b,c,d),val in Rlow.items():
    if val==0: continue
    A,B,C,D=conj[a],conj[b],conj[c],conj[d]
    Kr+=val*A[1]*B[1]*C[1]*D[1]*Rlow[A[0],B[0],C[0],D[0]]
Kr=sp.simplify(Kr)
ru,rv,ruv=sp.diff(r,u),sp.diff(r,v),sp.diff(r,u,v)
f=-4*ru*rv/O; KS=(1-f)/r**2
ok=True
def rep(name,c):
    global ok; ok&=bool(c); print(name,'OK' if c else 'FAILED')
sec=Rlow[2,3,2,3]/(r**4*sp.sin(th)**2)
rep('(K1) sphere sectional curvature = 2m/r^3',sp.simplify(sec-KS)==0)
Hu=O*sp.diff(ru/O,u); Hv=O*sp.diff(rv/O,v)
KQ=2/O*sp.diff(sp.log(O),u,v)      # up to sign; enters squared
rep('(K2) Kretschmann decomposition',sp.simplify(Kr-(4*KS**2+64/(r**2*O**2)*(ruv**2+Hu*Hv)+4*KQ**2))==0)
# (K3) Schwarzschild: r_u=-f/2, r_v=f/2, Omega^2=f (du dv = dt^2-dr*^2)
M,rr=sp.symbols('M r_0',positive=True)
F=1-2*M/rr
D=lambda e,s: sp.diff(e,rr)*s*F/2      # d_v: s=+1, d_u: s=-1
ru0,rv0=-F/2,F/2
ruv0=D(ru0,1); Hu0=F*D(ru0/F,-1); Hv0=F*D(rv0/F,1); KQ0=2/F*D(D(sp.log(F),-1),1)
K0=4*((1-(-4*ru0*rv0/F))/rr**2)**2+64/(rr**2*F**2)*(ruv0**2+Hu0*Hv0)+4*KQ0**2
rep('(K3) Schwarzschild 48 M^2/r^6',sp.simplify(K0-48*M**2/rr**6)==0)
# (K4) theta = r w, r^2 w = int_0^r s a(s) ds, C := sup_r r^-3 int_0^r theta^2, X := sup |a|  ==> |w|^3 <= 8 C X
rng=np.random.default_rng(1); worst=0.0
N=4000; s=(np.arange(N)+0.5)/N
for k in range(3000):
    kind=k%3
    if kind==0: a=sum(rng.normal()*np.cos(rng.uniform(0,60)*s+rng.uniform(0,7)) for _ in range(6))
    elif kind==1:
        a=np.zeros(N)
        for _ in range(rng.integers(1,6)):
            c,wid=rng.uniform(0,1),10**rng.uniform(-3,-0.3); a+=rng.normal()*(abs(s-c)<wid)
    else: a=np.sign(np.sin(2*np.pi*rng.uniform(1,40)*s**rng.uniform(0.3,2)))*s**rng.uniform(0,3)
    X=np.abs(a).max()
    if X==0: continue
    I=np.cumsum(s*a)/N; R1=(np.arange(N)+1)/N
    w=I/R1**2; th2=(R1*w)**2
    C=(np.cumsum(th2)/N/R1**3)[5:].max()
    worst=max(worst,(np.abs(w[5:])**3).max()/(8*C*X))
rep('(K4) max of |w|^3/(8 C X) over 3000 random profiles = %.3f <= 1'%worst,worst<=1)
print('ALL OK' if ok else 'SOME CHECK FAILED'); sys.exit(0 if ok else 1)
