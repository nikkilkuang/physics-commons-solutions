"""Perturbative energy coefficients of the twist-field level sigma (dimension 1/8) from KLT-factorised integrals in s=sqrt z.
 n operators, the last one at s=1 (N=n-1 integrations); chiral correlator in the twisted sector: prod_{i<k} [(s_i-s_k)/(s_i+s_k)]^{x ch_i ch_k} x polynomial of the descendants.  A change of sign of s_i equals a change of sign of the
 charge i, so the sum over the charges of the operators cos(ch q phi) becomes an integral over the whole s plane.  |l(s)|^2 -> l(xi) l(eta)+i0 for every linear form l (rotation of the contour of Im s): the plane integral is
 (i/2)^N sum over pairs of chambers (order of |s_i|, signs) of phases x real integrals.  Every chamber is mapped to 0<s<...<1 by a rescaling (largest |s|=1; regulator directions d_i with sum 0).
 usage: ktw.py x ops      ops: O (spin-2 descendant of the polarization, coupling gam), V ((4,0)), U<h> not implemented;   tests: test_ktw.py"""
import os
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import sys,itertools,math,json,time,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kjs
from kjs import expser,pad
CH={'O':1.,'V':4.}
def pairf(t):
    """pair functions for operators a (at s_a) and b (at s_b), t=s_b/s_a: linear term of zJ at a from b: k1=s_a s_b/(s_a^2-s_b^2), of z^2 dJ: k2;  contractions <J_a J_b>, <J'_a J_b>, <J_a J'_b>, <J'_a J'_b> (all times powers of z)"""
    u=1/(1-t*t); t2=t*t; k1=t*u; k2=-.5*t*u-t*u*u
    P=.5*(1+t2)*t*u*u                                        # z_a z_b f,  f=(z_a+z_b)(z_a z_b)^{-1/2}/(2 (z_a-z_b)^2)
    Pa=.5*t*u*u*(1-.5*(1+t2)-2*(1+t2)*u)                     # z_a^2 z_b d_a f
    Pb=.5*t*u*u*(t2-.5*(1+t2)+2*(1+t2)*t2*u)                 # z_a z_b^2 d_b f
    # z_a^2 z_b^2 d_a d_b f :  f=(1/2) m g, m=(z_a+z_b)(z_a z_b)^{-1/2}, g=(z_a-z_b)^-2
    m=(1+t2)/t; ma=(1/t)-.5*m; mb=t-.5*m; mab=-.5/t-.5*t+.25*m      # m, z_a m_a, z_b m_b, z_a z_b m_ab
    g=u*u; ga=-2*u**3; gb=2*t2*u**3; gab=-6*t2*u**4                   # z_a^2 g, z_a^3 g_a, z_a^2 z_b g_b, z_a^3 z_b g_ab
    Pab=.5*(mab*g+ma*gb+mb*ga+m*gab)*t2
    return k1,k2,P,Pa,Pb,Pab
def desc(x,ch,isO,pf,patterns,n0):
    """product over the operators i with pattern[i]=1 of chi_i=c11 J'+c2 J^2-b/12 (cylinder), charges ch_i (in units q);  pf[(i,k)]=pair functions with a=i,b=k"""
    n=len(ch); q=x**.5; a=1.5/(x+1); c2=.5-a*x; b=2*x+.5-3*a*x; v0=c2/8-b/12; O=[i for i in range(n) if isO[i]]
    A={};Ap={}
    for i in O:
        A[i]=-q*ch[i]/2+sum(q*ch[k]*pf[(i,k)][0] for k in range(n) if k!=i); Ap[i]=3*q*ch[i]/8+sum(q*ch[k]*pf[(i,k)][1] for k in range(n) if k!=i)
    c1={i:q*ch[i]*(1-a) for i in O}; X={i:c1[i]*Ap[i]+c2*A[i]**2+v0 for i in O}
    P=lambda i,k:pf[(i,k)][2]
    LJ=lambda i,k:2*c2*A[i]*P(i,k)+c1[i]*pf[(i,k)][3]                       # <L_i J_k>, L_i=2 c2 A_i J_i+c11 J'_i
    LL=lambda i,k:4*c2*c2*A[i]*A[k]*P(i,k)+2*c2*(A[i]*c1[k]*pf[(i,k)][4]+A[k]*c1[i]*pf[(i,k)][3])+c1[i]*c1[k]*pf[(i,k)][5]
    memo={}
    def W(S):      # connected correlator of chi over the set S
        if S in memo: return memo[S]
        k=len(S)
        if k==1: r=X[S[0]]
        elif k==2: r=LL(*S)+2*c2*c2*P(*S)**2
        else:
            r=0
            for p in itertools.permutations(S):
                if p[0]<p[-1]:      # open chains
                    t=LJ(p[0],p[1])*LJ(p[-1],p[-2])*(2*c2)**(k-2)
                    for i in range(1,k-2): t=t*P(p[i],p[i+1])
                    r=r+t
            for p in itertools.permutations(S[1:]):
                if p[0]<p[-1]:      # rings
                    c=(S[0],)+p; t=(2*c2)**k
                    for i in range(k): t=t*P(c[i],c[(i+1)%k])
                    r=r+t
        memo[S]=r; return r
    full={():1.}
    def F(S):
        if S in full: return full[S]
        r=0; f=S[0]; rest=S[1:]
        for k in range(len(rest)+1):
            for T in itertools.combinations(rest,k): r=r+W((f,)+T)*F(tuple(t for t in rest if t not in T))
        full[S]=r; return r
    return [np.broadcast_to(np.asarray(F(tuple(i for i in O if p[i])),complex),(n0,)) for p in patterns]
