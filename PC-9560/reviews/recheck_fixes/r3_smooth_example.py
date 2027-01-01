"""r3: the explicit SMOOTH choice of Section 4.6, remark 4 (the earlier scripts used a C^4 example and a numerically built one).
   w(u) = -tanh(a x/(1-x^2)), x = u/u0  (odd, nonincreasing, = 1 to infinite order at -u0),   chi(xi) = 1-exp(-b xi^2/(1-xi^2))  (nondecreasing function of xi^2, chi(0)=0, = 1 to infinite order at 1),
   rho = exp int_0^u w,  z_u = rho(-cosh u + w sinh u), t_u = rho(sinh u - w cosh u);  caps z_rho = -+ e^{u0}(r1/rho) chi(rho/r1), t = z+c (top), t = -z+c' (bottom).
Checked: contact of infinite order at the rims (mismatch / (rho/r1-1)^N -> 0 for N up to 12), closed profile, z monotone, sup |dt|/|dx| < 1 over all pairs of points of the closed surface,
   the sign conditions, H = |tr_S K| and H >= 0 from (g,K) of local slices along the whole surface, sign change of tr_S K.
"""
import os
for k_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[k_]='1'
import numpy as np, mpmath as mp, sys
np.seterr(all='ignore')          # points where 1-|DF|^2 <= 0 (slice not spacelike) are discarded below
from numpy.polynomial.legendre import leggauss
ok=True
def chk(n,c,e=''):
    global ok; ok&=bool(c); print(f'  {n:98s} {e:>12s} {"ok" if c else "FAIL"}',flush=True)
