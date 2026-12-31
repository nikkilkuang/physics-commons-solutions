# Proposition 1 / Lemma 5 / Lemma 6 on an explicit C^infinity, non polynomial 12-parameter family of class F
import numpy as np, sympy as sp, sys, warnings
warnings.filterwarnings('ignore')
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
c0=np.array([-1.,0.,1.]); l0=np.array([3.,1.,4.]); 
if len(sys.argv)>1 and sys.argv[1]=='b': c0=np.array([-0.5,0.7,1.6]); l0=np.array([1.5,1.0,1.7])
X,Y,d=sp.symbols('X Y d'); ah=sp.symbols('a1:13')
Lt=l0.sum()
def vs(X,Y):
    f=[Y-ci*X**2 for ci in c0]
    P=sum(l0[i]*f[(i+1)%3]*f[(i+2)%3] for i in range(3)); Q=2*X*sum(c0[i]*l0[i]*f[(i+1)%3]*f[(i+2)%3] for i in range(3))
    return P,Q
# N_j : drop xy d_x, x^3 d_x, y d_x
Ns=[(0,0,0),(0,1,0),(0,2,0),(1,0,0),(1,1,0),(1,2,0),(1,3,0),(1,4,0),(1,0,1),(1,1,1),(1,2,1),(1,0,2)]
deg=lambda k:k[1]+2*k[2]-(1 if k[0]==0 else 2)
w=[3-deg(k) for k in Ns]
P,Q=vs(X,Y)
F=[P,Q]
for k,a in zip(Ns,ah): F[k[0]]+=a*X**k[1]*Y**k[2]
x_,y_=d*X,d**2*Y
al=[ah[j]*d**w[j] for j in range(12)]
# higher order terms, scaled: R_x/d^4, R_y/d^5 ; includes alpha dependence, non polynomial functions
F[0]+= d*(sp.Rational(7,10)*X**3*Y*sp.cos(3*x_)+sp.Rational(1,2)*X*Y**2*sp.exp(y_)-sp.Rational(3,10)*X**5)+d**2*sp.Rational(6,5)*Y**3*sp.cos(x_+y_)
F[0]+= al[2]*X**4*sp.exp(x_)+ al[11]*sp.sin(2+x_)*Y**2*2
F[1]+= d*(-sp.Rational(3,5)*X**6+sp.Rational(4,5)*X**4*Y*sp.cos(2*y_)+sp.Rational(2,5)*X**2*Y**2-sp.Rational(9,10)*Y**3*sp.exp(-x_))+d**2*sp.Rational(3,2)*X**7*sp.cos(x_)
F[1]+= al[7]*(X**5*3-X**3*Y*sp.cos(x_)) 
der=[]
fs=[F[0],F[1]]
expr=[]
for f in fs:
    expr+= [f,sp.diff(f,X),sp.diff(f,Y),sp.diff(f,X,2),sp.diff(f,X,Y),sp.diff(f,Y,2)]
jet=sp.lambdify((X,Y,d,ah),expr,'numpy',cse=True)
fld=sp.lambdify((X,Y,d,ah),fs,'numpy',cse=True)
Gp0=sum(l0[i]*np.poly([c0[(i+1)%3],c0[(i+2)%3]]) for i in range(3))
def gfield(u,v,dv,a,xp,yp,sl):
    # field in the coordinates of g: (u,v)=(X-xp, Y-yp-sl*(X-xp))
    P,Q=fld(xp+u,yp+v+sl*u,dv,a); return P,Q-sl*P
def second(pt,dv,a,sl):
    J=jet(*pt,dv,a); out=[]
    Pj,Qj=J[:6],J[6:]
    def tr(j):   # second derivatives in (u,v) with Y=v+sl u
        return np.array([j[3]+2*sl*j[4]+sl**2*j[5], j[4]+sl*j[5], j[5]])
    p2=tr(Pj);q2=tr(Qj)-sl*tr(Pj)
    return p2,q2
