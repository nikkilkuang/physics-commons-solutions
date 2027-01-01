#!/usr/bin/env python3
"""Part M, numerical tests in double precision (not part of the proof).
  python3 thmM_tests.py energy [n ...]    the formulas of M.5 as they are used in thmM_large_n.py (default n=1 7 60)
  python3 thmM_tests.py exponents         odd exponents of the ten equations (M5) at Gamma(0)=0.30, to be compared with the table of F.5, which was computed from the five-dimensional equations with another program (thmF_modes.py)
energy: Random fields u=(P,Wt,W2,H0,Hx,H2,aa,B0,B2) with the parities of an odd mode (W2,Hx,B2 even, the others odd), smooth at the pole, that do NOT solve the equations; v=R u are the variables of M.5.
 (1) energy identity, for D=N=0: int[sin(theta)(|p|^2+J|q|^2)+Re(q*B p+p*P q+n q*A q+q*C q)] = Re int (-i) kappa sum_i d_i^2 w_i conj(v_i) (R(Q u''+L1 u'+L0 u))_i;   it tests signs, weights, matrices and the absence of boundary terms;
 (2) with D, and with N from the constraint: the N- and D-terms are smaller than the bounds of M.5;   (3) the estimate for rho_1=sqrt(Q)D/2."""
import sys
import thmM_large_n as B, thmM_ball as T, thmM_matrices as W
from thmM_large_n import *
c_=lambda z: complex(float(z.real.mid()),float(z.imag.mid())); bl=lambda z: acb(float(z.real),float(z.imag))
def setup():
    cf=json.load(open(os.path.join(HERE,'thmM_data.json')))['contour']; g,p=T.load_gc(); k=T.NMID; h=[acb(arb(fmpq(z[0],10**6)),arb(fmpq(z[1],10**6))) for z in cf['h'][1:]]; h=[acb(1)-sum(h,acb(0))]+h; d=[arb(fmpq(z,1000)) for z in cf['d']]
    pole=Piece(k+1,p,g); P=[Piece(i,p,g,pole.const) for i in range(k)]+[pole]; raw=[background(i,p,g,NT) for i in list(range(k))+[k+1]]; return g,p,h,d,P,raw,[c_(z) for z in pole.const]
def original(raw,o,x):
    """matrices of the original system at the point x (complex floating point)"""
    kind,A,K,v,Phi=raw; y=o.y(bl(x)); V={k:c_(ev(S,y)) for k,S in v.items()}; W._r=lambda a,b: a/b; m=lambda D,a,nr: np.array([[D.get((a,i,j),0) for j in range(10)] for i in range(nr)],complex)
    r=dict(Q=V['Q'],Q1=V['Q1'],G=V['G'],L1=m(W.L1(V),0,10),L0=[m(W.L0(V),a,10) for a in range(3)],C1=[m(W.C1(V),a,1)[0] for a in range(5)],C2=[m(W.C2(V),a,1)[0] for a in range(5)]); W._r=lambda p,q: acb(fmpq(p,q)); return r
VAR=1                                                     # the coupling k_B x varies with x (0: constant k_B, only for a control run)
def RS(const,x):
    k1,kD,kH,kB,Ps,mu=const; ix=NM.index; R=np.zeros((10,10),complex)
    for r,t in {'D':dict(P=1,H0=1,H2=1),'H0':dict(H0=1),'H2':dict(H2=1),'Hx':dict(Hx=1),'b0':dict(B0=1,Wt=Ps),'b2':dict(B2=1,W2=Ps),'w0':dict(Wt=1+k1*Ps,B0=k1),'w2':dict(W2=1+k1*Ps,B2=k1),'a':dict(aa=1,P=kD,H0=kD+kH,H2=kD+kH,B2=kB*x,W2=kB*x*Ps),'N':dict(N=1)}.items():
        for q,f in t.items(): R[NEW.index(r),ix(q)]=f
    return R
