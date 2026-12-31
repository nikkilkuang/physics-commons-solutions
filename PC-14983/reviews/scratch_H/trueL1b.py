# true L_1 (at p) and L_1^q (at q) of the field (2.10), d=1, with E_1>0: fixed-step RK4 of the normalised field, backwards in time
import numpy as np
c=np.array([-1.0,0.1,1.0])
def mk(l,e1):
    G=np.zeros(3);H=np.zeros(3)
    for i in range(3):
        q=np.poly([c[j] for j in range(3) if j!=i]); G+=l[i]*q; H+=2*c[i]*l[i]*q
    vals=[(e1 if i==0 else 0.0)-c[i]*np.polyval(G,c[i]) for i in range(3)]
    return G,H,np.polyfit(c,vals,2)
def f(u,G,H,S):
    x,y=u; z=x*(x-1)
    P=G[0]*y*y+G[1]*y*z+G[2]*z*z
    Q=(S[0]+H[0]*x)*y*y+(S[1]+H[1]*x)*y*z+(S[2]+H[2]*x)*z*z
    n=np.hypot(P,Q)
    return np.array([-P/n,-Q/n])
for l in ([3.,1.,4.],[1.,1.,1.]):
    for e1 in (0.05,0.3,0.8):
        G,H,S=mk(l,e1)
        r=np.sort(np.roots(np.polyadd(S,np.append(G,0))).real)
        s=np.sort(np.roots(np.polysub(np.polyadd(S,H),np.append(G,0))).real)
        t0=1e-3; res=[]
        for st in ([-t0,r[0]*t0],[1-t0,-s[0]*t0]):
            u=np.array(st); hh=[]
            dt=2e-3
            for k in range(600):
                k1=f(u,G,H,S);k2=f(u+dt/2*k1,G,H,S);k3=f(u+dt/2*k2,G,H,S);k4=f(u+dt*k3,G,H,S)
                u=u+dt/6*(k1+2*k2+2*k3+k4)
                hh.append(u[1]-c[0]*u[0]*(u[0]-1))
                if min(np.hypot(*u),np.hypot(u[0]-1,u[1]))<5e-4: break
            res.append((max(hh),hh[len(hh)//2],hh[-1],u.copy()))
        print('l',l,'E1',e1,'rho1=%.3f sigma1=%.3f'%(r[0],s[0]),
              '| L1: max h=%.1e, h(mid)=%.3f, h(end)=%.3f'%res[0][:3],'| L1q: max h=%.1e, h(mid)=%.3f, h(end)=%.3f'%res[1][:3])
