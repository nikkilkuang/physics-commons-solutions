# true L_1 (at p) and L_1^q (at q) of the field (2.10) with E_1>0: they never get above Pi_1 (followed backwards from p, q)
import numpy as np
from scipy.integrate import solve_ivp
c=np.array([-1.0,0.1,1.0]); 
def mk(l,e1):
    G=np.zeros(3);H=np.zeros(3)
    for i in range(3):
        q=np.poly([c[j] for j in range(3) if j!=i]); G+=l[i]*q; H+=2*c[i]*l[i]*q
    L=sum(l)
    vals=[ (e1 if i==0 else 0.0)-c[i]*np.polyval(G,c[i]) for i in range(3)]   # S(c_i)=E_i-d c_i G(c_i), d=1
    S=np.polyfit(c,vals,2)
    return G,H,S
def field(G,H,S):
    def f(t,u):
        x,y=u; z=x*(x-1)
        P=G[0]*y*y+G[1]*y*z+G[2]*z*z
        Q=(S[0]+H[0]*x)*y*y+(S[1]+H[1]*x)*y*z+(S[2]+H[2]*x)*z*z
        n=np.hypot(P,Q)+1e-300
        return [P/n,Q/n]
    return f
for l in ([3.,1.,4.],[1.,1.,1.]):
    for e1 in (0.05,0.3,0.8):
        G,H,S=mk(l,e1); f=field(G,H,S)
        nPi=np.polyadd(S,np.append(G,0)); r=np.sort(np.roots(nPi).real)
        nq=np.polysub(np.polyadd(S,H),np.append(G,0)); s=np.sort(np.roots(nq).real)
        t0=1e-3
        a=[-t0, r[0]*t0]            # L_1 at p: y=-c x, x<0
        b=[1-t0,-s[0]*t0]          # L_1^q: y=c x', x'<0
        out=[]
        for st in (a,b):
            sol=solve_ivp(lambda t,u:[-v for v in f(t,u)],[0,2.5],st,rtol=1e-10,atol=1e-13,max_step=0.01)
            x,y=sol.y; h=y-c[0]*x*(x-1)
            out.append((h.max(),h.min(),x[-1],y[-1]))
        print('l',l,'E1',e1,'rho_1=%.4f sigma_1=%.4f'%(r[0],s[0]),'| L1: max h=%.2e  end h=%.3f at (%.2f,%.2f)'%(out[0][0],out[0][1],out[0][2],out[0][3]),'| L1q: max h=%.2e end h=%.3f at (%.2f,%.2f)'%(out[1][0],out[1][1],out[1][2],out[1][3]))
