# R13: (a) Lemma 6 formula by ODE; (b) Lemma 10 rank; (d) coordinates (d,beta^p,beta^q,e) of Prop. 3 (1) at v^[0]
import numpy as np, sympy as sp, itertools
from scipy.integrate import solve_ivp, quad
rng=np.random.default_rng(11)
def GH(c,l):
    G=np.zeros(3);H=np.zeros(3)
    for i in range(3):
        o=[c[j] for j in range(3) if j!=i]; q=np.array([1,-(o[0]+o[1]),o[0]*o[1]]); G+=l[i]*q; H+=2*c[i]*l[i]*q
    return G,H
# (a)
def lemma6(c,l,i,k,h=1e-5):
    G,H=GH(c,l); L=sum(l); F=np.polyadd(H,-2*np.polymul([1,0],G)); F=-2*L*np.poly(c)
    def Delta(ev):
        e=np.polyfit(c,ev,2)
        def rhs(X,y): Z=X*(X-1); return [((X-.5)*np.polyval(F,y[0])+np.polyval(e,y[0]))/(Z*np.polyval(G,y[0]))]
        res=[]
        for X0,s in ((0.,1),(1.,-1)):
            # zero of N at the end point, start on the linear separatrix
            r=np.roots(np.polyadd((X0-.5)*F,e)); r=r[np.argmin(abs(r-c[i]))].real
            # dc/dX at the saddle: from N_X + N_c c' = (dZ/dX G) c'
            Nc=(X0-.5)*np.polyval(np.polyder(F),r)+np.polyval(np.polyder(e),r); Nx=np.polyval(F,r); zG=(2*X0-1)*np.polyval(G,r)
            sl=Nx/(zG-Nc); x0=1e-6
            y0=r+s*x0*sl
            sol=solve_ivp(rhs,(X0+s*x0,.5),[y0],rtol=1e-11,atol=1e-13,method='LSODA'); res.append(sol.y[0,-1])
        return res[0]-res[1]
    ev=np.zeros(3); ev[k]=h; a=Delta(ev); ev[k]=-h; b=Delta(ev)
    num=(a-b)/(2*h); q=L/l[i]
    th=-4**q*quad(lambda X:(X*(1-X))**(q-1),0,1)[0]/np.polyval(G,c[i]) if k==i else 0.
    return num,th
c=np.array([-0.7,0.4,1.5]); l=np.array([2.5,1.,3.1])
print('(a) Lemma 6:',[[tuple(round(v,6) for v in lemma6(c,l,i,k)) for k in range(3)] for i in range(3)])
# (b)
def lemma10(seed):
    r=np.random.default_rng(seed); ls=r.uniform(.3,4,3); th=np.sort(r.uniform(0,np.pi,3))
    while min(th[1]-th[0],th[2]-th[1],np.pi-th[2]+th[0])<.3: th=np.sort(r.uniform(0,np.pi,3))
    A=np.array([[np.cos(t),np.sin(t)] for t in th])*r.uniform(.5,2,(3,1)); h=r.uniform(-1,1,3)
    L=lambda p:A@p+h
    J=lambda a:np.array([a[1],-a[0]])
    def qf(p): u=L(p); return ls[0]*u[1]*u[2]*J(A[0])+ls[1]*u[0]*u[2]*J(A[1])+ls[2]*u[0]*u[1]*J(A[2])
    V={}
    for i,j in ((0,1),(0,2),(1,2)): V[(i,j)]=np.linalg.solve(A[[i,j]],-h[[i,j]])
    def jac(p,e=1e-6): return np.column_stack([(qf(p+np.array([e,0]))-qf(p-np.array([e,0])))/(2*e),(qf(p+np.array([0,e]))-qf(p-np.array([0,e])))/(2*e)])
    M=[]
    for basis in range(6):
        q1=lambda p,b=basis:np.array([[1,0],[p[0],0],[p[1],0],[0,1],[0,p[0]],[0,p[1]]][b],float)
        dV={k:-np.linalg.solve(jac(V[k]),q1(V[k])) for k in V}
        row=[]
        for k in range(3):
            pr=[key for key in V if k in key]; a,b=V[pr[0]],V[pr[1]]; da,db=dV[pr[0]],dV[pr[1]]
            # omega_k: first order normal component on the perturbed line at midpoint divided by S_k
            mid=(a+b)/2; e=1e-5
            def nor(s):
                aa,bb=a+s*da,b+s*db; n=np.array([-(bb-aa)[1],(bb-aa)[0]]); m=(aa+bb)/2; return n@(qf(m)+s*q1(m))
            row.append((nor(e)-nor(-e))/(2*e))
        M.append(row)
    M=np.array(M).T; sv=np.linalg.svd(M)[1]
    # kernel: derivatives of (3.1) wrt h
    ker=[]
    for k in range(3):
        o=[j for j in range(3) if j!=k]
        # d/dh_k of sum l_i prod_{j!=i} L_j J_i = sum_{i!=k} l_i L_{m} J_i, m the third index
        cf=np.zeros(6)
        for i in o:
            m=[j for j in range(3) if j not in (i,k)][0]; Ji=J(A[i])
            for comp in (0,1): cf[3*comp]+=ls[i]*h[m]*Ji[comp]; cf[3*comp+1]+=ls[i]*A[m][0]*Ji[comp]; cf[3*comp+2]+=ls[i]*A[m][1]*Ji[comp]
        ker.append(cf)
    ker=np.array(ker)
    return sv, np.abs(M@ker.T).max(), np.linalg.matrix_rank(ker)
