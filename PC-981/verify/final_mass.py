"""STEP X15, fact F21 (rigorous evaluation; section 9.7).  Constants of Lemmas 9.7, 9.8 and the closing inequalities behind Theorem 9 (final Bondi mass).  Unit of length r_b(u0)=1.
Input: envelopes of |n|, |Psi|, 2m/r_b on the cone u0 as functions of l=ln r (exterior_tail.py orbit, all S0), bounds for older rays (startup and orbit), rho0<=2m on the later cones (mts_radius.py).
Far region r>=R:  x=r/R, lam=L0/R, z=r/L<=x/lam.   Middle region 1<=r<=R:  a(r)=||Psi||_r, j(r)=int_r^R k a dr/r, k=mu/(r-mu).
Every integral is an upper Riemann sum over cells on which each monotone factor is replaced by its largest value; every result is enlarged by the factor 1+1e-9 (rounding errors are below 1e-11).
usage: final_mass.py tail_orbit.json tail_start.json mts_radius.json exterior_start.json out.json l_R mu*  [N0]"""
import sys,json,numpy as np
UP=1+1e-9
f1=lambda z:np.where(z<1e-2,z/2-z**2/3+z**3/4,1-np.log1p(z)/z)*UP                                             # upper bound of psi1(z)=1-ln(1+z)/z (alternating series)
ell=lambda z:np.where(z<1e-2,z**2/2,np.log1p(z)-z/(1+z))*UP                                                    # upper bound of ln(1+z)-z/(1+z)
def table(M=60001,z0=1e-7,zM=1e10):
    """nodes z_i; psi1(z_i), psi2(z_i), int_0^z_i psi1^2 dz/z (upper bounds, increasing functions)"""
    z=np.exp(np.linspace(np.log(z0),np.log(zM),M)); h=np.log(zM/z0)/(M-1); p=np.minimum(f1(z),1.); I=np.concatenate([[z0**3/12],z0**3/12+np.cumsum(p[1:]**2*np.diff(z))])*UP; c=np.concatenate([[z0**2/8],z0**2/8+np.cumsum(p[1:]**2*h)])*UP; return z,h,p,np.minimum(I/z,1.)*UP,c
