"""Perturbative coefficients from KLT-factorised conformal integrals; Laurent series in the infrared regulator r (no small-r amplification).
 Exponents are polynomials a0+a1 r+a2 r^2.  For int_0^H s^{a-1}F ds, F=sum_{k>=-P}F_k s^k: Laurent projection on |s|=h, sum_k F_k h^{a+k}/(a+k), plus Gauss-Legendre in log s on [h,H].
 The coefficients of r^-1,r^-2,r^-3 of the sum over all orderings have to vanish (check of method and accuracy).
 usage: kjs.py x lev ops [nc ns nr h h1]"""
import os
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import sys,itertools,math,json,time,ctypes,numpy as np
H_=os.path.dirname(os.path.abspath(__file__))+'/'; LP={}; pt=lambda a: ctypes.c_void_p(a.ctypes.data)
def lib(n):
    if n not in LP: LP[n]=ctypes.CDLL(H_+f'libpmcd{n}.so')
    return LP[n]
PAR=dict(nc=28,ns=8,nr=14,h=0.22,h1=0.15); PMAX=8
VPAIR=None      # alternative: arbitrary shifts EPSX*VPAIR[i][k] of the pair exponents; for O,O,V,V: O1V1 +a, O2V1 -a, O1V2 +b, O2V2 -b leaves all physical zeros (degenerate intermediate states) untouched
EPSX=0.; VAUX=[0.]*8      # small charges sqrt(EPSX)*VAUX along an auxiliary orthogonal free field (neutral: sum 0): lifts spurious poles that come from disjoint clusters with opposite exponents; the result is analytic in EPSX, average over +-EPSX
def sectors(N):
    for r in range(N+1):
        for B in itertools.combinations(range(N),r):
            for pi in itertools.permutations(B): yield B,pi
_geo={}; SUB=None      # SUB: list of sector numbers to be treated (N>=4, sum of the partial results is done by the caller)
def geometry(N):
    key=(N,)+tuple(sorted(PAR.items()))
    if key in _geo: return _geo[key]
    if N>=4: return (g for i,q in enumerate(sectors(N)) if SUB is None or i in SUB for g in _build(N,[q]))
    _geo[key]=_build(N,sectors(N)); return _geo[key]
def _build(N,secs):
    gl=np.polynomial.legendre.leggauss; nc=PAR['nc']; th=2*np.pi*(np.arange(nc)+.5)/nc; out=[]
    def nodes(top,nn,h): x,w=gl(nn); lr=math.log(top/h); t=np.exp(math.log(h)+lr*(x+1)/2); return t,lr/2*w*t      # Gauss-Legendre in log s
    for B,pi in secs:
        pos={m:i for i,m in enumerate(pi)}; nf=N-len(pi); free=[m for m in range(N) if m not in pos]; R_=[(k,l) for k in range(N) for l in range(k+1,N+1)]; van=[R for R in R_ if all(m in pos for m in range(*R))]; rk={R:min(pos[m] for m in range(*R)) for R in van}
        S=[];WX=[]
        for d in range(N):
            top=.5 if d<nf or d==nf else 1.0; h=PAR['h'] if top==.5 else (PAR['h1'] if PAR['h1']<.3 else min(.27,PAR['h1']/(len(pi)-(d-nf))));      # h1>=.3: radius adapted to the nearest singularity |s|=1/(r-l) of the l-th inner variable
            xs,ws=nodes(top,PAR['ns'] if top==.5 else PAR['nr'],h); S.append(np.r_[h*np.exp(1j*th),xs]); WX.append((xs,ws,h))
        g=[t.ravel() for t in np.meshgrid(*S,indexing='ij')]; s=g[nf:]; w=[]; cur=1
        for l in range(len(pi)): cur=cur*s[l]; w.append(cur)
        om={}
        for R in R_:
            a=0
            for m in range(*R): ym1=(-w[pos[m]] if m in pos else g[free.index(m)]-1); a=a+ym1+a*ym1
            om[R]=-a
        lo=np.array([np.log(om[R]/w[rk[R]]) if R in rk else np.log(om[R]) for R in R_]); Ly=np.array([np.log1p(-w[pos[m]]) if m in pos else np.zeros(len(g[0]),complex) for m in range(N)])
        n0=len(g[0]); npad=(-n0)%8; P=lambda a:np.r_[a,np.repeat(a[-1:],npad)] if npad else a
        out.append(dict(pi=pi,pos=pos,free=free,van=van,rk=rk,nf=nf,R=R_,om=np.ascontiguousarray(np.array([[P(om[R]).real,P(om[R]).imag] for R in R_])),Ly=Ly,lo=lo,WX=WX,n0=n0,shape=[len(t) for t in S]))
    return out
