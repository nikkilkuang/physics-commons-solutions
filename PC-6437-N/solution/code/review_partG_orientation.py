# Flat reference configuration of E.4.3: two sheets of one immersion F (here two caps), second sheet moved by a rigid motion E.
# Checks: (1) proper E  => det d(sigma_0) < 0 ; improper E => det d(sigma_0) > 0 (orientation of Sigma given by the outer normal)
#         (2) formula E.(3.3) with R=0,S=0 holds in BOTH cases:
#             W sigma_0^*A_F = Hess_{gamma^f_s} a |_{s=a} - A_a - da(x)A_a(grad a) - A_a(grad a)(x)da
import numpy as np
np.set_printoptions(precision=6, suppress=True)

# the body is {y3 < h1} near sheet 1 (outer normal up); the body near sheet 2 is {z3 < h2} (outer normal up) before the motion E
def h1(x): return -0.5*(0.9*x[0]**2+0.4*x[1]**2+0.3*x[0]*x[1])+0.07*x[0]**3
def h2(x): return -0.5*(0.5*x[0]**2+0.8*x[1]**2-0.2*x[0]*x[1])+0.05*x[1]**3
def grad(f,x,e=1e-5): return np.array([(f(x+d)-f(x-d))/(2*e) for d in np.eye(2)*e])
def F(h,x): return np.array([x[0],x[1],h(x)])
def n(h,x):
    g=grad(h,x); v=np.array([-g[0],-g[1],1.0]); return v/np.linalg.norm(v)
def rot(axis,t):
    axis=np.array(axis,float); axis/=np.linalg.norm(axis); K=np.array([[0,-axis[2],axis[1]],[axis[2],0,-axis[0]],[-axis[1],axis[0],0]])
    return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
# E maps the outer normal e3 of sheet 2 to roughly -e3
Eprop = rot([0.1,0.05,1],0.7)@rot([1,0.03,0.02],np.pi)            # det +1
Eimpr = Eprop@np.diag([1,-1,1])                                    # det -1, still maps e3 to about -e3
tr = np.array([0.02,-0.01,0.35])
def foot(E,x):
    # solve F1(x)+s n1(x) = E F2(z) + tr for (z,s)
    p=F(h1,x); nn=n(h1,x); z=np.array([0.,0.]); s=0.35
    for _ in range(50):
        r=p+s*nn-(E@F(h2,z)+tr)
        g=grad(h2,z); T=E@np.array([[1,0],[0,1],[g[0],g[1]]])
        J=np.column_stack([-T,nn]); d=np.linalg.solve(J,-r); z=z+d[:2]; s=s+d[2]
        if np.linalg.norm(d)<1e-14: break
    return z,s
def jac(f,x,e=1e-4): return np.column_stack([(f(x+d)-f(x-d))/(2*e) for d in np.eye(2)*e])
def hess(f,x,e=2e-3):
    H=np.zeros((2,2)); I=np.eye(2)*e
    for i in range(2):
        for j in range(2):
            H[i,j]=(f(x+I[i]+I[j])-f(x+I[i]-I[j])-f(x-I[i]+I[j])+f(x-I[i]-I[j]))/(4*e*e)
    return H
def metric_s(x,s):  # gamma_s = metric of the parallel surface F1+s n1 pulled back
    D=np.column_stack([(F(h1,x+d)+s*n(h1,x+d)-F(h1,x-d)-s*n(h1,x-d))/(2e-4) for d in np.eye(2)*1e-4]); return D.T@D
def A_s(x,s,e=1e-4): return (metric_s(x,s+e)-metric_s(x,s-e))/(4*e)
def christ(x,s,e=1e-3):
    g=metric_s(x,s); gi=np.linalg.inv(g); dg=np.array([(metric_s(x+d,s)-metric_s(x-d,s))/(2*e) for d in np.eye(2)*e])
    G=np.zeros((2,2,2))
    for k in range(2):
        for i in range(2):
            for j in range(2):
                G[k,i,j]=0.5*sum(gi[k,l]*(dg[i,j,l]+dg[j,i,l]-dg[l,i,j]) for l in range(2))
    return G
def A2(z): # second fundamental form of sheet 2 wrt outer normal, <D_X n, dF Y>
    Dn=np.column_stack([(n(h2,z+d)-n(h2,z-d))/(2e-4) for d in np.eye(2)*1e-4]); DF=np.column_stack([(F(h2,z+d)-F(h2,z-d))/(2e-4) for d in np.eye(2)*1e-4])
    return Dn.T@DF
for name,E in (("proper",Eprop),("improper",Eimpr)):
    worst=0; dets=[]
    for x in [np.array([0.,0.]),np.array([0.15,-0.1]),np.array([-0.2,0.12])]:
        z,a=foot(E,x); J=jac(lambda y:foot(E,y)[0],x); dets.append(np.linalg.det(J))
        af=lambda y:foot(E,y)[1]
        da=np.array([(af(x+d)-af(x-d))/(2e-4) for d in np.eye(2)*1e-4])
        g=metric_s(x,a); gi=np.linalg.inv(g); Aa=A_s(x,a); ga=gi@da
        W=np.sqrt(1+da@gi@da); G=christ(x,a); Hs=hess(af,x)-np.einsum('kij,k->ij',G,da)
        rhs=Hs-Aa-np.outer(da,Aa@ga)-np.outer(Aa@ga,da)
        lhs=W*(J.T@A2(z)@J)
        worst=max(worst,np.abs(lhs-rhs).max())
    print(name,"det E = %.3f"%np.linalg.det(E)," det d sigma_0:",np.round(dets,4)," max error in (3.3): %.1e"%worst)