Z,HZ,P1,P2,CT=table()
at=lambda T,z:T[np.minimum(np.searchsorted(Z,np.maximum(z,Z[0])*(1-1e-12)),len(Z)-1)]                         # value at the next node: upper bound for increasing functions
def far(N0,nu1,R,mu,d1,N,be,xM=1e9,M=30001):
    """constants of Lemma 9.8 for |n1|<=N z/(1+z), |Psi_R|<=d1, |n2|<=d1*be*x^(-1/4); None if y or the maximum principle fails.  Arrays: cells [x_i,x_i+1], last entry: x>=xM"""
    lam=N0/nu1-1; x=np.exp(np.linspace(0,np.log(xM),M)); h=np.log(xM)/(M-1); xl,xr=x[:-1],x[1:]; X=np.append(xl,xM); p1=np.append(at(P1,xr/lam),1.); p2=np.append(at(P2,xr/lam),1.)
    P=1/X+4/3*be*X**-.25; Q=(2*N*d1*p1*P+d1**2*P**2)*UP; tQ=(2*N*d1+d1**2*P[-1])*(1/xM+16/3*be*xM**-.25)*UP; IQ=(Q[:-1].sum()*h+tQ)*UP; cQ=np.cumsum(Q[:-1]*np.diff(x))*UP       # tQ: int_xM^inf Q dx/x
    w2=np.append((mu/R+cQ)/xl,0.)*UP; w2[-1]=max((mu/R+cQ[-1])/xM,Q[-1])*UP; tw=((mu/R+cQ[-1])/xM+tQ)*UP; Iw=(mu/R+IQ)*UP; W2=np.maximum(Q,3*w2); IW2=(W2[:-1].sum()*h+tQ+3*tw)*UP    # int varpi_2 dx/x=mu/R+int Q dx/x
    w=(N*N*p2+w2)*UP; y=1-w; W=(N*N*np.maximum(p1**2,3*p2)+W2)*UP; e2=w2.max(); ym=1-N*N-e2; yR=1-mu/R
    if min(y.min(),ym)<=.1: return None
    r_=W/y*UP; D1=1.25-2*w/y-4/3*r_-1e-9; D2=D1-(N*N*p1**2+Q)/2*UP
    if D2.min()<=0: return None
    s=X**-.75*r_; b1=float((s/D1).max())*UP; b2=float((s/D2).max())*UP                                        # maximum principle: |n2|<=b1 d1 x^-1/4,  ||n2||_R<=b2 ||Psi||_R
    if b1>be: return None
    # (L1): closing condition for n1;  cells [zl,zr] of the variable z
    zl,zr=Z[:-1],Z[1:]; q1,q2,ct=P1[1:],P2[1:],CT[1:]; yz=1-N*N*q2-e2; Gz=np.exp(N*N*ct+IQ)/yR*UP; v=1/(1+zl/Gz); a=2*N*N*q2/yz*v; mx=N*N*np.maximum(q1**2,3*q2); sr=(1+zl)/zl*N*q1*mx/yz*v; z0,zM=Z[0],Z[-1]; t=Gz[-1]/zM/(1-N*N)*UP      # t: int_zM^inf dlnz/(1+z/G)
    A=N*N*z0**2/3+np.concatenate([[0],np.cumsum(a*HZ)])*UP; Areg=(A[-1]+2*N*N/ym*t)*UP; dA=2/ym*Iw*UP; At=(Areg+dA)*UP; Is=(N**3*z0**2*2+(sr*np.exp(A[1:])*HZ).sum()+3.1*N**3/ym*t*np.exp(Areg))*UP; lhs=(N0*np.exp(At)+np.exp(dA)*Is+N*np.exp(At)*IW2/ym)*UP
    # amplification F(s*)<=exp(2w/3)/(1-w exp(2w/3)) of a tail |n|<=nu, w: int W/y drho over the rays which start at r<=s*
    winf=((N*N*z0**2/3+(mx/yz*v*HZ).sum()+3*N*N/ym*t)+IW2/ym)*UP; J=np.linspace(0,M-1,400).astype(int)[1:-1]; cW=np.cumsum(r_[:-1]*h)*UP; F=lambda w:np.where(w*np.exp(2*w/3)<1,np.exp(2*w/3)/np.maximum(1-w*np.exp(2*w/3),1e-9),np.inf)*UP
    Fs=np.append(F(np.minimum(cW[J-1],winf)),F(winf)); sg=x[J]; Gb=np.exp(N*N*at(CT,sg/lam)+IQ)/yR*UP; Fe=np.sqrt(Fs[0]**2+(np.diff(Fs**2)*np.minimum(Gb/sg,1.)).sum())*UP
    # (L3): second weight;  Theta(z)=((1+z)/z)^2 ell(z) is increasing, Theta(z)<=ln(2z) for z>=1e6
    th=lambda z:np.maximum(((1+z)/z)**2*ell(z),.5)*UP; b=((1+zl)/zl)**2*ell(zr)*mx/yz*v; I2=((N*N*z0**2+(b*np.exp(A[1:])*HZ).sum()+3.1*N*N/ym*(2+np.log(zM)+1/(1-N*N))*t*np.exp(Areg))*np.exp(dA)+np.exp(At)/ym*((th(xr/lam)*W2[:-1]*h).sum()+(np.log(2*xM/lam)+4)*(tQ+3*tw)))*UP
    return dict(lhs=float(lhs),b1=b1,b2=b2,F=float(Fe),F0=float(Fs[0]),Finf=float(Fs[-1]),e2=float(e2),IQ=float(IQ),IW2=float(IW2),A=float(At),I2=float(I2),lam=float(lam),yR=yR,ym=float(ym),D1=float(D1.min()),D2=float(D2.min()),kappa=float((N*N+e2)/ym))
