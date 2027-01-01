"""Third-order cross terms  Phi Phi B  (Phi=V, O or the (1,2) operator; B = zero mode of the spin-4 currents T^2 and W4) and second-order terms, in closed form.
   E_j(Phi,Phi,B) = sum_{k,l} <j|Phi|k> (B_kl - B_j delta_kl) <l|Phi|j>/(E_k-E_j)^2
                  = 1/2 (1/2pi) int d^2z/|z|^2 (-ln|z|) <j|Phi(1) [B-B_j] Phi(z)|j>  (whole plane; the continued integrand is even under z->1/z)
 B = oscillator-normal-ordered c4 J^4 + c2 (d_x J)^2 + c1 J^2 + c0:   T^2: (1/4,1/2,-1/8,27/2880),   W4: (1,-5/2,-1/2,0);  B acts on both chiralities.
 Chiral halves: polynomials in z (or s=sqrt z, twisted sector) times powers, found numerically by a discrete Fourier transform; the plane integrals are Gamma functions
 (untwisted) or bilinears of 2F1 at 1/2 (twisted; KLT).  mp precision only for the integrals."""
import os
import numpy as np, mpmath as mp, math
mp.mp.dps=40
TT=(.25,.5,-.125,27/2880); W4=(1.,-2.5,-.5,0.); L0=(0.,0.,.5,0.)
# ---- truncated polynomials in the source strengths u1,u2,v1,v2 (degrees 2,1,2,1):  arrays (...,3,2,3,2)
SH=(3,2,3,2); IDX=[(a,b,c,d) for a in range(3) for b in range(2) for c in range(3) for d in range(2)]
def pm(A,B):
    R=np.zeros(np.broadcast_shapes(A.shape[:-4],B.shape[:-4])+SH,complex)
    for i in IDX:
        a=A[(...,)+i]
        if not np.any(a): continue
        R[(...,slice(i[0],3),slice(i[1],2),slice(i[2],3),slice(i[3],2))]+=a[(...,)+(None,)*4]*B[(...,slice(0,3-i[0]),slice(0,2-i[1]),slice(0,3-i[2]),slice(0,2-i[3]))]
    return R
def lin(c0,u1,u2,v1,v2): R=np.zeros(np.broadcast_shapes(*[np.shape(t) for t in (c0,u1,u2,v1,v2)])+SH,complex); R[...,0,0,0,0]=c0; R[...,1,0,0,0]=u1; R[...,0,1,0,0]=u2; R[...,0,0,1,0]=v1; R[...,0,0,0,1]=v2; return R
def pexp(X):      # exponential of a polynomial without constant term (total degree at most 6)
    R=np.zeros_like(X); R[...,0,0,0,0]=1; T=R.copy()
    for n in range(1,7): T=pm(T,X)/n; R=R+T
    return R
def opcoef(x):        # quasi-primary spin-2 descendant of exp(i s q phi), q^2=x:  chi=c11 dJ+c2 J^2-b/12 (cylinder), as in cpt.py
    a=1.5/(x+1); return (1-a),.5-a*x,2*x+.5-3*a*x            # c11=s q (1-a)