def energy(orders_):
    g,p,h,d,P,raw,const=setup(); rng=np.random.default_rng(7); xs,ws=np.polynomial.legendre.leggauss(160); S_=(xs+1)/2; Wq=ws/2; kB=const[3]; dd=np.array([float(z.mid()) for z in d]); pts=[]
    for s in S_:                                          # quantities on the contour
        z=acb(float(s)); x,H,E,H1=geom(h,z); ds=[o.dist(x) for o in P]; i=min(range(len(P)),key=lambda j: ds[j]); q=matrices_at(P[i],h,z,d); q['pole']=P[i].kind=='p'; xx=c_(x); o=original(raw[i],P[i],xx); R=RS(const,xx); f=lambda M: np.array([[c_(a) for a in r] for r in M])
        kap=c_(E)/(c_(q['sq'])/float(s)); pts.append(dict(x=xx,sq=c_(q['sq']),kap=kap,dX=float(s)*c_(E),o=o,R=R,Si=np.linalg.inv(R),B=f(q['B']),P=f(q['P']),A=f(q['A']),C=f(q['C']),nu=np.array([c_(q['w']['nu',a]) for a in MAIN]),q=q))
    par=[0 if a in ('W2','Hx','B2') else 1 for a in NM[:9]]; ce=np.array([CE[a] for a in MAIN]); iP,iH0,iH2=[NM.index(a) for a in ('P','H0','H2')]; I9=np.eye(10); dR=np.zeros((10,10),complex); dR[NEW.index('a'),NM.index('B2')]=kB*VAR; dR[NEW.index('a'),NM.index('W2')]=kB*const[4]*VAR; eN=I9[9]
    P_=np.polynomial.Polynomial; rp=lambda e: P_([z for a in rng.normal(size=4)+1j*rng.normal(size=4) for z in ((a,0) if e==0 else (0,a))])
    for n in orders_:
        J=n*(n+1); sJ=J**.5
        for trial in range(3):
            f=[rp(e) for e in par]; f[iP]=-f[iH0]-f[iH2]; extra=rp(1)*10.0**rng.uniform(-3,3); L=R1=0; acc=dict(RN=0,pq=0,q2=0,sg=0,rr=0,rho=0)      # f: D=P+H0+H2=0;  with D: P -> P+extra
            for w0,pt in zip(Wq,pts):
                x=pt['x']; o=pt['o']; sq=pt['sq']; kap=pt['kap']; ak=abs(kap); th=np.angle(kap); wt=abs(sq)**(2*ce-1.0); Q,Q1,G=o['Q'],o['Q1'],o['G']; assert abs(sq*sq-Q)<1e-8; R=pt['R']
                jet=lambda f: [np.array([c.deriv(m)(x) if m else c(x) for c in f]+[0]) for m in range(3)]; new=lambda U: [R@U[0],R@U[1]+dR@U[0],R@U[2]+2*dR@U[1]]; L0=o['L0'][0]+n*o['L0'][1]+n*n*o['L0'][2]; sysm=lambda U: R@(Q*U[2]+o['L1']@U[1]+L0@U[0])
                u=jet(f); v=new(u); assert abs(v[0][0])+abs(v[1][0])<1e-9; vm=v[0][1:9]; pp=dd*np.sqrt(wt/ak)*v[1][1:9]*pt['dX']; qq=dd*np.sqrt(wt*ak)*vm
                L+=w0*(np.sin(th)*(np.vdot(pp,pp)+J*np.vdot(qq,qq))+np.vdot(qq,pt['B']@pp)+np.vdot(pp,pt['P']@qq)+n*np.vdot(qq,pt['A']@qq)+np.vdot(qq,pt['C']@qq)).real
                Eu=sysm(u); R1+=w0*(-1j*kap*np.sum(dd**2*wt*np.conj(vm)*Eu[1:9])).real
                # with D and N (N from the constraint K=Q' C1+Q C2; it enters K and the rows used here without derivatives)
                f2=list(f); f2[iP]=f2[iP]+extra; U=jet(f2); V=new(U); K=[Q1*a+Q*b for a,b in zip(o['C1'],o['C2'])]; con=lambda U: (K[0]+n*K[1])@U[1]+(K[2]+n*K[3]+n*n*K[4])@U[0]; qh=Q+Q1*Q1/4; den=2*(n*qh+3*G*Q); assert abs(con([eN,0*eN])-den)<1e-9*abs(den)
                Vd=[v_.copy() for v_ in V]; vm2=V[0][1:9]; pp=dd*np.sqrt(wt/ak)*V[1][1:9]*pt['dX']; qq=dd*np.sqrt(wt*ak)*vm2; Dj=[z[0] for z in V]; Rinv=pt['Si']; D_=[Rinv@(np.eye(10)[0]*Dj[0]),Rinv@(np.eye(10)[0]*Dj[1]),Rinv@(np.eye(10)[0]*Dj[2])]; Uv=[a-b for a,b in zip(U,D_)]      # part of the fields without D (S does not depend on x in the column D)
                Nv=-con(U)/den; Nvv=-con(Uv)/den; rest=sysm(D_)+(R@(L0@(eN*Nv))); acc['RN']+=w0*(1j*kap*np.sum(dd**2*wt*np.conj(vm2)*rest[1:9])).real; rho=sq*Dj[0]/2; drho=(Q1/(2*sq)*Dj[0]/2+sq*Dj[1]/2)*pt['dX']; fD=Q*Dj[2]+1.5*Q1*Dj[1]+n*(n+2)*Dj[0]-12*G*Nv
                acc['pq']+=w0*(np.vdot(pp,pp)+J*np.vdot(qq,qq)).real; acc['q2']+=w0*J*np.vdot(qq,qq).real; acc['sg']+=w0*abs(drho)**2/ak; acc['rr']+=w0*(n+1)**2*ak*abs(rho)**2; acc['rho']+=w0*(-1j*kap*np.conj(rho)*(sq*fD/2+6*G*sq*Nvv)).real
            print('n=%d  (1) left %.10e  right %.10e  relative difference %.1e'%(n,L,R1,abs(L-R1)/abs(L)),end='')
            if n>=20:                                     # the bounds need n|q^|>3|Gamma Q|
                sup={}
                for pt in pts:
                    for key,val in scalars(pt['q'],d,n).items(): sup[key]=max(up(val),sup.get(key,-1e9))
                hc=(4*sup['km']*sup['kM'])**.5; nq=acc['q2']**.5; sg,rr=acc['sg']**.5,acc['rr']**.5; bound=(sup['beta1']/(2*n)+sup['beta0']/sJ)*acc['pq']+(sup['a1']*sg+(n*sup['a21']+sup['a20'])*(hc/(2*(n+1)))**.5*(sg*sg+rr*rr)**.5+sup['a3S']*sg+sup['a3R']*rr)*nq
                print(';  (2) sqrt(J)|N- and D-terms|/bound = %.3f;  (3) s\'\'(|sigma|^2+|R|^2)/(energy of rho_1) = %.3f'%(sJ*abs(acc['RN'])/bound,-sup['minus_spp']*(sg*sg+rr*rr)/acc['rho']))
            else: print()