def middle(nb,En,h0,R,mu,rho,na,b2,its=14,step=5):
    """Lemma 9.7 on the grid l_i=i h0; nb: |n| at u0 and En: 2m(u0,r)+mu-2rho on the cells; na: bound of ||n_1||_R.  Returns a_R, ||n~||_R, parts"""
    M=len(nb); r=np.exp(np.arange(M+1)*h0); assert abs(r[-1]/R-1)<1e-12; h=h0*UP; rl,rr=r[:-1],r[1:]; k=mu/(rl-mu)*UP; kR=mu/(R-mu)*UP; dr=np.diff(r)*UP; a=(rr/rho)*np.sqrt(En)/(1-mu/rl)*UP; aR=R/rho*np.sqrt(En[-1])/(1-mu/R)*UP
    FX=lambda r:r*r/2+mu*r+mu*mu*np.log(r-mu); F2=lambda r:r**3/3+mu*r*r/2+mu*mu*r+mu**3*np.log(r-mu); nh=nb*h; best=None
    for it in range(its):
        j=np.cumsum((k*a*h)[::-1])[::-1]*UP; nt=(na+(b2+kR)*aR)*UP; cj=np.concatenate([[0],np.cumsum(j*dr)])*UP; new=a.copy(); nR=aR
        for i in range(0,M-1,step):                                                                          # starting radius r1=r_i
            r1=r[i]; e=np.exp((mu-rho)/(r1-mu)/2)*UP; X2=np.sqrt(np.maximum(F2(rr[i:])-F2(r1),0)*UP); X=(FX(rr[i:])-FX(r1))*UP; c1=np.cumsum(nh[i:]*X2); c2=np.cumsum(nh[i:][::-1])[::-1]; I0=(c1+X2*np.append(c2[1:],0.))*UP; T=e*(r1*a[i]+r1*j[i]+cj[i+1:]-cj[i]+I0)+e*e*X*nt/R
            new[i:]=np.minimum(new[i:],(T/rl[i:]+j[i:])*UP); q=(T[-1]/R)*UP
            if q<nR: nR=q; best=(float(r1),float(a[i]),float(e*r1*(a[i]+j[i])/R),float(e*(cj[-1]-cj[i])/R),float(e*I0[-1]/R),float(e*e*X[-1]*nt/R/R))
        done=abs(nR/aR-1)<1e-7 and it>4; a,aR=new,nR
        if done: break
    return float(aR),float((na+(b2+kR)*aR)*UP),best
def chain(env,old,dl,lR,mu,rho,N0,N,be,sub=10):
    """verifies: 2m_R<=mu, |Psi_R|<=d1 imply the same with strict inequalities.  Returns the constants or None"""
    nR=int(round(lR/dl)); assert abs(nR*dl-lR)<1e-9; R=float(np.exp(lR)); nb=env[0].copy(); Pb=env[1].copy(); i4=int(round(4/dl)); nb[i4:]=np.maximum(nb[i4:],old[0]); Pb[i4:]=np.maximum(Pb[i4:],old[1]); nu1=float(nb[nR:].max())*UP; mu0=np.maximum.accumulate(env[2]); PR=float(Pb[nR]); m0=float(mu0[nR]); d1=.09; rep=lambda v:np.repeat(v[:nR],sub)
    closed=False
    for it in range(30):                                                                                     # decreasing d1; the last pass (closed=True) verifies the inequalities for the d1 used in it
        f=far(N0,nu1,R,mu,d1,N,be)
        if f is None or f['lhs']>=N or f['I2']>=1: return None
        na=f['F']*nu1*np.sqrt(R/f['yR'])*UP; aR,nt,best=middle(rep(nb),rep(mu0)+mu-2*rho,dl/sub,R,mu,rho,na,f['b2'],step=20 if it<4 else 5); mu1=(m0+R*PR**2+2*aR*nt+d1**2*aR**2)*UP; D=np.sqrt(max(mu1-rho,0)/(1-2*d1**2))*UP; d=np.sqrt(PR**2+2/R*aR*(nt+D))*UP
        if d<d1 and it>=5: closed=True; break
        d1=d*1.004
    # homogeneous problem: a_R<=c_E sqrt(E) for the energy E and n=0 at the start, no tail
    cE=middle(np.zeros(nR*sub),np.ones(nR*sub),dl/sub,R,mu,rho,0.,f['b2'])[0]; hom=cE**2*(2*(f['b2']+mu/(R-mu))+d1**2)*UP; ok=bool(closed and d<d1 and mu1<mu and hom<1 and f['Finf']*N0<N)      # F(inf) N0<N: used in the proof of Lemma 9.8(b)
    return dict(ok=ok,R=R,lR=lR,mu=mu,mu1=float(mu1),rho0=rho,nu1=nu1,N0=N0,N=N,be=be,d1=float(d1),d1_new=float(d),aR=aR,nt=nt,na=float(na),mu0=m0,PsiR=PR,D=float(D),cE=cE,hom=float(hom),best=best,**f)
