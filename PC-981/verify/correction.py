"""STEP X0 (rigorous).  The exact critical solution y_* and the exact growing mode e_* against the orders 0 and 1 (in A) of the stage A polynomials of manifold.py.
(1) eigenvector: S_B E0=-lam E0+d with |d|<=2 pi Gamma lam sup|rho| (eigenmode.py).  With the Riesz projections P of S_B on X_D and P_* of S_* on X_D' for the disc
    |z+100.15|<60:  E1=P E0, |E1-E0|<=|R||d|;  E2=P_*E1, |E2-E1|<=|R_*||S_*-S_B||E1|;  E2 is the exact eigenvector.  This also gives a sharper enclosure of lambda_1.
(2) for all S: |Eh_*(S)-Eh_a(S)|<=eE on D';  (3) beta (shift part of the mode): beta_S+mu(eta-1)beta_eta+(nu-mu)beta=-mu B/(2q) G[Eh], polynomial beta_a with residual,
    maximum principle along characteristics;  (4) e_*=sc*J(Eh_*,beta_*) (structure lemma) against sc*J(E_a,beta_a) by Cauchy estimates;
(5) the exact polynomials y_a, sc*J(E_a,beta_a) against the coefficients of A^0,A^1 on every S-panel;  (6) effect of the replacement of the orders 0,1 on the residual.
usage: correction.py bgqH.txt background_cert.npz mode.txt evolve.npz spectrum.json existence.json eigenmode.json manifold_A.npz manifold_A_res.json out.json
       correction.py patch (the first 8 arguments) patch.npz     writes the correctly rounded coefficients of the exact orders 0,1 for `manifold.py P'"""
