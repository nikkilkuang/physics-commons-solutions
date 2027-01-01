"""Do real rays respect the enclosures of dimension_rigorous.py? Random words W, random end points on the first and last sphere, random incoming front.
The ray is found by plain relaxation of the reflection law; the expansion from the linearised ray map (dx,dv) -> free flight, projection on the sphere, reflection,
which is itself compared with finite differences of honest ray tracing over the first two flights. usage: test_dimension_rigorous.py d m b q number"""
import sys, numpy as np
import dimension_rigorous as D
d,m,b,q,N=[int(x) for x in sys.argv[1:6]]; C=np.array([[float(x.mid()) for x in v] for v in D.centers(d)]); c=D.centers(d); rng=np.random.default_rng(3); W=D.words(m+b+q+1); un=lambda v:v/np.linalg.norm(v); worst=[9,9,0]; wp=0; fd=0
def ray(w,A,B):
    Y=[A]+[C[i]+un(un(C[w[j-1]]-C[i])+un(C[w[j+1]]-C[i])) for j,i in enumerate(w[1:-1],1)]+[B]
    for it in range(400):
        ch=0
        for j in range(1,len(w)-1):
            y=C[w[j]]+un(un(Y[j-1]-Y[j])+un(Y[j+1]-Y[j])); ch=max(ch,np.abs(y-Y[j]).max()); Y[j]=y
        if ch<1e-15: break
    return np.array(Y)
def trace(x,v,w):
    """from x in direction v: hits spheres w[1:], returns positions and directions after each flight (before reflection), exact ray tracing"""
    out=[]
    for i in w[1:]:
        r=x-C[i]; B=r@v; Q=r@r-1; disc=B*B-Q
        if disc<=0: return None
        t=-B-np.sqrt(disc); x=x+t*v; n=x-C[i]; out.append((x.copy(),v.copy(),t)); v=v-2*(v@n)*n
    return out
for _ in range(N):
    w=W[rng.integers(len(W))]; hi,lo=D.bounds(w,c,m,b,d); Yc,rc=D.points(w,c)
    e0=un(C[w[1]]-C[w[0]]); e1=un(C[w[-2]]-C[w[-1]]); A=C[w[0]]+un(un(rng.normal(size=3))*rng.uniform(0,.95)+e0); B=C[w[-1]]+un(un(rng.normal(size=3))*rng.uniform(0,.95)+e1); Y=ray(w,A,B)
    dev=[np.linalg.norm(Y[j]-np.array([float(x.mid()) for x in Yc[j]]))/float(rc[j].mid()) for j in range(1,len(w)-1)]; wp=max(wp,max(dev))
    # front: displacements xi orthogonal to the ray at y_first, directions u+B0 xi with a random symmetric B0>=0 (diverging front), eigenvalues up to 3
    u=un(Y[1]-Y[0]); R=np.linalg.svd(np.outer(u,u))[0][:,1:]; a=rng.uniform(0,2*np.pi); O=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]); B0=O@np.diag(rng.uniform(0,3,2)*rng.integers(0,2,2))@O.T
    ref=[(Y[j],un(Y[j]-Y[j-1]),np.linalg.norm(Y[j]-Y[j-1])) for j in range(1,len(w))]; tr=trace(Y[0],u,w[:4]); assert max(np.abs(r[0]-y).max() for r,y in zip(tr,Y[1:4]))<1e-7; dx=R.copy(); dv=R@B0; per=[]
    for j,(x,v,t) in enumerate(ref,1):
        n=x-C[w[j]]; vn=v@n; dx=dx+t*dv; per.append((np.eye(3)-np.outer(v,v))@dx); dx=dx-np.outer(v,n@dx)/vn             # displacement across the ray; then on the sphere
        if j==2:
            h=1e-6
            for s_ in range(2):
                P=[trace(Y[0]+sg*h*R[:,s_],un(u+sg*h*(R@B0)[:,s_]),w[:3])[1][0] for sg in (1,-1)]; fd=max(fd,np.linalg.norm((P[0]-P[1])/(2*h)-dx[:,s_])/np.linalg.norm(dx[:,s_]))
        dv=dv-2*(np.outer(n,n@dv+v@dx)+vn*dx)
    X0=per[m-1]; X1=per[m+b-1]; sv=np.linalg.svd(X1@np.linalg.pinv(X0),compute_uv=False)[:2]        # expansion over the flights y_m -> y_{m+b}
    worst[0]=min(worst[0],hi*sv[1]); worst[1]=min(worst[1],1/(lo*sv[0])); worst[2]=max(worst[2],hi/lo)
print(f"d/R={d} (m,b,q)=({m},{b},{q}), {N} random rays: hi*sigma_2 >= {worst[0]:.6f}, 1/(lo*sigma_1) >= {worst[1]:.6f} (both must be >= 1); reflection points inside the balls: largest |y-Y|/r = {wp:.3f} (must be <= 1); linearised map against finite differences: {fd:.0e}")