def halves(p,b1,b2,x,B,nz=48,nw=512,r=.45,tw=False,desc=True):
    """chiral half <p|X1(1) B X2(z)|p>, X=e^{i b phi} or its descendant chi (charges b1 at 1, b2 at z).
    returns dict (d1,d2) -> (P0,PB): Taylor coefficients in z (s=sqrt z if tw) of the correlators divided by z^{h_k-h_j}(1-z)^{b1 b2}, multiplied by (1-z)^8;  without/with B-B_j inserted"""
    q=x**.5; c4,c2,c1,c0=B; Z=r*np.exp(2j*np.pi*np.arange(nz)/nz); s=Z if tw else None; z=(Z*Z if tw else Z)[:,None]; rw=(abs(z[0,0])*1.)**.5; w=(rw*np.exp(2j*np.pi*np.arange(nw)/nw))[None,:]; o=np.zeros_like(z)
    if not tw:
        i=1/(1-z); X=lin(o,p+b2*i,-p-b2*i*i,p-b1*z*i,-p-b1*z*z*i*i)      # linear terms in the sources (constant part: vertex correlator, factored out)
        for ix,v in (((1,0,1,0),z*i**2),((1,0,0,1),2*z*z*i**3),((0,1,1,0),-2*z*i**3),((0,1,0,1),-6*z*z*i**4)): X[(...,)+ix]=v
        kw=lambda y,n:{0:w/(w-y),1:w/(w-y)**2,2:2*w/(w-y)**3}[n]; kd=lambda y,n:{0:-w*y/(w-y)**2,1:w/(w-y)**2-2*w*w/(w-y)**3,2:2*w/(w-y)**3-6*w*w/(w-y)**4}[n]      # w J(w) response and its derivative w d/dw
        def resp(W,dz=None,pt=None):
            kw_=lambda y,n:{0:W/(W-y),1:W/(W-y)**2,2:2*W/(W-y)**3}[n]; kd_=lambda y,n:{0:-W*y/(W-y)**2,1:W/(W-y)**2-2*W*W/(W-y)**3,2:2*W/(W-y)**3-6*W*W/(W-y)**4}[n]
            return lin(p+b1*kw_(1.,0)+b2*kw_(z,0),kw_(1.,1),kw_(1.,2),z*kw_(z,1),z*z*kw_(z,2)),lin(b1*kd_(1.,0)+b2*kd_(z,0),kd_(1.,1),kd_(1.,2),z*kd_(z,1),z*z*kd_(z,2))
        j,jd=resp(w); n2=0.;nd=0.
    else:
        sz=s[:,None]; ln=lambda f:f; i=1/(1-z)
        # pair function K(y1,y2)=ln[(sqrt y1-sqrt y2)/(sqrt y1+sqrt y2)] and self energies -ln(sqrt y+sqrt y')
        # derivatives at y1=1,y2=z:  d1 K = sqrt(z)/(1-z);  d2 K=-1/(sqrt z (1-z));  etc. (times z^k for the k-th derivative at y2=z)
        d1=sz*i; d2=-sz*i; d11=-sz*(.5*i+i*i); d22=-sz*(-.5*i+z*i*i)
        D=.5*(sz+sz**3)*i*i; D12p=.5*(2*(sz**3+sz**5)*i**3+(-.5*sz+.5*sz**3)*i*i); D1p2=.5*((.5*sz-.5*sz**3)*i*i-2*(sz+sz**3)*i**3); Dpp=.5*((-.25*sz-.25*sz**3)*i*i+(sz-sz**3)*i**3+(sz**3-sz**5)*i**3-6*(sz**3+sz**5)*i**4)
        X=lin(o,-b1/2+b2*d1,3*b1/8+b2*d11,-b2/2+b1*d2,3*b2/8+b1*d22)
        for ix,v in (((1,0,1,0),D),((1,0,0,1),D12p),((0,1,1,0),D1p2),((0,1,0,1),Dpp),((2,0,0,0),o+1/16),((0,0,2,0),o+1/16)): X[(...,)+ix]=v
        # response w J(w) = sqrt(w y)/(w-y) and y-derivatives
        def resp(W,dz=None,pt=None):
            # root of W: continuous along the circle |W|=const, or continued from the point pt (1 or z=s^2)
            rtw=(rw**.5*np.exp(1j*np.pi*np.arange(nw)/nw))[None,:] if dz is None else (np.ones_like(sz) if pt is not z else sz)*np.exp(dz/2)
            def kk(y,sy):
                f=1/(W-y); k0=rtw*sy*f; k1=rtw*(.5/sy*f+sy*f*f); k2=rtw*(-.25/(sy*y)*f+f*f/sy+2*sy*f**3)
                wd=lambda n:rtw*(.5*f**n-n*W*f**(n+1)); return (k0,k1,k2),(sy*wd(1),.5/sy*wd(1)+sy*wd(2),-.25/(sy*y)*wd(1)+wd(2)/sy+2*sy*wd(3))      # response w J(w) and w d/dw of it
            (a0,a1,a2),(e0,e1,e2)=kk(1.,1.); (f0,f1,f2),(g0,g1,g2)=kk(z,sz)
            return lin(b1*a0+b2*f0,a1,a2,z*f1,z*z*f2),lin(b1*e0+b2*g0,e1,e2,z*g1,z*z*g2)
        j,jd=resp(w); n2=1/8; nd=-1/64
    F=pexp(X)
    if any(B):
        j2=pm(j,j); I=c2*(-pm(jd,jd))+c1*j2
        if c4: I=I+c4*(pm(j2,j2)+6*n2*j2)
        I=I.mean(axis=1,keepdims=True); I[...,0,0,0,0]-=(0. if tw else c4*p**4+c1*p*p)      # B-B_j: the constants c0, <:J^2:>, <:J^4:> of the twisted vacuum cancel
        FB=pm(F,I)
        # contact term: rotation-invariant (disc) minus time-ordered (strip) regularisation of int d^2w (zeta_w-zeta_p)^-2 (zeta=ln w) = -pi: coefficient of the double pole of B(w) at w=1 and at w=z
        nd_=96; rho=.22; dz=rho*np.exp(2j*np.pi*np.arange(nd_)/nd_)[None,:]; FC=np.zeros_like(F)
        for pt in (np.ones_like(z),z):
            W=pt*np.exp(dz); J_,JD_=resp(W,dz,pt); j2=pm(J_,J_); G=c2*(-pm(JD_,JD_))+c1*j2
            if c4: G=G+c4*(pm(j2,j2)+6*n2*j2)
            FC=FC+pm(F,(G*(dz*dz)[...,None,None,None,None]).mean(axis=1,keepdims=True))
    else: FB=np.zeros_like(F); FC=np.zeros_like(F)
    F=F[:,0]; FB=FB[:,0]; FC=FC[:,0]; e1,cc2,bb=opcoef(x); out={}
    def ext(G,d1_,d2_):
        s1,s2=(b1/q,b2/q)
        T=G if not d1_ else np.zeros_like(G)
        if d1_: T=np.zeros_like(G); T[:,0,0]=s1*q*e1*G[:,0,1]+cc2*2*G[:,2,0]-bb/12*G[:,0,0]
        H=T[:,0,0] ; return H[:,0,0] if not d2_ else s2*q*e1*H[:,0,1]+cc2*2*H[:,2,0]-bb/12*H[:,0,0]
    fz=(1-(Z*Z if tw else Z))**8; dft=lambda v:(np.fft.fft(v*fz)/nz/r**np.arange(nz))
    for a in ((0,0),(1,0),(0,1),(1,1)) if desc else ((0,0),): out[a]=(dft(ext(F,*a)),dft(ext(FB,*a)),dft(ext(FC,*a)))
    return out