def exponents():
    """collocation in t=x^2: odd (even) unknowns x h(t) (h(t)), h polynomial of degree <N; quadratic eigenvalue problem in n"""
    import scipy.linalg as sl
    T.RHO.update(c=300,m=120,p=250); p8=[acb(*z) for z in json.load(open(os.path.join(HERE,'thmM_data.json')))['discs']['A'][0][3]]; g=acb(3)/10; NN=T.orders(24); p=T.start(p8,g,NN); p,m=T.refine(p,g,NN,1e-22); geo=T.pieces(); bg=[background(i,p,g,NT) for i in range(len(geo))]; res={}; ODD=('P','Wt','H0','H2','aa','B0','N'); W._r=lambda a,b: a/b
    def at(x):
        i=min((abs(1000*x-c)/r,i) for i,(kd,c,y,r) in enumerate(geo))[1]; y=acb((1-x) if geo[i][0]=='p' else x-geo[i][1]/1000); V={k:c_(ev(S,y)).real for k,S in bg[i][3].items()}; m=lambda D,a: np.array([[D.get((a,i,j),0) for j in range(10)] for i in range(10)],float); return V['Q'],m(W.L1(V),0),[m(W.L0(V),a) for a in range(3)]
    for N in (28,32):
        y=np.cos(np.pi*(np.arange(N)+0.5)/N); t=(1+y)/2; x=np.sqrt(t); C=np.polynomial.chebyshev; I=np.eye(N); h0=C.chebvander(y,N-1); h1=np.array([2*C.chebval(y,C.chebder(I[j])) for j in range(N)]).T; h2=np.array([4*C.chebval(y,C.chebder(I[j],2)) for j in range(N)]).T; X=x[:,None]; t_=t[:,None]
        ev_=(h0,2*X*h1,2*h1+4*t_*h2); od=(X*h0,h0+2*t_*h1,X*(6*h1+4*t_*h2)); D=[at(float(z)) for z in x]; Q=np.array([z[0] for z in D]); L1=np.array([z[1] for z in D]); L0=np.array([z[2] for z in D]); M=np.zeros((3,10*N,10*N))
        for i,a in enumerate(NM):
            for j,b in enumerate(NM):
                b0,b1,b2=od if b in ODD else ev_; dv=X if a in ODD else 1
                for k in range(3): M[k,i*N:(i+1)*N,j*N:(j+1)*N]=(L0[:,k,i,j][:,None]*b0+((L1[:,i,j][:,None]*b1+(Q[:,None]*b2 if i==j else 0)) if k==0 else 0))/dv
        I=np.eye(10*N); O=np.zeros_like(I); w=sl.eigvals(np.block([[O,I],[-M[0],-M[1]]]),np.block([[I,O],[O,M[2]]])); w=w[np.isfinite(w)]; res[N]=np.sort(w[(abs(w.imag)<1e-6)&(w.real>0.4)&(w.real<5.6)].real)
    # the ten equations alone have two more series of exponents: residual gauge transformations (cos(n chi_1)=0, M.2 Step 2) and solutions that violate the constraints (sin((n+1)chi_1)=0; r^(n+1) times the constraints are conjugate harmonic functions of ln r and chi)
    xx,ww=np.polynomial.legendre.leggauss(60); al=np.pi/4*(xx+1); chi1=float(sum(w*np.pi/4*np.cos(a)/np.sqrt(at(float(np.sin(a)))[0]) for w,a in zip(ww,al)))
    a,b=res[28],res[32]; good=np.array([z for z in b if abs(a-z).min()<1e-6]); ga=[z for z in good if abs(np.cos(z*chi1))<1e-6]; co=[z for z in good if abs(np.sin((z+1)*chi1))<1e-6]; phys=[z for z in good if z not in ga and z not in co]; exp_=lambda f: [z for z in [f(m) for m in range(20)] if 0.4<z<5.6]
    print('chi_1=%.8f; exponents in (0.4,5.6) found at both resolutions: %d (N=28: %d, N=32: %d)'%(chi1,len(good),len(a),len(b))); print('  residual gauge, (m+1/2)pi/chi_1:   %d found, %d expected'%(len(ga),len(exp_(lambda m: (m+.5)*np.pi/chi1)))); print('  constraints violated, m pi/chi_1-1: %d found, %d expected'%(len(co),len(exp_(lambda m: m*np.pi/chi1-1)))); print('  the other %d:'%len(phys),' '.join('%.4f'%z for z in phys))
    print('  of these next to n=1 (other than the tilt), 2, 3, 4, 5:',[round(float(min((z for z in phys if abs(z-n)>1e-7),key=lambda z: abs(z-n))),4) for n in range(1,6)],'  (table of F.5: 0.9980, 2.0260, 3.0551, 3.8913, 5.0418);  distance of the tilt from 1: %.0e'%abs(good-1).min())
if __name__=='__main__':
    if sys.argv[1:2]==['energy']: energy([int(a) for a in sys.argv[2:]] or [1,7,60])
    elif sys.argv[1:2]==['exponents']: exponents()
    else: energy([1,7,60]); exponents()
