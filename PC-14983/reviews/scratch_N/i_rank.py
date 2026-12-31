# Prop. 3 (4)/Lemma 10/11: derivative of the nine gaps (own ODE code) for triangles of size ep at p=(0,.), q=(1,.) in the integrable field, d=1.
# expected (own derivation): parameters A21,A22 ~ ep, b2 ~ ep^2 at p and at q, raw side gaps = ep*g ; the 3 gaps along kappa_i stay O(1).
import sys; sys.path.insert(0,'reviews/scratch_N')
from m_ode import *
import time
t0=time.time(); np.set_printoptions(linewidth=170,precision=4,suppress=True)
c=(-1.0,0.3,1.4); l=(3.0,1.0,4.0)
def params_from(F,a1,b1):
    # matrix T: a (9 coefficients of monomials in Q) -> (A21,A22,b2) at p, same at q, (e1,e2,e3)
    pass
for ep in (0.3,0.15,0.08,0.04,0.02):
    F=Field(c,(-ep/2,1-ep/2),(ep/2,1+ep/2),l,0.0)
    def b(a):
        F.set(a); r=F.raw(); return np.array([r[n][0]-r[n][1] for n in F.names])
    g0=np.abs(b(np.zeros(9))).max()
    # basis of the 9-dim space of perturbations of Q adapted to p,q: compute the critical points of P
    Pq=F.P0
    # second derivative data of P near p: critical point by Newton
    def crit(x,y):
        z=np.array([x,y])
        def val(z):
            X,Y=z; v=np.zeros(6)
            for a in range(8):
                for m in range(4):
                    C=Pq[a,m]
                    if C!=0:
                        v[1]+=C*a*X**(a-1)*Y**m if a else 0; v[2]+=C*m*X**a*Y**(m-1) if m else 0
                        v[3]+=C*a*(a-1)*X**(a-2)*Y**m if a>1 else 0; v[4]+=C*a*m*X**(a-1)*Y**(m-1) if a and m else 0; v[5]+=C*m*(m-1)*X**a*Y**(m-2) if m>1 else 0
            return v
        for _ in range(50):
            v=val(z); z=z-np.linalg.solve(np.array([[v[3],v[4]],[v[4],v[5]]]),v[1:3])
        return z
    s=F.guess
    p=crit(np.mean([s[k][0] for k in ('M','S1','I')]),np.mean([s[k][1] for k in ('M','S1','I')])); q=crit(np.mean([s[k][0] for k in ('Ip','S2','Mp')]),np.mean([s[k][1] for k in ('Ip','S2','Mp')]))
    rows=[]
    for z in (p,q):
        X,Y=z
        rows.append([ (i*X**(i-1)*Y**j if i else 0) for i,j in F.mon]); rows.append([(j*X**i*Y**(j-1) if j else 0) for i,j in F.mon]); rows.append([X**i*Y**j for i,j in F.mon])
    # e-type coordinates: second derivatives at p (xx,xy,yy)
    X,Y=p
    rows.append([(i*(i-1)*X**(i-2)*Y**j if i>1 else 0)/2 for i,j in F.mon]); rows.append([(i*j*X**(i-1)*Y**(j-1) if i and j else 0) for i,j in F.mon]); rows.append([(j*(j-1)*X**i*Y**(j-2) if j>1 else 0)/2 for i,j in F.mon])
    T=np.array(rows,float); Ti=np.linalg.inv(T)
    sc=np.array([ep,ep,ep**2,ep,ep,ep**2,1,1,1.0])
    h=1e-5
    Jn=np.array([(b(h*sc[k]*Ti[:,k])-b(-h*sc[k]*Ti[:,k]))/(2*h) for k in range(9)]).T
    order=['S1M','MI','IS1','S2Ip','IpMp','MpS2','S1Ip','IpI','IS2']; idx=[F.names.index(n) for n in order]
    Jn=Jn[idx]; Jn[:6]/=ep
    print(f'ep={ep} base gaps {g0:.1e} det={np.linalg.det(Jn):.5f} smallest sv={np.linalg.svd(Jn)[1].min():.5f}  t={time.time()-t0:.1f}')
    if ep in (0.3,0.02): print(Jn)