def clean(P,deg,r):
    """real coefficients up to the exact degree (8 in z, 16 in s: all functions are bounded at infinity); the higher ones must vanish within rounding (check)"""
    P=np.asarray(P).real.copy(); m=max(1.,np.max(abs(P[:deg+1]))); n=np.arange(len(P)); bad=np.max(abs(P[deg+1:])*r**n[deg+1:])/m
    assert bad<1e-11,('degree bound violated',bad)
    P=P[:deg+1]; P[abs(P)<1e-12*m*np.maximum(1,r**-n[:deg+1]*1e-2)]=0.; return [mp.mpf(float(t)) for t in P]
def I2(a,ab,b,bb): return mp.pi*mp.gamma(1+a)*mp.gamma(1+b)*mp.rgamma(-ab)*mp.rgamma(-bb)*mp.gamma(-1-ab-bb)*mp.rgamma(2+a+b)
KP=8                       # power of (1-z) taken out of the polynomials
def deriv(f,logw):
    """value at regulator 0, or minus its derivative (weight -ln|z|)"""
    h=mp.mpf(10)**-4; v={k:f(k*h) for k in (-2,-1,1,2)}
    return (4*(v[1]+v[-1])-(v[2]+v[-2]))/6 if not logw else -(8*(v[1]-v[-1])-(v[2]-v[-2]))/(12*h)
def plane(A,Ab,e,PL,PR,logw):
    """int d^2z/|z|^2 [1 or -ln|z|] z^A zb^Ab |1-z|^{2e} PL(z) PR(zb)/|1-z|^{2 KP}"""
    A,Ab,e=mp.mpf(A),mp.mpf(Ab),mp.mpf(e)
    return deriv(lambda ep:mp.fsum(l*r*I2(A-1+m+ep/2,Ab-1+n+ep/2,e-KP,e-KP) for m,l in enumerate(PL) if l for n,r in enumerate(PR) if r),logw)
def planetw(b2,PL,PR,logw):
    """int d^2s/|s|^2 [1 or -ln|z|] |(1-s)/(1+s)|^{-2 b2} PL(s) PR(sb)/|1-s^2|^{2 KP},  s=sqrt z  (KLT, singular points mapped to 0,1/2,1)"""
    be,ga=-mp.mpf(b2)-KP,mp.mpf(b2)-KP; H=mp.mpf(1)/2; B=mp.beta; F=mp.hyp2f1
    def f(ep):
        al=-1+ep; Lm=[];Rn=[]
        for m,l in enumerate(PL):
            if l: c=al+m; S=-ga-be-c-1; Lm.append((m,l,B(S,1+ga)*F(-c,S,-be-c,H),B(S,1+be)*F(-c,S,-ga-c,H)))
        for n,r in enumerate(PR):
            if r: c=al+n; Rn.append((n,r,H**(1+ga+c)*B(1+ga,1+c)*F(-be,1+ga,2+ga+c,H),H**(1+be+c)*B(1+be,1+c)*F(-ga,1+be,2+be+c,H)))
        return mp.fsum(l*r*4*mp.mpf(2)**(2*al+m+n+2*be+2*ga)*(-1)**(m+n)*(-mp.sinpi(ga)*L0_*R0_-mp.sinpi(be)*(-1)**(m-n)*L1_*R1_) for m,l,L0_,L1_ in Lm for n,r,R0_,R1_ in Rn)
    return deriv(f,logw)