for s in range(5):
    sv,res,rk=lemma10(s); print('(b) Lemma 10: singular values of omega',np.round(sv,4),'residual on d(3.1)/dh %.1e'%res,'dim',rk)
# (d)
monP=[(0,0),(1,0),(2,0),(3,0),(0,1),(1,1)]; monQ=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
def prop3(seed):
    r=np.random.default_rng(seed); c=np.sort(r.uniform(-2,2,3))
    while min(np.diff(c))<.4: c=np.sort(r.uniform(-2,2,3))
    l=r.uniform(.4,4,3); G,H=GH(c,l)
    # field as dict of coefficients: v^[0]
    X,Y=sp.symbols('X Y'); Zs=X*(X-1)
    P=sum(l[i]*sp.prod([Y-c[j]*Zs for j in range(3) if j!=i]) for i in range(3)); Q=sum(l[i]*c[i]*(2*X-1)*sp.prod([Y-c[j]*Zs for j in range(3) if j!=i]) for i in range(3))
    PP=sp.Poly(sp.expand(P),X,Y); QQ=sp.Poly(sp.expand(Q),X,Y)
    cP={m:float(v) for m,v in PP.terms()}; cQ={m:float(v) for m,v in QQ.terms()}
    def D(co,a,b,x,y):
        s=0.
        for (i,k),v in co.items():
            if i>=a and k>=b:
                f=1.
                for t in range(a): f*=i-t
                for t in range(b): f*=k-t
                s+=v*f*x**(i-a)*y**(k-b)
        return s
    # omitted monomials: one of degree 1 , two of degree 2 such that W projects isomorphically: W from [dx,v*],[xdy,v*],[dy,v*]
    x,y=sp.symbols('x y'); f=[y-c[i]*x**2 for i in range(3)]
    P0=sp.expand(sum(l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))); Q0=sp.expand(2*x*sum(c[i]*l[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
    def j(u): 
        A_=sp.Poly(u[0],x,y);B_=sp.Poly(u[1],x,y); return [float(A_.coeff_monomial(x**i*y**k)) for i,k in monP]+[float(B_.coeff_monomial(x**i*y**k)) for i,k in monQ]
    W=np.array([j((sp.diff(P0,x),sp.diff(Q0,x))),j((sp.expand(x*sp.diff(P0,y)),sp.expand(x*sp.diff(Q0,y)-P0))),j((sp.diff(P0,y),sp.diff(Q0,y)))])
    deg=[i+2*k-1 for i,k in monP]+[i+2*k-2 for i,k in monQ]
    best=None
    for a in [n for n in range(15) if deg[n]==1]:
        for b1,b2 in itertools.combinations([n for n in range(15) if deg[n]==2],2):
            dd=abs(np.linalg.det(W[:,[a,b1,b2]])); 
            if best is None or dd>best[0]: best=(dd,(a,b1,b2))
    keep=[n for n in range(15) if n not in best[1]]
    def F(al):
        p=dict(cP);q=dict(cQ)
        for a,n in zip(al,keep):
            if n<6: p[monP[n]]=p.get(monP[n],0)+a
            else: q[monQ[n-6]]=q.get(monQ[n-6],0)+a
        out=[];pts=[]
        for s in ((0.,0.),(1.,0.)):
            z=np.array(s)
            for _ in range(12):
                g=np.array([D(p,1,0,*z),D(p,0,1,*z)]); Hs=np.array([[D(p,2,0,*z),D(p,1,1,*z)],[D(p,1,1,*z),D(p,0,2,*z)]]); z=z-np.linalg.solve(Hs,g)
            pts.append(z); out+= [D(p,0,0,*z),D(q,0,0,*z),D(q,1,0,*z),D(q,0,1,*z)]
        dd=pts[1][0]-pts[0][0]; sg=(pts[1][1]-pts[0][1])/dd; z=pts[0]
        # normalised second component Q~ = Q - sg*P in coordinates x'=x-xp, y'=y-yp-sg x' ; second derivatives at 0
        q2=lambda a,b:D(q,a,b,*z)-sg*D(p,a,b,*z)
        Qxx=q2(2,0)+2*sg*q2(1,1)+sg**2*q2(0,2); Qxy=q2(1,1)+sg*q2(0,2); Qyy=q2(0,2)
        s2,s1,s0=Qxx/(2*dd**2),-Qxy/dd,Qyy/2
        e=[(s0*ci**2+s1*ci+s2)/dd+ci*np.polyval(G,ci) for ci in c]
        return np.array(out+[dd]+e)
    h=1e-5; Jm=np.column_stack([(F(h*np.eye(12)[k])-F(-h*np.eye(12)[k]))/(2*h) for k in range(12)])
    return F(np.zeros(12)),np.linalg.svd(Jm)[1],best
for s in range(4):
    f0,sv,b=prop3(s); print('(d) values at v^[0] max|.|(first 8) %.1e, d=%.6f, e max %.1e; smallest/largest singular value of the 12x12 Jacobian %.3g / %.3g'%(np.abs(f0[:8]).max(),f0[8],np.abs(f0[9:]).max(),sv[-1],sv[0]))