def sector(a):
    """contribution of one sector of the integration region to the series coefficients r^{-N..NO-N} of  int_{0<s_0<...<s_{N-1}<s_N=1} prod ds_k/s_k s_k^{r d_k} x correlator,  for every chamber in labs:
    (ch0: signed charges in the order of the points, eta: relative deformations ch=ch0 (1+eta r), isO, D[m]=sum of d over the points 0..m, patterns)"""
    N,x,sec,labs,NO=a; R_=[(k,l) for k in range(N) for l in range(k+1,N+1)]; one=np.array([1.,0,0]); res=[0.]*len(labs)
    for G in kjs._build(N,[sec]):
        n0=G['n0']; ox={R:(G['om'][i,0]+1j*G['om'][i,1])[:n0] for i,R in enumerate(G['R'])}; pf={}
        if any(any(l[2]) for l in labs):
            for (k,l),o in ox.items(): t=1-o; p=pairf(t); pf[(l,k)]=p; pf[(k,l)]=(-p[0],.5*p[0]-t*t*p[0]/(1-t*t),p[2],p[4],p[3],p[5])      # a=l (larger |s|), b=k, t=s_k/s_l
        LQ=G['lo'][:,:n0]-np.array([np.log(2-ox[R]) for R in G['R']]); np_=len(G['pi'])
        for il,(ch0,eta,isO,D,patterns) in enumerate(labs):
            nM=len(patterns); dfm=any(eta); ex={R:x*ch0[R[0]]*ch0[R[1]]*np.array([1.,eta[R[0]]+eta[R[1]],eta[R[0]]*eta[R[1]]]) for R in R_}
            if not any(isO): F=[np.ones((1,n0),complex)]
            elif dfm:      # polynomial in r of degree <=2 per descendant
                K=2*sum(isO)+1; rho=.5; rk=rho*np.exp(2j*np.pi*np.arange(K)/K); Fk=np.array([np.array(desc(x,[c*(1+e*r) for c,e in zip(ch0,eta)],isO,pf,patterns,n0)) for r in rk]); F=[np.tensordot(np.exp(-2j*np.pi*np.arange(K)*j/K)/K/rho**j,Fk,1) for j in range(min(NO+1,K))]
            else: F=[np.array(desc(x,ch0,isO,pf,patterns,n0))]
            X=np.array([ex[R] for R in G['R']]).T@LQ
            al=[sum((ex[R] for R in G['van'] if G['rk'][R]>=l),np.zeros(3))+(np_-l)*one for l in range(np_)]; z0=[np.array([0.,D[m],0.]) for m in range(N)]      # exponent of y_m (measure dy/y)
            ws=[kjs.wser(a_,*w_,NO) for a_,w_ in zip([z0[m] for m in G['free']]+al,G['WX'])]; Y=X.copy()
            for m in G['pos']: Y=Y+np.outer(z0[m]-one,G['Ly'][m])
            E=np.exp(Y[0])*expser(Y[1],Y[2],NO); T=[np.zeros((nM*n0//G['shape'][-1]),complex) for _ in range(NO+1)]
            for j in range(NO+1):
                Gj=sum(F[i]*E[j-i] for i in range(min(j,len(F)-1)+1)); R=Gj.reshape(-1,G['shape'][-1])@ws[-1][:NO+1-j].T
                for i in range(NO+1-j): T[j+i]+=R[:,i]
            for d in range(N-2,-1,-1):
                U=[0]*(NO+1)
                for j in range(NO+1):
                    R=T[j].reshape(-1,G['shape'][d])@ws[d][:NO+1-j].T
                    for i in range(NO+1-j): U[j+i]=U[j+i]+R[:,i]
                T=U
            res[il]=res[il]+np.array(T).reshape(NO+1,nM)
    return res
def ordtw(N,x,labs,NO,pool=None):
    secs=list(kjs.sectors(N)); chunk=max(1,len(labs)//8) if N>2 else len(labs); jobs=[(N,x,s,labs[i:i+chunk],NO) for s in sorted(secs,key=lambda q:-len(q[1])) for i in range(0,len(labs),chunk)]; idx=[i for s in secs for i in range(0,len(labs),chunk)]; out=[0.]*len(labs)
    for i,r in zip(idx,(pool.imap(sector,jobs) if pool else map(sector,jobs))):
        for k,t in enumerate(r): out[i+k]=out[i+k]+t
    return out
def chambers(N): return [(o,e+(1,)) for o in itertools.permutations(range(N+1)) for e in itertools.product((1,-1),repeat=N)]
def coef(x,ops,dirs,eta=None,NO=None,pool=None):
    """coefficient of the product of the couplings of ops in x_sigma (energy in units 2 pi/l; ground state energy of the twisted sector, not relative to the untwisted ground state).  returns {'row','diag': value} and the coefficients of 1/r^k (must vanish)"""
    kjs.PMAX=8 if 'O' in ops else 1; n=len(ops); N=n-1; NO=2*N if NO is None else NO; ch=[CH.get(o,o) if not isinstance(o,float) else o for o in ops]; isO=[o=='O' for o in ops]; eta=list(eta) if eta else [0.]*n; io=[i for i in range(n) if isO[i]]
    pat=[]
    for bits in itertools.product((0,1),repeat=len(io)):
        M=[0]*n
        for i,b in zip(io,bits): M[i]=b
        pat.append(tuple(M))
    comp=[pat.index(tuple(1-m if isO[i] else 0 for i,m in enumerate(M))) for M in pat]; d=list(dirs[:N]); d.append(-sum(d)); C=chambers(N); J=np.zeros((len(C),NO+1,len(pat)),complex); memo={}
    for q_,(o,e) in enumerate(C):
        lab=tuple((ops[i],e[i]*ch[i],eta[i],d[i]) for i in o); P=[tuple(M[i] for i in o) for M in pat]; memo.setdefault(lab,([t[1] for t in lab],[t[2] for t in lab],[isO[i] for i in o],np.cumsum([t[3] for t in lab])[:N],P))      # chambers with equal labels (identical operators with equal regulators) are computed once
    ks=list(memo); val={k:dict(zip(memo[k][4],r.T)) for k,r in zip(ks,ordtw(N,x,[memo[k] for k in ks],NO,pool))}
    for q_,(o,e) in enumerate(C): lab=tuple((ops[i],e[i]*ch[i],eta[i],d[i]) for i in o); J[q_]=np.array([val[lab][tuple(M[i] for i in o)] for M in pat]).T
    # phases
    rk=np.array([[o.index(i) for i in range(n)] for o,_ in C]); sg=np.array([e for _,e in C]); m=len(C); ph0=np.zeros((m,m)); ph1=np.zeros((m,m)); ph2=np.zeros((m,m)); sign=np.ones((m,m))
    for i in range(N): opp=sg[:,None,i]!=sg[None,:,i]; sign*=np.where(opp,-1,1); ph1+=opp*d[i]
    for i in range(n):
        for k in range(i+1,n):
            big=rk[:,i]>rk[:,k]; sm=np.where(big,sg[:,i],-sg[:,k]); sp=np.where(big,sg[:,i],sg[:,k]); w=(sm[:,None]!=sm[None,:]).astype(float)-(sp[:,None]!=sp[None,:]); c=x*ch[i]*ch[k]; ph0+=w*c; ph1+=w*c*(eta[i]+eta[k]); ph2+=w*c*eta[i]*eta[k]
    E=np.exp(1j*np.pi*ph0)*sign*expser(1j*np.pi*ph1,1j*np.pi*ph2,2*N); T=np.zeros((2*N+1,len(pat)),complex)      # orders r^-2N..r^0
    for i in range(2*N+1):
        for j in range(2*N+1-i):
            for k in range(2*N+1-i-j):
                if i<=NO and j<=NO: T[i+j+k]+=np.einsum('cp,cd,dp->p',J[:,i],E[k],J[:,j][:,comp],optimize=True)
    cnt=math.factorial(n)
    for o in set(ops): cnt//=math.factorial(ops.count(o))
    T=T*(.5j)**N*2*4**N*math.prod(4**(-c*c*x) for c in ch)*2**(-n/2)/(2*np.pi)**N*(-1)*(-1)**n/math.factorial(n)*cnt; out={};pol={}
    for g,c2a in (('row',1),('diag',-1)):
        w=np.array([1. if c2a==1 else ({0:1.,2:-1.}[(2*sum(M)-len(io))%4] if len(io)%2==0 else 0.) for M in pat]); v=T@w; out[g]=complex(v[-1]); pol[g]=np.abs(v[:-1])
    return out,pol
if __name__=='__main__':
    x=float(sys.argv[1]); ops=sys.argv[2]; t0=time.time(); v,p=coef(x,ops,(1.,.55,-.35)); print({k:(round(t.real,9),float('%.1e'%abs(t.imag))) for k,t in v.items()},{k:['%.1e'%t for t in q] for k,q in p.items()},'%.1fs'%(time.time()-t0))