def pmeval(n_,x,p,e,G,order):
    ix={R:i for i,R in enumerate(G['R'])}; O=np.ascontiguousarray(np.array([G['om'][ix[(min(order[i],order[k]),max(order[i],order[k]))]] for i in range(n_) for k in range(i+1,n_)])); np_=O.shape[2]; par=[p]
    for t in e: q=x**.5*t; a=1.5/(q*q+1); par+=[q,.5-a*q*q,(1-a)*q,-(2*q*q+.5-3*a*q*q)/12,0]
    par=np.array(par,complex); par=np.ascontiguousarray(np.stack([par.real,par.imag],1).ravel()); out=np.empty((2**n_,2,np_)); getattr(lib(n_),f'pmcd{n_}')(ctypes.c_long(np_),pt(O),pt(par),pt(out)); return (out[:,0]+1j*out[:,1])[:,:G['n0']]
# ---- polynomials / series in r: numpy arrays, index=power
def pad(p,n=3): p=np.atleast_1d(np.asarray(p,float)); return np.r_[p,np.zeros(max(0,n-len(p)))]
def pmul(a,b): return np.convolve(a,b)[:3] if len(np.convolve(a,b))>=3 else pad(np.convolve(a,b))
def expser(X1,X2,n):    # exp(X1 r+X2 r^2), orders 0..n
    E=[np.ones_like(X1)]
    for k in range(1,n+1): E.append((X1*E[k-1]+(2*X2*E[k-2] if k>1 else 0))/k)
    return np.array(E)
def wser(a,xs,ws,h,n):  # orders -1..n-1 (n+1 entries) of the weights for exponent a(r)
    nc=PAR['nc']; th=2*np.pi*(np.arange(nc)+.5)/nc; k=np.arange(-PMAX,nc-PMAX); u=a[0]+k; C=np.zeros((n+1,len(k)))
    reg=np.abs(u)>1e-9; ur=np.where(reg,u,1.); c=1/ur; cm=0*c
    for j in range(n):
        C[j+1]=np.where(reg,c,0); c,cm=-(a[1]*c+a[2]*cm)/ur,c
    if not reg.all():
        i=np.where(~reg)[0][0]
        if a[1]==0: raise ValueError('unregulated pole')
        C[:,i]=(1/a[1])*(-a[2]/a[1])**np.arange(n+1)
    lh=math.log(h); Eh=expser(np.array(a[1]*lh),np.array(a[2]*lh),n); C2=np.array([sum(Eh[j]*C[i-j] for j in range(i+1)) for i in range(n+1)]); wc=(h**a[0]/nc)*(C2@np.exp(-1j*np.outer(k,th)))
    lx=np.log(xs); wi=np.zeros((n+1,len(xs))); wi[1:]=ws*xs**(a[0]-1)*expser(a[1]*lx,a[2]*lx,n-1); return np.concatenate([wc,wi],1)
