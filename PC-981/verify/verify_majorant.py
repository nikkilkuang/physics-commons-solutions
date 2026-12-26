"""CHECK (independent of the way the kernels are used in fate.py) of majorant.py on one state of the unstable manifold:
(1) net kernels: the derivative DN(q,H)(dq,dH) computed by complex-step differentiation of the spectral operator manifold.Op.N (which does not contain the kernels)
    is compared with the sums over the label cells with the mid-points of the kernel enclosures; the difference must decrease like 1/n;
(2) domination: for random smooth perturbations of finite size the change of the full nonlinear right hand sides, minus the diagonal terms, must be below the bounds
    returned by Cells.rates (this tests the use of the kernels, the bound of phi_x and the H_eta-equation at once).
usage: verify_majorant.py manifold_A.npz"""
import sys,numpy as np; from numpy.polynomial import chebyshev as C
import majorant as mj, manifold as mf; from majorant import Iv
d=np.load(sys.argv[1]); P=int(d['P']); A1=float(d['A1']); rng=np.random.default_rng(1); op=mf.Op(110); w1=2/1.05; ok=True
def state(i,wS,frac):
    pw=frac**np.arange(400); co=lambda c:np.tensordot(C.chebvander(np.array([wS]),d[c+str(i)].shape[1]-1)[0],np.tensordot(pw[:d[c+str(i)].shape[0]],d[c+str(i)],1),1); return co('q'),co('H'),co('p')
ev=lambda c,e:C.chebval(2*e/1.05-1,c)
def rhs(q,H):
    a0,x,p,g,k=op.aux(q,H); B=2*q[:1]; Z=H@op.D.T; return np.array([-B*k*q,B*k*x*p,(B*k-1)*Z+B*q*p*(x*p*p*g/2-3*k)])
def mesh(n): ed=np.linspace(0,1.05,n+1); return ed,.5*(ed[1:]+ed[:-1]),1.05/n
for i,wS,fr in ((2,.3,-.75),(int(P*.6),-.4,.9)):
    i%=P; cq,cH,cp=state(i,wS,fr); cZ=C.chebder(cH)*w1; q,H=ev(cq,op.e),ev(cH,op.e); fq=lambda e:np.cos(3*e)+.3*e; fH=lambda e:np.sin(4*e)+.5; hh=1e-20
    D=[op.Vi@(v.imag/hh) for v in op.N(q+1j*hh*fq(op.e),H+1j*hh*fH(op.e),True)]; kc=op.Vi @ op.aux(q,H)[4]; er=[]
    for n in (100,200,400,800):
        ed,ce,h=mesh(n); z=0*ce; t=mj.Cells(*[Iv(ev(c,ce),z) for c in (cq,cH,cp,cZ)],np.full(n,h),np.full(n,h),keep=True); KH,Kq=t.dbg['KH'],t.dbg['Kq']; low=np.tril(np.ones((n,n)))-.5*np.eye(n); M=lambda A:np.where(low>0,A,0)*low
        dq,dH=fq(ce),fH(ce); dk=(M(Kq.m)@dq+M(KH.m)@dH)*h/t.x.m; ka=ev(kc,ce); B=2*q[0]; Ps=ev(cp,ce)*t.x.m; mq=-2*fq(0)*ka*ev(cq,ce)-B*ka*dq-B*ev(cq,ce)*dk
        AH=(t.B.m*t.p.m)[:,None]*KH.m-(t.B.m*t.m.m*.5)[:,None]*t.q.m[None,:]; Aq=(t.B.m*t.p.m)[:,None]*Kq.m-(t.B.m*t.m.m*.5)[:,None]*(t.H.m[None,:]-t.Hb.m[:,None])
        mH=2*fq(0)*ka*Ps+B*ka*dH+(M(AH)@dH+M(Aq)@dq)*h; k=ce>.05; er.append([abs(ev(D[0],ce)-mq)[k].max(),abs(ev(D[1],ce)-mH)[k].max()])
    er=np.array(er); rat=er[:-1]/er[1:]; good=bool((er[-1]<[4e-3*abs(mq).max(),4e-3*abs(mH).max()]).all() and (rat>1.7).all()); ok&=good
    print('panel %d, A/A1=%.2f: kernel sums against the complex-step derivative, n=100..800: q-row %s  H-row %s (sizes %.2f %.2f) ratios %.2f..%.2f  %s'%(i,fr,' '.join('%.1e'%x for x in er[:,0]),' '.join('%.1e'%x for x in er[:,1]),abs(mq).max(),abs(mH).max(),rat.min(),rat.max(),'ok' if good else 'FAIL'))
    n=400; ed,ce,h=mesh(n); E=np.linspace(0,1,9); fine=(ed[:-1,None]+h*E[None,:]); worst=np.zeros(3); R0=rhs(q,H)
    for tr in range(60):
        s=10.**rng.uniform(-6,-2.5); m=rng.integers(1,25); c1,c2=[rng.normal(size=m)*np.exp(-.1*np.arange(m)) for _ in range(2)]; c1,c2=s*c1/abs(c1).sum(),s*10.**rng.uniform(-1,1)*c2/abs(c2).sum(); q1,H1=q+ev(c1,op.e),H+ev(c2,op.e); mx=lambda c:abs(ev(c,fine)).max(1)*(1+1e-9)+1e-15
        W=[mx(c1),mx(c2),mx(C.chebder(np.append(c2,0))*w1)]; Dp0=mx(op.Vi@(op.aux(q1,H1)[2]-op.aux(q,H)[2])); half=lambda c:abs(ev(C.chebder(c)*w1,fine)).max(1)*h*.51; enc=[Iv(ev(c,ce),half(c)+r) for c,r in ((cq,W[0]),(cH,W[1]),(cp,Dp0),(cZ,W[2]))]
        t=mj.Cells(*enc,np.full(n,h),np.full(n,h)); f=t.rates(*W); dR=[op.Vi@v for v in rhs(q1,H1)-R0]; Bk=t.Bk.sup; diag=[Bk*W[0],Bk*W[1],np.maximum(abs(t.Bk.lo-1),abs(t.Bk.hi-1))*W[2]]
        for j in range(3): worst[j]=max(worst[j],(abs(ev(dR[j],fine)).max(1)/(f[j]+diag[j]+1e-13)).max())
        worst_p=(Dp0/(f[3]+1e-13)).max(); ok&=bool(worst_p<1)
    ok&=bool((worst<1).all()); print('   60 random finite perturbations: largest ratio (true change)/(bound) for q,H,H_eta: %.3f %.3f %.3f, phi_x (last) %.3f  %s'%(*worst,worst_p,'ok' if (worst<1).all() else 'FAIL'))
print('verify_majorant:','PASS' if ok else 'FAIL')