xg,wg=leggauss(16)
def run(u0,a,b):
    print(f'u0 = {u0}, a = {a}, b = {b}')
    W=lambda u:(lambda x: -np.tanh(a*x/np.maximum(1-x*x,1e-300)))(np.clip(u/u0,-1,1))
    def Wu(u):
        x=np.clip(u/u0,-1+1e-12,1-1e-12); y=a*x/(1-x*x); s=1/np.cosh(np.minimum(np.abs(y),350))**2; return -s*a*(1+x*x)/(1-x*x)**2/u0
    N=4000; U=np.linspace(-u0,u0,N+1); h=U[1]-U[0]; mids=(U[1:]+U[:-1])/2; nodes=mids[:,None]+h/2*xg[None,:]
    cum=lambda f: np.concatenate([[0],np.cumsum((f*wg[None,:]).sum(1)*h/2)])
    I=cum(W(nodes)); I-=I[N//2]
    # log rho at the inner nodes: integrate W from the left end of each cell (16-point rule on [left,node])
    left=U[:-1]; In=np.empty_like(nodes)
    for j in range(16):
        L_=(nodes[:,j]-left); pts=left[:,None]+L_[:,None]*(xg[None,:]+1)/2; In[:,j]=I[:-1]+(W(pts)*wg[None,:]).sum(1)*L_/2
    rn=np.exp(In); wn=W(nodes); zz=cum(rn*(-np.cosh(nodes)+wn*np.sinh(nodes))); tt=cum(rn*(np.sinh(nodes)-wn*np.cosh(nodes)))
    rho=np.exp(I); zz-=zz[N//2]; tt-=tt[N//2]; r1=rho[0]; chk('r1 = rho(-u0) = rho(u0)',abs(rho[-1]/r1-1)<1e-12,f'{r1:.6f}')
    E=np.exp(u0); chi=lambda x: np.where(x>=1,1.0,-np.expm1(-b*x*x/np.maximum(1-x*x,1e-300)))
    # caps, xi = rho/r1 in [0,1]:  z(xi) = z_rim + E r1 int_xi^1 chi/xi
    M=1500; X=np.linspace(0,1,M+1); hx=1/M; xn=(X[1:]+X[:-1])[:,None]/2+hx/2*xg[None,:]; Ic=np.concatenate([[0],np.cumsum((chi(xn)/xn*wg[None,:]).sum(1)*hx/2)]); G=E*r1*(Ic[-1]-Ic)
    top=(X*r1,zz[0]+G,tt[0]+G); bot=(X*r1,zz[-1]-G,tt[-1]+G)          # bottom: z_rho = +E..., t+z = const
    pr=np.concatenate([top[0][:-1],rho,bot[0][::-1][1:]]); pz=np.concatenate([top[1][:-1],zz,bot[1][::-1][1:]]); pt=np.concatenate([top[2][:-1],tt,bot[2][::-1][1:]])
    print(f'     rim radius {r1:.5f}, equator rho = 1, poles z = {pz[0]:.5f}, {pz[-1]:.5f}, t = {pt[0]:.5f}, {pt[-1]:.5f}, t at the equator {tt[N//2]:.1e}')
    chk('z nonincreasing from the top pole to the bottom pole; t-z nondecreasing, t+z nonincreasing',np.diff(pz).max()<=1e-15 and np.diff(pt-pz).min()>=-1e-14 and np.diff(pt+pz).max()<=1e-14)
    # Lipschitz constant of t over the closed surface; for two profile points the smallest distance is at equal angle phi
    L=0
    for blk in np.array_split(np.arange(len(pr)),40):
        D=np.hypot(pr[blk][:,None]-pr[None,:],pz[blk][:,None]-pz[None,:]); T=np.abs(pt[blk][:,None]-pt[None,:]); m=D>1e-9; L=max(L,(T[m]/D[m]).max())
    ds=np.hypot(np.diff(pr),np.diff(pz)); Lt=(np.abs(np.diff(pt))/ds).max(); chk('sup |dt|/|dx| over all pairs of points of the closed surface < 1  (acausal, embedded)',max(L,Lt)<1,f'{max(L,Lt):.5f}')
    # sign conditions
    w=W(U); wu=Wu(U); c=(wu-(1-w*w))/rho; chk("rho''-(1-rho'^2)/rho <= 0 on the middle part",c.max()<=0,f'{c.min():.3f}'); chk('chi nondecreasing',np.diff(chi(X)).min()>=0)
    # H and P from (g,K) of local slices t = T + beta q along the surface, floating point version of route B in r2
    def HP(Fr,Fz,Frr,Frz,Fzz,qr,qz,qrr,qrz,qzz,r):
        W2=1-Fr*Fr-Fz*Fz; g=((1+Fr*Fr/W2,Fr*Fz/W2),(Fr*Fz/W2,1+Fz*Fz/W2)); dq=(qr,qz); cc=(Fr*qr+Fz*qz)/W2
        HD=((qrr+cc*Frr,qrz+cc*Frz),(qrz+cc*Frz,qzz+cc*Fzz)); HF=((Frr,Frz),(Frz,Fzz)); nu=[g[i][0]*qr+g[i][1]*qz for i in (0,1)]; n2=qr*nu[0]+qz*nu[1]
        PS=[[g[i][j]-nu[i]*nu[j]/n2 for j in (0,1)] for i in (0,1)]; tr=lambda T: sum(PS[i][j]*T[i][j] for i in (0,1) for j in (0,1))
        return (tr(HD)+(qr+cc*Fr)/r)/np.sqrt(n2),(tr(HF)+Fr/r)/np.sqrt(W2),W2
    sel=slice(1,-1); uu=U[sel]; w_,wu_,r_=w[sel],wu[sel],rho[sel]; S_,C_=np.sinh(uu),np.cosh(uu); den=-C_+w_*S_; du_den=-S_+wu_*S_+w_*C_; num=S_-w_*C_; du_num=C_-wu_*C_-w_*S_
    R1=w_/den; T1=num/den; R2=(wu_*den-w_*du_den)/den**2/(r_*den); T2=(du_num*den-num*du_den)/den**2/(r_*den)
    worst=0; Hmin=np.inf; signs={}
    for beta in (-.3,-.1,0.,.15,.3):
        H,P,W2=HP(beta,T1-beta*R1,0,0,T2-beta*R2,1.,-R1,0,0,-R2,r_); g_=W2>1e-3; worst=max(worst,(np.abs(H-np.abs(P))/(1+np.abs(H)))[g_].max()); Hmin=min(Hmin,H[g_].min()); signs.setdefault('middle',set()).update(np.sign(P[g_&(H>1e-6)]))
        for nm,sg,out in (('top',1,1),('bottom',-1,-1)):
            x=X[1:-1]; r=x*r1; ch=chi(x); chx=np.exp(-b*x*x/(1-x*x))*2*b*x/(1-x*x)**2; Z1=-out*E*ch/x; Z2=-out*E*(chx/x-ch/x**2)/r1
            H,P,W2=HP(sg*Z1-beta*out*Z1,beta*out,sg*Z2-beta*out*Z2,0,0,-out*Z1,out*np.ones_like(r),-out*Z2,0,0,r); g_=W2>1e-3
            if g_.any(): worst=max(worst,(np.abs(H-np.abs(P))/(1+np.abs(H)))[g_].max()); Hmin=min(Hmin,H[g_].min()); signs.setdefault(nm,set()).update(np.sign(P[g_&(H>1e-6)]))
    chk('H = |tr_S K| from (g,K) of local slices along the whole surface (relative)',worst<1e-9,f'{worst:.1e}'); chk('H >= 0 for the outward normal',Hmin>-1e-9,f'{Hmin:.1e}')
    chk('tr_S K: one sign on the middle part, the other one on both caps',signs['middle']=={1.0} and signs['top']=={-1.0} and signs['bottom']=={-1.0})
    # infinite order contact at the rim (mpmath)
    mp.mp.dps=60; u0m,am,bm=mp.mpf(str(u0)),mp.mpf(str(a)),mp.mpf(str(b)); good=True; out=[]
    for eps in ('1e-2','3e-3','1e-3'):
        e=mp.mpf(eps); x=-1+e; v=u0m*x; wv=-mp.tanh(am*x/(1-x*x))
        lr=mp.quad(lambda y: -mp.tanh(am*y/(1-y*y)) if abs(y)<1 else mp.mpf(1),mp.linspace(-1,x,5))*u0m        # log(rho/r1)
        q=mp.exp(lr); d1=(-mp.cosh(v)+wv*mp.sinh(v))/wv+mp.exp(u0m)/q; xi=1-e; d2=mp.exp(-bm*xi*xi/(1-xi*xi)); out.append((abs(d1)/(q-1)**12,d2/e**12))
    print('     mismatch/(rho/r1-1)^12 on the middle side and (1-chi)/(1-rho/r1)^12 on the cap side:',[tuple(mp.nstr(y,3) for y in p) for p in out])
    chk('both < 1e-12 at relative distance 1e-3 from the rim (60 digits; rounding floor about 1e-22)',out[2][0]<1e-12 and out[2][1]<1e-12)
run(0.7,1.5,1.0); run(0.4,1.0,2.0)
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