def ordint(N,alist,b,c,MP,x,p,es,order,NO):
    """series coefficients r^{-N..NO-N} of the ordered integral, for each exponent list in alist and each derivative pattern in MP. es: list of charge polynomials"""
    ex={(k,l):(b[k] if l==N else c[k][l]) for k in range(N) for l in range(k+1,N+1)}; tot=np.zeros((len(alist),NO+1,len(MP)),complex); one=np.array([1.,0,0]); z0s=[[sum(a[:m+1])+sum((c[k][l] for k in range(m+1) for l in range(k+1,m+1)),np.zeros(3))+m*one for m in range(N)] for a in alist]; bits=[sum(1<<i for i,m in enumerate(order) if M[m]) for M in MP]
    deform=any(e[1]!=0 for e in es)
    for G in geometry(N):
        if deform:
            K=12; rho=.4; rk=rho*np.exp(2j*np.pi*np.arange(K)/K); Fk=np.array([pmeval(N+1,x,p,[e[0]+e[1]*r for e in es],G,order)[bits] for r in rk]); F=[np.tensordot(np.exp(-2j*np.pi*np.arange(K)*j/K)/K/rho**j,Fk,1) for j in range(NO+1)]
        else: F=[pmeval(N+1,x,p,[e[0] for e in es],G,order)[bits]]
        exl=np.array([ex[R] for R in G['R']]); X=exl.T@G['lo']; al=[sum((ex[R] for R in G['van'] if G['rk'][R]>=l),np.zeros(3))+(len(G['pi'])-l)*one for l in range(len(G['pi']))]; nM=len(MP)
        for io,z0 in enumerate(z0s):
            ex_=[z0[m]+one for m in G['free']]+al; ws=[wser(a_,*w_,NO) for a_,w_ in zip(ex_,G['WX'])]; Y=X.copy()
            for m in G['pos']: Y=Y+np.outer(z0[m],G['Ly'][m])
            E=np.exp(Y[0])*expser(Y[1],Y[2],NO); T=[np.zeros((nM*G['n0']//G['shape'][-1]),complex) for _ in range(NO+1)]
            for j in range(NO+1):
                Gj=sum(F[i]*E[j-i] for i in range(min(j,len(F)-1)+1)); R=Gj.reshape(-1,G['shape'][-1])@ws[-1][:NO+1-j].T
                for i in range(NO+1-j): T[j+i]+=R[:,i]
            for d in range(N-2,-1,-1):
                U=[0]*(NO+1)
                for j in range(NO+1):
                    R=T[j].reshape(-1,G['shape'][d])@ws[d][:NO+1-j].T
                    for i in range(NO+1-j): U[j+i]=U[j+i]+R[:,i]
                T=U
            tot[io]+=np.array(T).reshape(NO+1,nM)
    return tot
def sinser(u,n): E=np.exp(1j*np.pi*u[0])*expser(np.array(1j*np.pi*u[1]),np.array(1j*np.pi*u[2]),n); return E.imag if True else 0
def J_AB(x,pL,pR,e,ML,MR,d,NO=None):
    """e: charge polynomials (e0,e1); d: regulator direction (delta_i=r d_i).  returns coefficients of r^{-2N..} ... r^0"""
    no=len(e); N=no-1; NO=2*N if NO is None else NO; q=x**.5; one=np.array([1.,0,0]); e=[pad(t) for t in e]; b=[x*pmul(e[i],e[N]) for i in range(N)]; c=[[x*pmul(e[i],e[k])+np.array([EPSX*(VAUX[i]*VAUX[k] if VPAIR is None else VPAIR[i][k]),0,0]) for k in range(N)] for i in range(N)]; b=[b[i]+np.array([EPSX*(VAUX[i]*VAUX[N] if VPAIR is None else VPAIR[i][N]),0,0]) for i in range(N)]; A={};B={}; ALL=sorted(set(ML)|set(MR)); groups={}
    for s in itertools.permutations(range(N)): groups.setdefault(tuple(tuple(e[i]) for i in s),[]).append(s)
    for reg,p in (('A',pL),('B',pR)):
        a=[x*pmul(e[i],e[i])/2+q*e[i]*p-one+np.array([EPSX*VAUX[i]**2/2 if VPAIR is None else 0.,d[i]/2,0]) for i in range(N)]
        if reg=='B': a=[-a[i]-b[i]-sum((c[i][k] for k in range(N) if k!=i),np.zeros(3))-2*one for i in range(N)]
        for g in groups.values():
            s0=g[0]; lab=list(s0)+[N]; MP=sorted(set(tuple(M[l] for l in list(s)+[N]) for s in g for M in ALL)); al=[[a[i] for i in s] for s in g]; order=list(range(N,-1,-1)) if reg=='A' else list(range(N+1)); uq={}; ref=[uq.setdefault(tuple(tuple(t) for t in q_),len(uq)) for q_ in al]; first=[ref.index(k_) for k_ in range(len(uq))]     # equal exponent lists (same charges and regulators) are computed once
            r_=ordint(N,[al[k_] for k_ in first],[b[i] for i in s0],[[c[i][k] for k in s0] for i in s0],MP,x,p,[e[lab[m]] for m in order],order,NO); r=[r_[k_] for k_ in ref]
            for u,s in enumerate(g): ix=[MP.index(tuple(M[l] for l in list(s)+[N])) for M in (ML if reg=='A' else MR)]; (A if reg=='A' else B)[s]=r[u][:,ix]
    return A,B,b,c,NO
def J(x,pL,pR,e,ML,MR,d,NO=None): return J_comb(len(e)-1,len(ML),*J_AB(x,pL,pR,e,ML,MR,d,NO))
def J_comb(N,nML,A,B,b,c,NO):
    T=np.zeros((2*N+1,nML),complex)      # orders -2N..0
    for s in A:
        for t in B:
            K=np.zeros(2*N+1); K[0]=(-1.)**N
            for i in range(N): K=np.convolve(K,sinser(b[i]+sum((c[i][k] for k in range(N) if k!=i and s.index(k)>s.index(i) and t.index(k)>t.index(i)),np.zeros(3)),2*N))[:2*N+1]
            for i in range(2*N+1):
                for j in range(2*N+1-i):
                    if i<=NO and j<=NO: T[i+j:]+=np.multiply.outer(K[:2*N+1-i-j],A[s][i]*B[t][j])
    return T
def coef(x,lev,ops,dirs=(1.,.55,-.35,.8),eta=(1.,-.7,.45,.3),NO=None):
    global PMAX
    PMAX=8 if any(o in 'OT' for o in ops) else 1
    CH={'O':1,'V':4,'T':3,'S':1}; q=x**.5; no=len(ops); n0={'0':0,'p':1,'t':2,'pl':0}.get(lev,0); pL,pR=(1/(2*q),-1/(2*q)) if lev=='pl' else (1/(4*q),-1/(4*q)) if lev=='h' else (n0*q,n0*q)
    if lev[0]=='g': pL=pR=float(lev[1:])      # generic momentum (tests)
    io=[i for i,o in enumerate(ops) if o in 'OT']; ML=[]
    for bits in itertools.product((0,1),repeat=len(io)):
        M=[0]*no
        for i,b in zip(io,bits): M[i]=b
        ML.append(tuple(M))
    MR=[tuple((1-M[i]) if ops[i] in 'OT' else 0 for i in range(no)) for M in ML]; seen={}
    for e in itertools.product((1,-1),repeat=no):
        ch=[t*CH[o] for t,o in zip(e,ops)]; s=sum(ch)
        # levels |+n>+|-n> (p, t): all assignments of the charges to the operators are summed explicitly.  Single terms depend on the direction of the regulator, because the energies of
        # |n> and |-n> in the presence of the regulated perturbation differ at order r, which multiplies the 1/r of the disconnected part (error in the version before 2026-12-31 14:40 for OOV on t, OOOO on p).
        # Assignments that differ by a permutation of movable operators of the same kind with the same regulator are equal (use equal directions, e.g. 1,1,1 for OOOO).
        # Levels without a partner (0, plaquette, h): terms that differ only by the assignment are equal, one representative is enough.
        if s==0 or (lev in ('p','t') and s==-2*n0): key=(tuple(sorted(zip(ops[:-1],dirs,ch[:-1]))),ch[-1]) if lev in ('p','t') else tuple(sorted(zip(ops,ch))); seen.setdefault(key,[ch,0,s]); seen[key][1]+=1
    tot={'row':0.,'diag':0.}; det=[]; poles={'row':np.zeros(2*no-2),'diag':np.zeros(2*no-2)}
    for ch,mu,s in seen.values():
        s4=sum(ch[i]*ch[k] for i in range(no) for k in range(i)); et=[0.]*no
        if s!=0 and s4==0: et=list(eta[:no-1]); et.append(-sum(et))
        T=J(x,pL,pR,[(float(c),h) for c,h in zip(ch,et)],ML,MR,dirs[:no-1],NO); rr={}
        for g,c2a in (('row',1),('diag',-1)):
            ph=np.array([1. if c2a==1 else ({0:1.,2:-1.}[(2*sum(M)-len(io))%4] if len(io)%2==0 else 0.) for M in ML]); v=mu*(T@ph); rr[g]=v; tot[g]+=v[-1]; poles[g]=poles[g]+v[:-1]
        det.append((ch,rr))
    cnt=math.factorial(no)
    for o in set(ops): cnt//=math.factorial(ops.count(o))
    nf=2**(-no/2)/(2*np.pi)**(no-1)*(-1)*(-1)**no/math.factorial(no)*cnt; return {g:complex(tot[g]*nf) for g in tot},{g:np.abs(poles[g]*nf) for g in poles},det
if __name__=='__main__':
    x=float(sys.argv[1]); lev=sys.argv[2]; ops=sys.argv[3]
    for i,k in enumerate(('nc','ns','nr','h','h1')):
        if len(sys.argv)>4+i: PAR[k]=type(PAR[k])(float(sys.argv[4+i]))
    dirs=tuple(float(t) for t in os.environ['DIRS'].split(',')) if 'DIRS' in os.environ else (1.,.55,-.35,.8); t0=time.time(); NO=int(os.environ['NO']) if 'NO' in os.environ else None; v,pol,det=coef(x,lev,ops,dirs,NO=NO); print(json.dumps(dict(x=x,lev=lev,ops=ops,**PAR,E={k:round(t.real,9) for k,t in v.items()},imag={k:float('%.1e'%abs(t.imag)) for k,t in v.items()},poles={k:[float('%.1e'%t) for t in p[-3:]] for k,p in pol.items()},sec=round(time.time()-t0,1))),flush=True)