import sys,json,time,os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np,fc,certify_background as cb,kmatrix as km,spectrum as spm; from fc import *; from flint import acb_mat
INF=1+1e-9; up_=lambda x:float(arb(x).upper())*INF
def main(a):
    patch=a[1]=='patch'; a=a[:1]+a[2:] if patch else a; t0=time.time(); say=lambda *x:print(*x,' [%.0fs]'%(time.time()-t0),flush=True); J=json.load(open(a[2].replace('.npz','.json'))); ex=json.load(open(a[6])); em=json.load(open(a[7])); sp=json.load(open(a[5])); mA=np.load(a[8]); mR=None if patch else json.load(open(a[9])); PT={}; sc=float(mA['scale']); semi1=tuple(J['semi']); bb=tuple(J['b']); semi=tuple(int(v) for v in np.load(a[4])['semi']); semp=(60,1000)
    _,mu,q_,H_=cb.approx(a[1],semi1,300); L=open(a[3]).read().split('\n'); M,N0,*_=map(int,L[0].split()); nu=arb(L[1]).mid(); E_=cb.dft(arb_mat([[arb(t).mid() for t in l.split()] for l in L[2:2+N0]]),M,N0,1); flint.ctx.prec=256
    # geometry of the confocal ellipses D' c D c D1
    b=float(X.b.mid()); ax=lambda s:np.sqrt(b*b/4+(s[0]/s[1])**2); P=lambda s,t:b/2+ax(s)*np.cos(t)+1j*s[0]/s[1]*np.sin(t); th=np.linspace(0,2*np.pi,20001); lip=ax(semi1)*np.pi/20000; dist=lambda s,w:min(abs(w-v).min() for v in P(s,th[::4]))-4*lip
    d1=dist(semi,P(semp,th)); d2=dist(semp,P((30,1000),th)); d3=dist((30,1000),np.linspace(0,b,20001)+0j); d4=dist(semp,np.linspace(0,b,20001)+0j); diam=ax(semp)+abs(1-b/2)+1e-9; ell=(b/2+ax(semi))*INF; assert min(d1,d2,d3,d4)>0
    # ---- (1),(2)
    s=spm.Spec(a[4]); c=-100.15346556; rad=60.; R,_c=s.circle(c,rad); assert s.eps*R<1; Rb=R/(1-s.eps*R)*INF; Gam=ex['Gamma']; lam=(2*arb.pi()*nu).exp(); lf=float(lam.mid()); d=2*np.pi*Gam*lf*em['rho']*INF; near=rad-abs(lf+c)-1e-9; assert near>59
    others=[v for v in sp['enclosures'] if abs(v[0]-c)>1e-2]; assert sp['certified'] and len(others)==3 and all(abs(v[0]-c)-v[1]>rad for v in others) and 100.2-60>sp['r']      # exactly one eigenvalue of S_B (and of S_*) in the disc
    fc.setup(bb,semi1,256,(0,1)); rho=rho_of(bb,semi); nE=up_(E_.norm(rho)); e10=rad/near*Rb*d*INF; zmin=abs(c)-rad-1e-6; dS,dK=ex['dS'],ex['dK']; Rp=(1+Rb*Gam)/zmin*INF; assert Rp*dS<.5; Rs=Rp/(1-Rp*dS)*INF
    n1=nE+e10; e21=rad/near*1.001*Rs*dS*n1*INF; e0=float(max((abs(sum((E_.a[k,0].real*2 for k in range(E_.K+1)),arb(0))).lower(),arb(0)),key=float))*(1-1e-9); assert e0>10*(e10+e21); dl=(rad*Rb*d/(e0-e10)+rad*Rs*dS*n1/(e0-e10-e21))*INF; lam1=lam+arb(0,dl); T=arb(ex['T']); gam=T/lam1.log()
    say('circle |z+100.15|=60: |(z-S_B)^-1|<=%.4g (%d nodes); |d|<=%.2e; |E1-E0|<=%.2e, |E2-E1|<=%.2e'%(Rb,s.nodes,d,e10,e21)); say('lambda_1 = '+lam1.str(30)); say('ln lambda_1 = '+lam1.log().str(30)+'   gamma = '+gam.str(30)); dnu=dl/lf*INF
    eE=(dS*(n1+e21)+Gam*(e10+e21)+2*np.pi*Gam*lf*em['rho']+6.4*dnu*nE)*INF; say('sup_S |Eh_*-Eh_a| on D\' <= %.2e'%eE)
    # ---- polynomials (exact) used as reference; ey: sup|y_*-ref| on D for real S
    fc.setup(bb,semi1,256,(1,2)); qt,Ht,Et=[FC(v.a,v.par) for v in (q_.trunc(80,240),H_.trunc(80,240),E_.trunc(80,220))]; eSt=max(up_((q_-qt).norm()),up_((H_-Ht).norm()))      # on the strip |Im S|<=1/2 (used for S-derivatives only)
    fc.setup(bb,semi,256,(0,1)); eT=[up_((v-w).norm()) for v,w in ((q_,qt),(H_,Ht),(E_,Et))]; ey=(max(eT[:2])+ex['dist_y'])*INF; eE=(eE+eT[2])*INF; say('truncation (real S): %.1e %.1e %.1e, strip %.1e'%(*eT,eSt))
    cb.STRIP=(0,1); f=cb.background(a[1],semp,60,300,200,short=True)[2]; cb.STRIP=(1,2); fc.setup(bb,semp,200,(0,1)); K,N=64,300; mf=float(mu.mid()); pr=lambda *g:prod(K,N,*g); B=trace(qt,0)*2       # multipliers with errors on R x D'; pr=lambda *g:prod(K,N,*g); B=trace(qt,0)*2
    def FE(E): e=E-pr(f['i0'],avg(pr(qt,E))); L=teta(avg(pr(f['m3'],e))).trunc(K,N); G=pr(f['i0'],avg(pr(f['gq'],L))); return -pr(B*(mu/2),f['iq'],G)
    F=FE(Et); say('F[E_a]: sup %.3g, error %.1e'%(float(F.norm()),float(F.err)))
    nb=200; two=2/X.b; Tm=[[arb(0)]*(nb+1) for _ in range(nb+1)]                # matrix of mu(eta-1)d/deta=mu(w+1-2/b)d/dw in the basis T_n
    for m in range(1,nb+1):
        dc=[arb(0)]*(nb+2)
        for k in range(m-1,-1,-2): dc[k]=arb(2*m) if k else arb(m)
        for k in range(m):
            if (m-k)%2==0: continue
            v=dc[k]; Tm[k][m]+=v*(1-two)*mu
            if k==0: Tm[1][m]+=v*mu
            else: Tm[k+1][m]+=v*mu/2; Tm[k-1][m]+=v*mu/2
    KB=60; be=zeros(KB,nb)
    for k in range(KB+1):
        z=acb(nu-mu,arb(k)); x=[acb(0)]*(nb+1)
        for n in range(nb,-1,-1): x[n]=(F.a[k,n]-sum((x[m]*Tm[n][m] for m in range(n+1,nb+1)),acb(0)))/(z+Tm[n][n]); x[n]=acb(x[n].real.mid(),x[n].imag.mid())
        be[k]=x
    be=FC(be,0); de=deta(be); rb=be.dS()+(teta(de)-de)*mu+be*(nu-mu)-F; rbn=up_(rb.norm()); Bv=mA['beta']; say('beta: residual %.2e; sup|beta|<=%.3f; largest difference to the table of manifold.py %.1e'%(rbn,float(be.norm()),max(abs(complex(float(be.a[k,n].real),float(be.a[k,n].imag))-Bv[k,n]) for k in range(41) for n in range(89))))
    nD=lambda F_:up_(F_.norm()); mb=nD(B*(mu/2)); biq=(mb*nD(f['iq']))*INF; b_=[nD(qt),nD(f['i0']),nD(f['m3']),nD(f['gq']),biq,0.,0.]; norm=km.chain(b_,[0]*7,ell)[0]
    # changes of the multipliers from y_a to y_*  (existence.py: `er' bounds the change of every multiplier, including mu B/(2q), on D')
    dy=ex['dist_y']; big=ex['er']*INF; assert 0<big<1e-30; chg=km.chain(b_,[big]*7,ell)[1]; dmu=ex['dist_mu']; ebe=((norm*eE+chg*(nE+eE)+rbn+dmu*(1+diam)*nD(de)+(mf*dnu+dnu+dmu)*nD(be))/(float((nu-mu).lower())-1e-9))*INF; say('|F| as an operator <=%.3g; sup_S |beta_*-beta_a| on D\' <= %.2e'%(norm,ebe))
    # ---- (4) e=J(E,beta): a=beta(S,0), bt=beta+(eta-1)a, c=(q bt)_eta(S,1);  dH=E+a H_S/mu+bt H_eta, dq=(q bt)_eta+a q_S/mu-c q
    at=trace(be,0); at=FC(at.a,0); em1=zeros(0,1); em1[0,0]=acb(X.b/2-1); em1[0,1]=acb(X.b/2); em1=FC(em1); bt=be+mul(em1,at); dqb=deta(mul(qt,bt)); cc=trace(dqb,1); im=1/mu; e1H=(Et+mul(at,Ht.dS())*im+mul(bt,deta(Ht)))*arb(sc); e1q=(dqb+mul(at,qt.dS())*im-mul(cc,qt))*arb(sc)
    # y_*-ref in S: |(y_a-ref)_S|<=2 err (strip 1/2); |(y_*-y_a)_S|<=mu(|eta-1||(y_*-y_a)_eta|+|N(y_*)-N(y_a)|)+...<=1e12 dy (Cauchy, |DN|<=L*1 crude)
    eS=2*eSt+mf*(diam*dy/d1+ex['L']*dy)+dmu*1e6+ex['eps']; eta_=ey/d1; ebt=ebe*(1+diam); nbt=nD(bt); na=nD(at); nHS,nqS,nHe,nqe=nD(Ht.dS()),nD(qt.dS()),nD(deta(Ht)),nD(deta(qt)); nc=nD(cc); nq=nD(qt)
    eH=sc*(eE+(ebe*(nHS+eS)+na*eS)/mf*1.001+na*nHS*dmu/mf**2*1.01+ebt*(nHe+eta_)+nbt*eta_)*INF; e1=(ey*(nbt+ebt)+nq*ebt)*INF; edq=e1/d2; eq=sc*(edq+(ebe*(nqS+eS)+na*eS)/mf*1.001+na*nqS*dmu/mf**2*1.01+edq*(nq+ey)+nc*ey)*INF; ez=eH/d4*INF
    say('exact mode against polynomial mode on [0,b]: |dq|<=%.2e |dH|<=%.2e |dH_eta|<=%.2e;  critical solution: %.1e, H_eta %.1e'%(eq,eH,ez,ey,ey/d4))
    # ---- (5) comparison with the panel polynomials (coefficients of (A/A1)^m, m=0,1)
    A1=float(mA['A1']); PN=int(mA['P']); Lp=36; hw=np.pi/PN; r_=(.5/hw)+np.sqrt((.5/hw)**2+1); r_*=1-1e-9; pi=arb.pi(); tn=[(pi*(2*i+1)/(2*(Lp+1))) for i in range(Lp+1)]; VI=arb_mat([[(tn[i]*l).cos()*(1 if l==0 else 2)/(Lp+1) for i in range(Lp+1)] for l in range(Lp+1)]); D={}
    def strip_norm(F_,z=False): X.strip=arb(1)/2; v=F_.colsum(); X.strip=arb(0); return up_(sum((c*(n*n*2/X.b if z else 1) for n,c in enumerate(v)),arb(0)))
    for m,(rq,rH) in enumerate(((qt,Ht),(e1q*arb(A1),e1H*arb(A1)))):
        for nm,F_ in(('q',rq),('H',rH)):
            itp=4*r_**-Lp/(r_-1); sn=itp*strip_norm(F_); sz=itp*strip_norm(F_,True); js=[F_.par+2*k for k in range(F_.K+1)]; Rm=arb_mat([[F_.a[k,n].real for n in range(F_.N+1)] for k in range(F_.K+1)]); Im=arb_mat([[F_.a[k,n].imag for n in range(F_.N+1)] for k in range(F_.K+1)])
            for ip in range(PN):
                S=[2*pi*(ip+(1+t.cos())/2)/PN for t in tn]; cf=VI*(arb_mat([[(s_*j/2).cos()*(2 if j else 1) for j in js] for s_ in S])*Rm-arb_mat([[(s_*j/2).sin()*(2 if j else 1) for j in js] for s_ in S])*Im); pc=mA['%s%d'%(nm,ip)][m]; v=z=arb(0)
                if patch: PT['%s%d_%d'%(nm,ip,m)]=np.array([[float(cf[l,n].mid()) if n<=F_.N else 0. for n in range(pc.shape[1])] for l in range(pc.shape[0])])      # correctly rounded coefficients
                for l in range(Lp+1):
                    for n in range(max(F_.N+1,pc.shape[1])):
                        e=cf[l,n] if n<=F_.N else arb(0)
                        if l<pc.shape[0] and n<pc.shape[1]: e=e-arb(pc[l,n])
                        e=abs(e); v+=e; z+=e*n*n
                D.setdefault((nm,m),[]).append((up_(v)+sn,up_(z*2/X.b)+sz))
        say('order %d: sup|exact polynomial - stage A polynomial|: q %.2e  H %.2e  H_eta %.2e (interpolation in S: %.0e)'%(m,max(v[0] for v in D['q',m]),max(v[0] for v in D['H',m]),max(v[1] for v in D['H',m]),sn))
    if patch: np.savez(a[9],**PT); say('orders 0,1 (rounded exact coefficients) saved'); return
    dq=(max(v[0] for v in D['q',0])+ey+max(v[0] for v in D['q',1])+A1*eq)*INF; dH=(max(v[0] for v in D['H',0])+ey+max(v[0] for v in D['H',1])+A1*eH)*INF; dz=(max(v[1] for v in D['H',0])+ey/d4+max(v[1] for v in D['H',1])+A1*ez)*INF
    # ---- (6) N(Y+Delta)-N(Y), |A|=A1: sup bounds on eta-cells (profiles 'cells' of manifold_residual.py); the orders >=2 in A of an analytic function are bounded by 3 sup
    out=np.zeros(3); dpm=dlm=dkm=0.
    for ip in range(PN):
        o=mR[str(ip)]; z={k:np.array(v) for k,v in o['cells'].items()}; et=z['eta']; e0,e1=et[:-1],et[1:]; h_=np.diff(et); q,g,k,He,hi,lo=[z[c]*INF for c in('q','g','k','He','a0hi','a0lo')]; p=(z['p']+z['e_p'])*INF; g=g*(1+z['e_g'])*INF; k=(k+z['e_k'])*INF; lo=lo/INF**2-dq; B_=o['sup_B']*INF; assert lo.min()>0; i0=np.where(e0>0,1/np.maximum(e0,1e-300),np.inf)
        def av(F,m):                                              # sup over each cell of eta^-(m+1) int_0^eta F e^m de: monotone on every cell
            c_=np.concatenate([[0.],np.cumsum(F*(e1**(m+1)-e0**(m+1))/(m+1))]); r=c_[1:]/e1**(m+1); r[1:]=np.maximum(r[1:],c_[1:-1]/e0[1:]**(m+1)); return r*INF
        rq=av(q+dq,0)/lo; os_=np.cumsum(h_*He)*INF; dp=(av(dq*He+(hi+dq)*dz,1)+p*(2*hi*dq+dq*dq))/lo**2*INF; DP=(dH+dq*os_/lo)*(1+rq)*INF; dp=np.minimum(dp,(DP*i0+p*dq)/lo*INF); xp=np.minimum(hi*e1*p,o['sup_xp']+hi*e1*z['e_p'])*INF; DP=np.minimum(DP,e1*((hi+dq)*dp+p*dq)*INF)
        dlg=np.cumsum(h_*(DP*(p+dp)*(q+dq)+xp*dp*(q+dq)+xp*p*dq))*INF; dg=g*np.expm1(dlg)*INF; XE=np.minimum(hi*p,xp*i0)*INF; DE=np.minimum((hi+dq)*dp+p*dq,DP*i0)*INF; dk=(.5*e1*av(DE*(2*XE+DE)*(g+dg)*(q+dq)+XE**2*dg*(q+dq)+XE**2*g*dq,2)+k*(2*hi*dq+dq*dq))/lo**2*INF
        at1=(e0<=1+1e-9)&(e1>=1-1e-9); k1,dk1=k[at1].max(),dk[at1].max(); W=.5*xp*p*g+3*k; dW=.5*(DP*(p+dp)*(g+dg)+xp*dp*(g+dg)+xp*p*dg)+3*dk; f3=lambda b,db,x,dx,y,dy_:db*(x+dx)*(y+dy_)+b*dx*(y+dy_)+b*x*dy_
        r=[f3(B_,2*dq,k,dk,q,dq)+f3(B_,2*dq,k1,dk1,q,dq),f3(B_,2*dq,k,dk,xp,DP),f3(B_,2*dq,k,dk,He,dz)+f3(B_,2*dq,q,dq,p,dp)*(W+dW)+B_*q*p*dW]; out=np.maximum(out,[3*mf*float(v.max())*INF for v in r]); dpm,dlm,dkm=max(dpm,dp.max()),max(dlm,dlg.max()),max(dkm,dk.max())
    say('replacement of the orders 0,1: |Delta_q|<=%.2e |Delta_H|<=%.2e |Delta_H_eta|<=%.2e |Delta_p|<=%.2e; residual corrections (q,H,H_eta) %s'%(dq,dH,dz,dpm,' '.join('%.2e'%v for v in out*INF)))
    json.dump(dict(corr=[float(v)*INF for v in out],delta={k_:float(v) for k_,v in dict(q=dq,H=dH,Z=dz,p=dpm,lng=dlm,k=dkm).items()},lam=lam1.str(40),gamma=gam.str(40),period=lam1.log().str(40),dlam=float(dl),eE=eE,ebeta=ebe,eq=eq,eH=eH,ez=ez,Rb=Rb),open(a[10],'w'),indent=1)
if __name__=='__main__': main(sys.argv)