def charges(lev,q): return {'0':(0.,0.),'p':(q,q),'t':(2*q,2*q),'pl':(.5/q,-.5/q),'h':(.25/q,-.25/q)}[lev]
def second(lev,op,x,B=None,contact=True):
    """second-order sums over intermediate states.  B=None:  sum |<k|Phi|j>|^2/(E_k-E_j);  B given:  sum <j|Phi|k>(B_kl-B_j)<l|Phi|j>/(E_k-E_j)^2.
    op='V': number;  op='O': (ab part, mm part): row geometry = ab+mm, diagonal = -ab+mm"""
    q=x**.5; a=4*q if op=='V' else q; desc=(op=='O'); Bz=B if B is not None else (0,0,0,0); log=B is not None; pre=1/(4*mp.pi)
    pairs=[[((0,0),(0,0))]] if not desc else [[((1,1),(0,0)),((0,0),(1,1))],[((1,0),(0,1)),((0,1),(1,0))]]; res=[]
    if lev=='s':
        H=halves(0.,a,-a,x,Bz,nz=40,nw=512,r=.7,tw=True,desc=desc); C={k:tuple(clean(t,16,.7) for t in v) for k,v in H.items()}; nf=mp.mpf(4)**(-2*a*a)*4*pre
        for prs in pairs: res.append(nf*mp.fsum(planetw(a*a,C[l][i],C[r][k],log) for l,r in prs for i,k in (((0,0),) if not log else ((1,0),(0,1))))-(nf/2*mp.fsum(planetw(a*a,C[l][i],C[r][k],False) for l,r in prs for i,k in ((2,0),(0,2))) if (log and contact) else 0))
    else:
        p,pb=charges(lev,q); chans=[(a,-a,1),(-a,a,1)]+([(-a,-a,1)] if (desc and lev=='p') else [])
        res=[mp.mpf(0)]*len(pairs)
        for b1,b2,_ in chans:
            HL,HR=[{k:tuple(clean(t,8,.6) for t in v) for k,v in halves(P,b1,b2,x,Bz,nz=24,nw=512,r=.6,desc=desc).items()} for P in (p,pb)]; A,Ab=a*a/2+b2*p,a*a/2+b2*pb
            for u,prs in enumerate(pairs):
                res[u]+=pre/2*mp.fsum(plane(A,Ab,b1*b2,HL[l][i],HR[r][k],log) for l,r in prs for i,k in (((0,0),) if not log else ((1,0),(0,1))))
                if log and contact: res[u]-=pre/4*mp.fsum(plane(A,Ab,b1*b2,HL[l][i],HR[r][k],False) for l,r in prs for i,k in ((2,0),(0,2)))
    return float(res[0]) if not desc else tuple(float(t) for t in res)
def vert(p1,b1,b2,x,B):      # chiral half for two vertex operators, charges b1 (at 1), b2 (at z)
    return tuple(clean(t,8,.6) for t in halves(p1,b1,b2,x,B,nz=24,nw=512,r=.6,desc=False)[(0,0)])
def plane2(A,Ab,e,eb,PL,PR):
    """as plane(), without log, exponents e (z) and eb (zb) at z=1"""
    A,Ab,e,eb=map(mp.mpf,(A,Ab,e,eb)); return deriv(lambda ep:mp.fsum(l*r*I2(A-1+m+ep/2,Ab-1+n+ep/2,e-KP,eb-KP) for m,l in enumerate(PL) if l for n,r in enumerate(PR) if r),False)
