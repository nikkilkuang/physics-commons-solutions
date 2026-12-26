"""Growing mode to high precision.  E=e^{nu S}Eh, Eh 2pi-antiperiodic:   Eh_S+mu(eta-1)Eh_eta+nu Eh=K(S)Eh   (K: see kmatrix.py; background q_a,H_a).
solve  : two-grid Newton-GMRES as in background.py (NOT rigorous), result: table of Chebyshev coefficients of Eh and nu.
certify: rigorous bound of the residual rho of the exact polynomial Eh_a on R x D (nodes in S + trigonometric interpolation as in certify_residual.py),
         and from it an enclosure of the eigenvalue: with E0=Eh_a(0), lam=e^{2 pi nu}, (S_B+lam)E0=d, |d|<=2 pi Gamma max(1,lam) sup|rho|, and P the Riesz
         projection of S_B for the circle |z+lam_c|=rad (spectrum.py):  |lam_1-lam|<=|P||d|/|P E0|.
usage: eigenmode.py solve bgqH.txt M N Mc Nc out.txt prec | eigenmode.py certify bgqH.txt background_cert.json mode.txt spectrum.json evolve.npz existence.json out.json M'(odd) N prec nproc"""
import sys,time,json,numpy as np
from numpy.polynomial import chebyshev as C
def solve(bg,M,N,Mc,Nc,out,prec):
    import flint,scipy.linalg.lapack as lap; from flint import arb,arb_mat; import certify_background as cb,fc; from background_newton import np_ops,tder,HP,amat
    t0=time.time(); say=lambda *a:print(*a,'%.0fs'%(time.time()-t0),flush=True); b,mu,q,H=cb.approx(bg,(85,1000),prec); bf=b[0]/b[1]; pi=arb.pi(); hp=HP(M,N,b); n1=max(q.N,H.N)+1
    def values(F):
        K=min(F.K,110); R=arb_mat([[F.a[k,n].real for n in range(F.N+1)] for k in range(K+1)]); I=arb_mat([[F.a[k,n].imag for n in range(F.N+1)] for k in range(K+1)]); js=[F.par+2*k for k in range(K+1)]; cs=[(pi*j/(2*N)).cos() for j in range(4*N)]
        Tm=arb_mat([[cs[(n*(2*i+1))%(4*N)]*((-1)**n) for i in range(N)] for n in range(F.N+1)]); Er=arb_mat([[(hp.S[k]*j/2).cos()*(2 if j else 1) for j in js] for k in range(M)]); Ei=arb_mat([[(hp.S[k]*j/2).sin()*(2 if j else 1) for j in js] for k in range(M)]); return ((Er*R-Ei*I)*Tm).transpose()
    qv,Hv=values(q),values(H); say('background values'); f=lambda fun:arb_mat([[fun(i,k).mid() for k in range(M)] for i in range(N)]); P=hp.P; x=P*qv; Y=P*f(lambda i,k:Hv[i,k]*qv[i,k]); Ps=f(lambda i,k:Hv[i,k]-Y[i,k]/x[i,k]); G=P*f(lambda i,k:Ps[i,k]**2*qv[i,k]/x[i,k]); g=f(lambda i,k:G[i,k].exp()); Z=P*f(lambda i,k:g[i,k]*qv[i,k]); ka=f(lambda i,k:(g[i,k]-Z[i,k]/x[i,k])/(2*x[i,k])); c0=arb_mat([[(-1)**n for n in range(N)]])*hp.Vi; qb=c0*qv; muB=[2*mu*qb[0,k] for k in range(M)]; He=hp.D*Hv
    m1=qv; m2=f(lambda i,k:1/x[i,k]); m3=f(lambda i,k:2*Ps[i,k]/x[i,k]*qv[i,k]); m4=f(lambda i,k:g[i,k]*qv[i,k]); m5=f(lambda i,k:muB[k]/2*(He[i,k]/qv[i,k]-Ps[i,k]/x[i,k])); m6=f(lambda i,k:muB[k]/2*Ps[i,k]/x[i,k]*g[i,k]); m7=f(lambda i,k:muB[k]*ka[i,k]); had=lambda A,B:f(lambda i,k:A[i,k]*B[i,k])
    def KE(E): e=E-had(m2,P*had(m1,E)); L=P*had(m3,e); Gg=had(m2,P*had(m4,L)); return f(lambda i,k:m5[i,k]*Gg[i,k]+m6[i,k]*L[i,k]+m7[i,k]*e[i,k])
    tof=lambda A:np.array([[float(A[i,k].mid()) for k in range(A.ncols())] for i in range(A.nrows())]); fm=[tof(m) for m in(m1,m2,m3,m4,m5,m6,m7)]; o=np_ops(N,bf); fP,fD,fe=o['P'],o['D'],o['e'][:,None]; muf=float(mu.mid()); S=2*np.pi*np.arange(M)/M; tw=np.exp(-1j*S/2)[:,None]; kf=np.fft.fftfreq(M,1/M); kka=kf+.5
    fa=lambda v:np.fft.fft(v*tw,axis=0); ia=lambda F:(np.fft.ifft(F,axis=0)*np.conj(tw)).real
    def fK(m,Pm,E): e=E-m[1]*(Pm@(m[0]*E)); L=Pm@(m[2]*e); return m[4]*(m[1]*(Pm@(m[3]*L)))+m[5]*L+m[6]*e
    # coarse problem (sampled background), start vector from the coarse eigenproblem
    oc=np_ops(Nc,bf); Vc=C.chebvander(oc['w'],Nc-1); W=C.chebvander(oc['w'],N-1)@o['Vi']; Sc=2*np.pi*np.arange(Mc)/Mc
    def rs(A,anti): F=np.fft.fft(A*(np.exp(-1j*S/2)[None,:] if anti else 1),axis=1)/M; kk=kf+(.5 if anti else 0); return np.real(W@F @ np.exp(1j*np.outer(kk,Sc)))
    mc=[rs(m,a) for m,a in zip(fm,(0,0,1,0,1,1,0))]; Da=tder(Mc)[1]; nc=Mc*Nc; A=np.zeros((nc+1,nc+1),order='F'); Kc=np.zeros((Mc,Nc,Nc)); I=np.eye(Nc); ii=np.arange(Nc)
    for k in range(Mc):
        mk=[m[:,k:k+1] for m in mc]; Kc[k]=fK(mk,oc['P'],I)
        for l in range(Mc): A[k*Nc+ii,l*Nc+ii]+=Da[k,l]
        a=slice(k*Nc,(k+1)*Nc); A[a,a]+=muf*(oc['e']-1)[:,None]*oc['D']-Kc[k]
    nu=np.log(100.15346556)/(2*np.pi); B=A[:nc,:nc]+(nu+1e-6)*np.eye(nc); lu,piv,_=lap.dgetrf(B); v=np.random.default_rng(0).normal(size=nc)
    for _ in range(4): v,_=lap.dgetrs(lu,piv,v); v/=v[abs(v).argmax()]
    v/=v.reshape(Mc,Nc)[0]@oc['Vi'][0]; nu=nu+1e-6-(v@(B@v))/(v@v)*1.0; A[np.arange(nc),np.arange(nc)]+=nu; A[:nc,nc]=v; A[nc,:Nc]=oc['Vi'][0]; Ec=v.reshape(Mc,Nc); lu,piv,_=lap.dgetrf(A); say('coarse nu',nu,'lambda',np.exp(2*np.pi*nu))
    kc=np.fft.fftfreq(Mc,1/Mc); F=np.fft.fft(Ec*np.exp(-1j*Sc/2)[:,None],axis=0)/Mc; E0=np.real(np.exp(1j*np.outer(S,kc+.5))@F @ np.linalg.inv(Vc).T@o['V'][:,:Nc].T)      # M x N start (interpolation of the coarse solution)
    nn=M*N; Tr=np.triu(muf*(o['Vi']@((fe-1)*fD)@o['V'])); dg=np.diag(Tr); vi0=o['Vi'][0]; low=(kf>=-(Mc//2))&(kf<Mc//2); Vci=np.linalg.inv(Vc)
    def J(z,E,nu): a=z[:nn].reshape(M,N); r=ia(1j*kka[:,None]*fa(a))+(muf*(fe-1)*(fD@a.T)+nu*a.T-fK(fm,fP,a.T)).T+z[-1]*E; return np.concatenate([r.ravel(),[a[0]@vi0]])
    def Ts(R,nu):
        R=R.T.copy(); z=1j*kka+nu
        for hi in range(N,0,-40):
            lo=max(0,hi-40)
            if hi<N: R[lo:hi]-=Tr[lo:hi,hi:]@R[hi:]
            for n in range(hi-1,lo-1,-1): R[n]=(R[n]-Tr[n,n+1:hi]@R[n+1:hi])/(z+dg[n])
        return R.T
    def pre(r,E,nu):
        R=fa(r[:nn].reshape(M,N))@o['Vi'].T; R[np.ix_(low,np.arange(Nc))]=0; z=np.concatenate([(ia(Ts(R,nu))@o['V'].T).ravel(),[0.]]); r2=r-J(z,E,nu); R=fa(r2[:nn].reshape(M,N))@o['Vi'].T; a=np.real(np.exp(1j*np.outer(Sc,kka[low]))@R[low][:,:Nc])/M@Vc.T; y,_=lap.dgetrs(lu,piv,np.concatenate([a.ravel(),[r2[-1]]])); a=y[:nc].reshape(Mc,Nc)@Vci.T; Q=np.zeros((M,N),complex); Q[low,:Nc]=np.exp(-1j*np.outer(kka[low],Sc))@a*(M/Mc); return z+np.concatenate([(ia(Q)@o['V'].T).ravel(),[y[-1]]])
    def gmres(r,E,nu,itmax=30,tol=1e-8):
        be=np.linalg.norm(r); Q=[r/be]; Zs=[]; Hm=np.zeros((itmax+1,itmax))
        for j in range(itmax):
            z=pre(Q[j],E,nu); Zs.append(z); w=J(z,E,nu)
            for _ in range(2):
                for i in range(j+1): h=Q[i]@w; Hm[i,j]+=h; w=w-h*Q[i]
            Hm[j+1,j]=np.linalg.norm(w); Q.append(w/Hm[j+1,j]); e1=np.zeros(j+2); e1[0]=be; y,*_=np.linalg.lstsq(Hm[:j+2,:j+1],e1,rcond=None); rr=np.linalg.norm(Hm[:j+2,:j+1]@y-e1)/be
            if rr<tol: break
        return sum(c*z for c,z in zip(y,Zs)),j+1,rr
    E=amat(E0.T); nua=arb(float(nu)); vih=arb_mat([[hp.Vi[0,i] for i in range(N)]])
    for it in range(40):
        ES=(hp.Da*E.transpose()).transpose(); Ee=hp.D*E; KEv=KE(E); r=np.array([[float((ES[i,k]+mu*hp.e1[i]*Ee[i,k]+nua*E[i,k]-KEv[i,k]).mid()) for i in range(N)] for k in range(M)]); s0=float(((vih*E)[0,0]-1).mid()); r=np.concatenate([r.ravel(),[s0]]); sc=abs(r).max(); z,ni,rr=gmres(-r/sc,tof(E).T,float(nua.mid())); z*=sc; dE=z[:nn].reshape(M,N); E=arb_mat([[(E[i,k]+arb(dE[k,i])).mid() for k in range(M)] for i in range(N)]); nua=(nua+arb(z[-1])).mid(); say(it,'|R| %.2e |d| %.2e gmres %d (%.0e) lambda %s'%(sc,abs(z).max(),ni,rr,(2*pi*nua).exp().str(40,radius=False)))
        if abs(z).max()<2.0**(12-prec)*1e3: break
    c=hp.Vi*E; dg_=int(prec*.30103)
    with open(out,'w') as fo:
        fo.write('%d %d %d %d\n%s\n'%(M,N,b[0],b[1],nua.str(dg_,radius=False)))
        for n in range(N): fo.write(' '.join(c[n,k].mid().str(dg_,radius=False) for k in range(M))+'\n')
    say('saved',out)
def initc(bg,mode,semi1,N,prec):
    import slices as sl,fc,certify_background as cb; from flint import arb,arb_mat
    sl.init(bg,semi1,N,prec); L=open(mode).read().split('\n'); M,N0,*_=map(int,L[0].split()); nu=arb(L[1]).mid(); tab=arb_mat([[arb(t).mid() for t in l.split()] for l in L[2:2+N0]]); E=cb.dft(tab,M,N0,1); sl.G.update(E=E,ES=E.dS(),nu=nu)
def residual(a):
    import slices as sl; from slices import P1,avg_,eta_,tmul,der,full; from flint import arb
    i,M=a; G=sl.G; S=2*arb.pi()*i/M; f=sl.functions(S); mB=f['B']*G['mu']; E=sl.slice_(G['E'],S); ES=sl.slice_(G['ES'],S); e=E-f['i0']*avg_(f['q']*E); L=eta_(avg_((f['phx']*f['q']).sc(2)*e)); Gg=f['i0']*avg_(f['gq']*L); KE=(f['psx']*Gg+(f['phx']*f['g'])*L).sc(mB/2)+(f['kap']*e).sc(mB); r=ES+(P1(tmul(der(E).c))-der(E)).sc(G['mu'])+E.sc(G['nu'])-KE; return float(r.norm().upper())*(1+1e-12)
def certify(bg,cert,mode,spec,evo,exist,out,M,N,prec,npr):
    from multiprocessing import Pool; import slices as sl,fc,kmatrix as km; from flint import arb
    t0=time.time(); J=json.load(open(cert)); semi1=tuple(J['semi']); s1=J['strip'][0]/J['strip'][1]; INF=1+1e-9
    with Pool(npr,initc,(bg,mode,semi1,N,prec)) as p: r=max(p.map(residual,[(i,M) for i in range(M)],chunksize=4))
    initc(bg,mode,semi1,20,prec); G=sl.G; E=G['E']; nu=G['nu']; lam=(2*arb.pi()*nu).exp(); up=lambda x:float(arb(x).upper())*INF; nm=[J['norm_D1'][k] for k in('q','i0','m3','gq','m5','m6','m7')]; BK=km.chain(nm,[0]*7,up(fc.X.etamax))[0]; Ee=fc.deta(E); B0=(up(E.dS().norm())+2.2*up(G['mu'])*up(Ee.norm())+(up(nu)+BK)*up(E.norm())); al=4*B0*np.exp(-s1*(M-1)/2)/(1-np.exp(-s1)); rho=(sl.lebesgue(M)*r+al)*INF
    sp=json.load(open(spec)); ex=json.load(open(exist)); c,rad=[v for v in sp['enclosures'] if abs(v[0]+100.15)<1][0]; Rc=[R for (v,R) in sp['circle_resolvent'] if abs(v+100.15)<1][0]; Rb=Rc/(1-sp['eps']*Rc); lf=float(lam.mid()); Gam=ex['Gamma']; e0=fc.FC(E.a,E.par); l0=sl.slice_(E,arb(0)); ch=sl.coshn(len(l0.c),fc.rho_of(fc.X.bb,tuple(ex_semi(evo)))); E0inf=abs(l0.c[0]).lower(); E0inf=float(E0inf)*(1-1e-12)      # |E0|_D >= |coefficient of T_0|
    P=rad*Rb*INF; d=2*np.pi*Gam*lf*rho*INF; dist=rad-abs(lf+c)-1e-9*rad; assert dist>0; PE=E0inf-P*d/dist*INF; dl=P*d/PE*INF
    # exact background: operators on X_{D'}: P'=S_B P S_B/lam^2, |S_*-S_B|<=dS
    Pp=Gam**2*P/lf**2*1.01*INF; dstar=(d+ex['dS']*up(E.norm()))*INF; cc=Pp*dstar/E0inf*1.01*INF; assert ex['product']<1
    print('residual at nodes %.2e, aliasing %.1e, sup_{RxD}|rho|<=%.2e; |P|<=%.3g; |lam_1(y_a)-lam|<=%.2e; exact background: |lam_1-lam|<=%.2e   %.0fs'%(r,al,rho,P,dl,cc,time.time()-t0)); T=arb(ex['T']); L1=lam+arb(0,cc); ga=T/L1.log(); print('lambda_1 =',L1.str(40)); print('T        =',T.str(45)); print('gamma    =',ga.str(40)); print('period ln lambda_1 =',L1.log().str(40)); json.dump(dict(rho=rho,lam=L1.str(60),gamma=ga.str(60),period=L1.log().str(60),T=T.str(60),dlam=cc),open(out,'w'),indent=1)
def ex_semi(evo): return [int(v) for v in np.load(evo)['semi']]
if __name__=='__main__':
    a=sys.argv
    if a[1]=='solve': solve(a[2],*map(int,a[3:7]),a[7],int(a[8]))
    else: certify(*a[2:9],*map(int,a[9:13]))