def invariants(dv,a,xp,yp,sl):
    p2,q2=second((xp,yp),dv,a,sl)
    # s2=Q_xx/2, s1=-Q_xy, s0=Q_yy/2  (scaled d=1)
    S=np.array([q2[2]/2,-q2[1],q2[0]/2])
    return np.polyval(S,c0)+c0*np.polyval(Gp0,c0)
def dirs(dv,a,xp,yp,sl):
    p2,q2=second((xp,yp),dv,a,sl)
    G=np.array([p2[2]/2,-p2[1],p2[0]/2]);S=np.array([q2[2]/2,-q2[1],q2[0]/2])
    ro=np.roots(np.concatenate([[0],S])+np.concatenate([G,[0]]))
    p2q,q2q=second((xp+1,yp+sl),dv,a,sl)
    Gq=np.array([p2q[2]/2,p2q[1],p2q[0]/2]);Sq=np.array([q2q[2]/2,q2q[1],q2q[0]/2])
    si=np.roots(np.concatenate([[0],Sq])-np.concatenate([Gq,[0]]))
    resid=[]
    # residues l_i: G/(prod) at the roots
    for (g,r,s_) in ((G,ro,1),(Gq,si,1)):
        r=np.sort(r.real); resid.append([np.polyval(g,r[i])/np.prod([r[i]-r[k] for k in range(3) if k!=i]) for i in range(3)])
    return np.sort(ro.real),np.sort(si.real),np.array(resid),(np.max(np.abs(ro.imag)),np.max(np.abs(si.imag)))
def halfsep(i,end,args,t0=6.5,rt=1e-11):
    # t=ln(X/(1-X)), c=v/z: dc/dt = c(2u-1)-Q/P ; start on the separatrix with the first order expansion
    dv,a,xp,yp,sl=args
    ro,si,_,_=dirs(*args)
    r=(ro if end=='p' else si)[i]
    sg=-1.0 if end=='p' else 1.0
    def rhs(t,cc):
        u=1/(1+np.exp(-t)); z=-u*(1/(1+np.exp(t))); P,Q=gfield(u,cc[0]*z,*args)
        return [cc[0]*(2*u-1)-Q/P]
    T=sg*t0; eps=1/(1+np.exp(t0)); e=eps if end=='p' else -eps
    # c=r+b*e : dc/dt = b*de/dt ; de/dt = u(1-u)= eps(1-eps)
    g=lambda b:rhs(T,[r+b*e])[0]-b*eps*(1-eps)
    b0,b1=0.0,0.1; g0,g1=g(b0),g(b1)
    for _ in range(12):
        if g1==g0: break
        b2=b1-g1*(b1-b0)/(g1-g0); b0,g0=b1,g1; b1=b2; g1=g(b1)
        if abs(b1-b0)<1e-10: break
    sol=solve_ivp(rhs,(T,0.0),[r+b1*e],method='DOP853',rtol=rt,atol=rt*1e-1)
    return sol.y[0,-1]
def Delta(args): return np.array([halfsep(i,'p',args)-halfsep(i,'q',args) for i in range(3)])
def eqs(z,dv,e):
    a=z[:12];xp,yp,sl=z[12:]
    J=jet(xp,yp,dv,a);K=jet(xp+1,yp+sl,dv,a)
    r=[J[0],J[1],J[2],J[6],J[7],J[8],K[0],K[1],K[2],K[6],K[7],K[8]]
    return np.concatenate([r,invariants(dv,a,xp,yp,sl)-e])
def solve15(dv,e,z0):
    z=np.array(z0,float); h=1e-5
    for it in range(60):
        f=eqs(z,dv,e)
        J=np.array([(eqs(z+h*v,dv,e)-eqs(z-h*v,dv,e))/(2*h) for v in np.eye(15)]).T
        dz=np.linalg.solve(J,-f); 
        n=np.linalg.norm(dz)
        if n>5: dz*=5/n
        z=z+dz
        if n<1e-14*(1+np.linalg.norm(z)): break
    return z,np.max(np.abs(eqs(z,dv,e)))