def second12(lev,x):
    """second-order sums of the (1,2) operator (chiral charges q+1/q, q-1/q):  (same-spin part, opposite-spin part); row = same+opp, diagonal = -same+opp"""
    q=x**.5; Z=(0,0,0,0); pre=1/(4*mp.pi); one=[mp.mpf(math.comb(8,k)*(-1)**k) for k in range(9)]      # (1-z)^8
    if lev=='s':
        # chiral factor [(1-s)/(1+s)]^{-b^2}, normalisation 2^{-2b^2};  b^2 and bb^2 differ by 4: write the difference as polynomials
        b2,bb2=(q+1/q)**2,(q-1/q)**2; nf=mp.mpf(4)**(-(b2+bb2)/1)*4*pre; 
        def ser(sgn): return [mp.mpf(c) for c in np.polynomial.polynomial.polymul(np.polynomial.polynomial.polypow([1,-1.],8-4*sgn),np.polynomial.polynomial.polypow([1,1.],8+4*sgn))] # (1-s^2)^8 [(1+s)/(1-s)]^{4 sgn}
        # reference exponent b2 (chiral); antichiral (b2-4): factor [(1+s)/(1-s)]^{-4}
        mid=mp.mpf(bb2); same=planetw(mid,ser(1),ser(0),False)*2; opp=2*planetw(b2,ser(0),ser(0),False)*0   # opposite-spin part: product V_{1,2}(1) V_{1,-2}(z), charges b1 b2 = q^2-1/q^2
        e=1/x-x; opp=planetw(e,ser(0),ser(0),False)*2
        return float(mp.mpf(2)**(-2*(b2+bb2)/1)*4*pre*same/2*1),float(mp.mpf(2)**(-2*(b2+bb2)/1)*4*pre*opp/2)
    p,pb=charges(lev,q); same=mp.mpf(0); opp=mp.mpf(0)
    for s in (1,-1):
        for sg in (1,-1):
            b1,bb1=s*(q+sg/q),s*(q-sg/q); same+=pre/2*plane2(b1*b1/2-b1*p,bb1*bb1/2-bb1*pb,-b1*b1,-bb1*bb1,one,one)
    if lev=='p':
        for sg in (1,-1):
            b1,b2=-q+sg/q,-q-sg/q; bb1,bb2=-q-sg/q,-q+sg/q; opp+=pre/2*plane2(b2*b2/2+b2*p,bb2*bb2/2+bb2*pb,b1*b2,bb1*bb2,one,one)
    return float(same),float(opp)
if __name__=='__main__':
    import json,sys
    from multiprocessing import Pool
    OUT=os.path.dirname(os.path.abspath(__file__))+'/../../data/hpt/crossb.json'
    def job(a):
        k,l,x=a
        if k=='V': return a,[second(l,'V',x),second(l,'V',x,TT),second(l,'V',x,W4)]
        if k=='O': return a,[second(l,'O',x),second(l,'O',x,TT),second(l,'O',x,W4)]
    if sys.argv[1]=='test':
        T=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/../../data/cpt_table.json')); r=min(T,key=lambda r:abs(r['x']-.2)); x=r['x']; print('x',x); S0=second('0','O',x); print('O, second order: 0',S0,'table row',r['row']['0'],'diag',r['diag']['0'])
        for l in ('p','t','pl','s'): S=second(l,'O',x); print(l,'row %.8f table %.8f | diag %.8f table %.8f'%(S[0]+S[1]-S0[0]-S0[1],r['row'][l],-S[0]+S[1]+S0[0]-S0[1],r['diag'][l]))
        for l in ('0','p','t','pl','s'): S=second(l,'O',x); Q=second(l,'O',x,L0); print('B=L0 (must give the second-order sum):',l,S,Q)
        for l in ('0','p','t','pl','h','s'): print('V',l,second(l,'V',x),'B=L0:',second(l,'V',x,L0),'T^2:',second(l,'V',x,TT),'W4:',second(l,'V',x,W4))
    else:
        wg=[-.08,-.05,-.03,-.015,.015,.03,.05,.08,.12,.17,.23,.3,.4,.5,.6,.7,.8,.88,.94,.97,1.03,1.06,1.12,1.2,1.3,1.4,1.5,1.6,1.7,1.8]; xo=[.112,.12,.128,.136,.145,.155,.165,.175,.185,.2,.215,.23,.2501,.27,.29,.31,.33,.35,.37,.39,.41,.43,.445]
        jobs=[('V',l,(2+w)/16) for w in wg for l in ('0','p','t','pl','h','s')]+[('O',l,x) for x in xo for l in ('0','p','t','pl','s')]; res={'V':[],'O':[]}; acc={}
        with Pool(int(sys.argv[2])) as P:
            for (k,l,x),v in P.imap_unordered(job,jobs,chunksize=2): acc.setdefault((k,x),{})[l]=v
        for (k,x),d in sorted(acc.items()): res[k].append(dict(x=x,**({'w':16*x-2} if k=='V' else {}),**d))
        json.dump(res,open(OUT,'w'),indent=0); print('done',len(acc))
