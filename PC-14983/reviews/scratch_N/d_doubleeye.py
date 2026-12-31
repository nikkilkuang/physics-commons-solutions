# own computation of the double eye with terms of higher degree (data R1,R2 of 6.4 item 3): zero 1-jets at (0,0),(1,0), Delta=0; residues at p and q
import numpy as np
from numpy.polynomial import polynomial as Pn
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
c0=np.array([-1,0.3,1.4]); l=np.array([3.,1.,4.]); L=l.sum()
def mk():
    P=np.zeros((9,5));Q=np.zeros((9,5))
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        for (a,b),v in {(0,2):1,(2,1):-(c0[j]+c0[k]),(4,0):c0[j]*c0[k]}.items(): P[a,b]+=l[i]*v; Q[a+1,b]+=2*c0[i]*l[i]*v
    return P,Q
R1=({(5,0):.7,(3,1):-1.1,(1,2):.9},{(6,0):-.8,(4,1):.6,(2,2):1.2,(0,3):-.7}); R2=({(6,0):-.5,(2,2):.4,(0,3):.8},{(7,0):.9,(3,2):.5,(1,3):-.6})
Nx=[(0,0),(1,0),(2,0),(3,0),(0,1),(1,1)]; Ny=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
def field(d,e):
    P,Q=mk()
    for r,R in ((d,R1),(d*d,R2)):
        for (a,b),v in R[0].items(): P[a,b]+=r*v
        for (a,b),v in R[1].items(): Q[a,b]+=r*v
    def cond(C,mons):
        rows=[];rhs=[]
        for X in (0.,1.):
            for f in (lambda a,b:X**a if b==0 else 0., lambda a,b:(a*X**(a-1) if a else 0.) if b==0 else 0., lambda a,b:X**a if b==1 else 0.):
                rows.append([f(a,b) for a,b in mons]); rhs.append(-sum(C[a,b]*f(a,b) for a in range(9) for b in range(5)))
        return rows,rhs
    A,r=cond(P,Nx); sol=np.linalg.solve(np.array(A),np.array(r)); 
    for (a,b),v in zip(Nx,sol): P[a,b]+=v
    A,r=cond(Q,Ny)
    G=sum(l[i]*np.poly1d(np.poly([c0[j] for j in range(3) if j!=i])).coeffs for i in range(3))
    for i in range(3):  # S(c_i)=e_i-c_i G(c_i), S=s2+s1 c+s0 c^2, s2=coef x^2, s1=-coef xy, s0=coef y^2
        row=[{(2,0):1.,(1,1):-c0[i],(0,2):c0[i]**2}.get(m,0.) for m in Ny]
        A.append(row); r.append(e[i]-c0[i]*np.polyval(G,c0[i])-(Q[2,0]-c0[i]*Q[1,1]+c0[i]**2*Q[0,2]))
    sol=np.linalg.solve(np.array(A),np.array(r))
    for (a,b),v in zip(Ny,sol): Q[a,b]+=v
    return P,Q
Z=np.array([0,-1.,1.])
def red(C):
    out=[]
    q,r=Pn.polydiv(C[:,0],Pn.polymul(Z,Z)); assert np.abs(r).max()<1e-10; out.append(q)
    q,r=Pn.polydiv(C[:,1],Z); assert np.abs(r).max()<1e-10; out.append(q)
    for b in range(2,5):
        p=C[:,b]
        for _ in range(b-2): p=Pn.polymul(p,Z)
        out.append(p)
    return out
def Delta(d,e,want=False):
    P,Q=field(d,e); p,q=red(P),red(Q)
    Gh=lambda X,c:sum(c**k*Pn.polyval(X,p[k]) for k in range(5)); Qh=lambda X,c:sum(c**k*Pn.polyval(X,q[k]) for k in range(5)); N=lambda X,c:Qh(X,c)-c*(2*X-1)*Gh(X,c)
    dirs=[[],[]];res=[[],[]];D=np.zeros(3);end=np.zeros((3,2))
    for i in range(3):
        for s in (0,1):
            cs=brentq(lambda c:N(float(s),c),c0[i]-.3,c0[i]+.3,xtol=1e-15); dirs[s].append(cs)
            h=1e-6; a=(N(s,cs+h)-N(s,cs-h))/(2*h); b=(N(s+h,cs)-N(s-h,cs))/(2*h); mu=(2*s-1)*Gh(s,cs); sl=b/(mu-a)
            X0=s+(1e-4 if s==0 else -1e-4)
            # second order start: use small offset, stable direction of integration away from the node-like growth
            r=solve_ivp(lambda X,c:[N(X,c[0])/(X*(X-1)*Gh(X,c[0]))],(X0,.5),[cs+sl*(X0-s)],rtol=1e-12,atol=1e-14,method='DOP853'); end[i,s]=r.y[0,-1]
        D[i]=end[i,0]-end[i,1]
    if want:
        out=[]
        for s in (0,1):
            r=np.array(dirs[s]); g=[Gh(float(s),x)/np.prod([x-r[j] for j in range(3) if j!=k]) for k,x in enumerate(r)]; out.append(np.array(g))
        return D,out
    return D
for d in (0.1,0.05,0.02,0.0):
    e=np.zeros(3)
    for it in range(12):
        D=Delta(d,e); J=np.array([(Delta(d,e+1e-5*v)-Delta(d,e-1e-5*v))/2e-5 for v in np.eye(3)]).T; e=e-np.linalg.solve(J,D)
        if np.abs(D).max()<1e-13: break
    D,(lp,lq)=Delta(d,e,True); a=lp/lp[1]; b=lq/lq[1]
    num=np.log(a[2]/a[0])+np.log(b[2]/b[0])+np.log(a[0]/a[1]); den=np.log(a[2]/a[0])+np.log(b[2]/b[0])+np.log(b[1]/b[2])
    print(f'd={d}: |Delta|={np.abs(D).max():.1e} |e|/d={np.abs(e).max()/d if d else 0:.3f}  l^p=({a[0]:.3f},1,{a[2]:.3f}) l^q=({b[0]:.3f},1,{b[2]:.3f})  phi-limit={num/abs(den):.4f}')
print('A1/A2=',np.log(16/3)/np.log(9/4))