if __name__=='__main__':
    import time; t0=time.time(); print('weights',w,flush=True)
    # d=0: Lemma 5 nondegeneracy: solve from random starts, unique?
    sols=[]
    rng=np.random.default_rng(0)
    for k in range(30):
        st=rng.normal(size=15)*rng.choice([0.1,0.5,1.5]); st[12]=-0.5+0.3*rng.normal()
        try: z,res=solve15(0.0,np.zeros(3),st)
        except np.linalg.LinAlgError: continue
        if res<1e-9: sols.append(z)
    sols=np.array(sols); print('d=0,e=0: converged',len(sols),'of 30, spread',np.max(np.abs(sols-sols[0])))
    z00=sols[0]; print(' alpha_hat(0,0)=',np.round(z00[:12],6),' (xp,yp,slope)=',np.round(z00[12:],6))
    J=np.array([(eqs(z00+1e-6*v,0.0,np.zeros(3))-eqs(z00-1e-6*v,0.0,np.zeros(3)))/2e-6 for v in np.eye(15)]).T
    print('t',time.time()-t0,flush=True); print(' det of the 15x15 Jacobian at d=0: %.4g, cond %.3g'%(np.linalg.det(J),np.linalg.cond(J)))
    # Lemma 6
    from scipy.special import beta as Beta
    k_th=[-1/np.polyval(Gp0,c0[i])*4**(Lt/l0[i])*Beta(Lt/l0[i],Lt/l0[i]) for i in range(3)]
    h=1e-4; M=np.zeros((3,3))
    for j in range(3):
        ee=np.zeros(3);ee[j]=h
        zp,_=solve15(0.0,ee,z00);zm,_=solve15(0.0,-ee,z00)
        M[:,j]=(Delta((0.0,zp[:12],*zp[12:]))-Delta((0.0,zm[:12],*zm[12:])))/(2*h)
    print('Delta(0,0)=',Delta((0.0,z00[:12],*z00[12:])))
    print('dDelta/de numerically:\n',np.round(M,6)); print('formula k_i =',np.array(k_th))
    # e_T(d) by quasi-Newton with the matrix of Lemma 6
    Mi=np.linalg.inv(np.diag(k_th))
    zprev=z00;rate=np.zeros(3)
    for dv in (0.0025,0.005,0.01,0.02,0.04,0.08):
        e=rate*dv
        for it in range(40):
            z,res=solve15(dv,e,zprev); D=Delta((dv,z[:12],*z[12:]))
            if np.max(np.abs(D))<3e-10 or not np.all(np.isfinite(D)): break
            e=e-Mi@D
        rate=e/dv; zprev=z; info={'fvec':D}
        ro,si,rs,im=dirs(dv,z[:12],*z[12:])
        rho=sum(abs(z[j]*dv**w[j])**(1/w[j]) for j in range(12))
        A=lambda l:(np.log(l[2]**2/(l[0]*l[1])),np.log(l[0]**2/(l[1]*l[2])))
        print('t=%.1f'%(time.time()-t0),'it',it); print('d=%.4f  e_T/d=%s  |Delta|=%.1e res=%.0e rho/d=%.4f'%(dv,np.round(e/dv,4),np.max(np.abs(info['fvec'])),res,rho/dv))
        print('     residues at p /l:',np.round(rs[0]/l0*Lt/rs[0].sum(),5),' at q /l:',np.round(rs[1]/l0*Lt/rs[1].sum(),5),' (dev/d):',np.round((rs[0]/l0*Lt/rs[0].sum()-1)/dv,3),flush=True)
        np.save('reviews/scratch_A/T_%s_%g.npy'%('b' if len(sys.argv)>1 else 'a',dv),np.concatenate([[dv],z,e]))
