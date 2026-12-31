# 1.5: for z of multiplicity 2/index 0 or multiplicity 3/index -1 no orbit !=z that stays in a small neighbourhood tends to z in both time directions;
# positive control: y d_x+(a x^3+b x y)d_y with a<0, b^2+8a>=0 (index +1) has elliptic orbits.
import numpy as np
rng=np.random.default_rng(3)
def stay(field,r,n=4000,dt=0.02,N=60000):
    # start on the axis circle points, normalise speed with 1/|v|^(1/2)-type factor to pass near z quickly
    a=rng.uniform(0,2*np.pi,n); rad=r*np.sqrt(rng.uniform(1e-4,1,n))
    X0=np.array([rad*np.cos(a),rad*np.sin(a)])
    alive=[]
    for sg in (1,-1):
        X=X0.copy(); ok=np.ones(n,bool)
        for k in range(N//20):
            for _ in range(1):
                def f(U):
                    V=sg*np.array(field(U[0],U[1])); s=np.hypot(V[0],V[1])+1e-300
                    q=np.hypot(U[0],U[1])
                    return V/s*np.minimum(q,r)*0.5      # unit field times distance: z becomes a limit in infinite time only
                k1=f(X);k2=f(X+dt/2*k1*4);k3=f(X+dt/2*k2*4);k4=f(X+dt*k3*4)
                X=np.where(ok,X+4*dt/6*(k1+2*k2+2*k3+k4),X)
            ok&=np.hypot(X[0],X[1])<=r
            if not ok.any(): break
        dist=np.hypot(X[0],X[1])
        alive.append((ok,dist))
    both=alive[0][0]&alive[1][0]
    near=both&(alive[0][1]<0.05*r)&(alive[1][1]<0.05*r)
    return both.sum(),near.sum()
tot=0
for trial in range(4):
    g=rng.normal(size=3)*1.0; h=rng.normal(size=3)*0.7; e=rng.normal(size=2)*0.3
    for m,a in ((2,rng.choice([-1,1])*rng.uniform(0.7,1.3)),(3,rng.uniform(0.7,1.3))):
        F=lambda x,y,m=m,a=a:(y,a*x**m+e[0]*x**(m+1)+y*(g[0]*x+g[1]*x*x)+y*y*(h[0]+h[1]*x+h[2]*y))
        print('nilpotent m=%d a=%.2f'%(m,a),'orbits staying in the disc r=0.15 in both directions / tending to z in both:',stay(F,0.15,n=1500,N=20000))
    S=lambda x,y:( g[0]*x*x*0+0.8*x*x+0.5*x*y+e[0]*x**3, -y+0.4*x*x+g[1]*0.3*x*y)
    print('semi-hyperbolic, multiplicity 2',stay(S,0.15,n=1500,N=20000))
    S3=lambda x,y:( 0.8*x**3+0.3*x*x*y, -y+0.4*x**3+g[1]*0.3*x*y)
    print('semi-hyperbolic, multiplicity 3, index -1',stay(S3,0.15,n=1500,N=20000))
C=lambda x,y:(y,-0.5*x**3+3.0*x*y)
print('control (index +1, elliptic sector expected):',stay(C,0.15,n=1500,N=20000))