if __name__=='__main__':
    a=sys.argv; o,s,t,x=[json.load(open(q)) for q in a[1:5]]; env=np.array(o['env']); dl=o['dl']; rho=t['rho0']; lR,mu=float(a[6]),float(a[7]); N0=float(a[8]) if len(a)>8 else .31
    old=np.maximum(o['old'],s['old']); assert o['ages']==s['ages'] and o['lmin']>max(lR+.1,4.1) and old[0]<=old[1] and old[1]**2<=old[2] and 3*old[1]*old[2]<old[0]*(1-3*old[2])       # hypotheses of Lemma 9.1' for the older rays
    nu=x['old'][0]; assert x['old'][1]<=nu and x['old'][2]<=nu*nu and nu<N0                                    # rays present at u=-1: (F12), Lemma 9.1 with this nu
    best=None
    for be in(.012,.016,.02,.03):
        for N in np.arange(N0+.03,.41,.005):
            c=chain(env,old,dl,lR,mu,rho,N0,float(round(N,4)),be)
            if c and (best is None or c['mu1']<best['mu1']): best=c
        if best: break
    assert best is not None,'the far region does not close'; c=best
    print('cone u0: |n|, |Psi|, 2m/r_b at l=0,1,2,3,4,5: '+'; '.join('%.4f %.4f %.4f'%tuple(env[:,int(round(l/dl))]) for l in range(6)))
    print('R=%.1f r_b, mu*=%.3f, rho0=%.4f, nu1=%.5f, 2m(u0,R)<=%.4f, |Psi(u0,R)|<=%.4f'%(c['R'],mu,rho,c['nu1'],c['mu0'],c['PsiR'])); print('far region: N0=%.2f (initial rays |n|<=%.4f), N=%.3f: closing %.4f<N; beta=%.4f<=%.3f, D1>=%.3f, D2>=%.3f, beta2=%.4f; F=%.3f (F(inf)=%.2f); second weight %.3f<1'%(N0,nu,c['N'],c['lhs'],c['b1'],c['be'],c['D1'],c['D2'],c['b2'],c['F'],c['Finf'],c['I2']))
    print('middle region: ||Psi||_R<=%.4f, ||n~||_R<=%.4f (best r1=%.2f, a(r1)<=%.2f, parts %.3f %.3f %.3f %.3f); c_E=%.4f, homogeneous condition %.4f<1'%(c['aR'],c['nt'],*c['best'],c['cE'],c['hom'])); print('result: 2m_R<=%.4f<mu*=%.4f, |Psi_R|<=%.4f<delta1=%.4f, D<=%.3f   %s'%(c['mu1'],mu,c['d1_new'],c['d1'],c['D'],'OK' if c['ok'] else 'FAILS')); json.dump(c,open(a[5],'w'),indent=1)
