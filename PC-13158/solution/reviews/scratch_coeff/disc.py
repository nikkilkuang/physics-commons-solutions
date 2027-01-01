# twisted sector: w=sqrt(z)=(1-t)/(1+t); operator 3 at t=0, |t|<1 <-> one sheet, other sheet <-> charge flip.
# chiral propagators are Laurent polynomials in u_ij=(t_i-t_j)/(1-t_i t_j). region |t2|<|t1|<1, s=t2/t1, T=t1^2
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, mpmath as mp, itertools
mp.mp.dps=40
LD=np.longdouble
def ld(v): return LD(mp.nstr(mp.mpf(v),25))
class Pol(dict):
    """Laurent polynomial in (t1,t2,u12): key (a,b,m)"""
    def __add__(A,B):
        R=Pol(A)
        for k,v in B.items(): R[k]=R.get(k,0)+v
        return R
    def __mul__(A,B):
        if not isinstance(B,Pol): return Pol({k:v*B for k,v in A.items()})
        R=Pol()
        for k,v in A.items():
            for l,w in B.items():
                key=(k[0]+l[0],k[1]+l[1],k[2]+l[2]); R[key]=R.get(key,0)+v*w
        return R
one=Pol({(0,0,0):mp.mpf(1)})
class Chiral:
    def __init__(S,x,ch,cl):
        """ch: charges of sites 0,1,2 ; cl: cluster label per site (contractions only inside a cluster)"""
        x=mp.mpf(x); q=mp.sqrt(x); a=mp.mpf(3)/(2*(1+x)); b=2*x+mp.mpf(1)/2-3*a*x
        S.q=q; S.c11=q*(1-a); S.c2=mp.mpf(1)/2-a*x; S.b12=b/12; S.ch=ch; S.cl=cl; S.x=x
        J=S.J=[];K=S.K=[]
        for i in range(3):
            j_=one*(-q*ch[i]/2); k_=one*(3*q*ch[i]/8)
            for j in range(3):
                if j!=i and cl[i]==cl[j]:
                    sg=1 if i<j else -1    # u_ij = sg * u(min,max)
                    # f=-(1-u^2)/(4u), theta_i f = -(1-u^4)/(16u^2)
                    j_=j_+S.lau(i,j,{-1:-mp.mpf(sg)/4,1:mp.mpf(sg)/4})*(q*ch[j])
                    k_=k_+S.lau(i,j,{-2:-mp.mpf(1)/16,2:mp.mpf(1)/16,-1:mp.mpf(sg)/4,1:-mp.mpf(sg)/4})*(q*ch[j])
            J.append(j_);K.append(k_)
        S.E=[K[i]*(S.c11*ch[i])+(J[i]*J[i]+one*(mp.mpf(1)/8))*S.c2+one*(-S.b12) for i in range(3)]
    def lau(S,i,j,c):
        p=(min(i,j),max(i,j)); f={(0,1):(0,0,1),(0,2):(1,0,0),(1,2):(0,1,0)}[p]
        return Pol({(f[0]*m,f[1]*m,f[2]*m):v for m,v in c.items()})
    def C11(S,i,j): return S.lau(i,j,{-2:mp.mpf(1)/16,2:-mp.mpf(1)/16})
    def C21(S,i,j):  # second derivative at i, first at j ; u=u_ij
        sg=1 if i<j else -1; r=mp.mpf(1)/32; 
        return S.lau(i,j,{-3:sg*r,-1:-sg*r,1:sg*r,3:-sg*r,-2:-2*r,2:2*r})
    def C22(S,i,j): r=mp.mpf(1)/128; return S.lau(i,j,{-4:-3*r,-2:12*r,2:-12*r,4:3*r})
    def con2(S,i,j):
        if S.cl[i]!=S.cl[j]: return Pol()
        n=S.ch; c1,c2=S.c11,S.c2
        return S.C22(i,j)*(c1*c1*n[i]*n[j])+S.C21(i,j)*S.J[j]*(2*c1*c2*n[i])+S.C21(j,i)*S.J[i]*(2*c1*c2*n[j])+S.C11(i,j)*S.J[i]*S.J[j]*(4*c2*c2)+S.C11(i,j)*S.C11(i,j)*(2*c2*c2)
    def leg(S,i,j):
        if S.cl[i]!=S.cl[j]: return Pol()
        return S.C21(i,j)*(S.c11*S.ch[i])+S.C11(i,j)*S.J[i]*(2*S.c2)
    def corr(S,sites):
        E=S.E
        if len(sites)==0: return one
        if len(sites)==1: return E[sites[0]]
        if len(sites)==2: i,j=sites; return E[i]*E[j]+S.con2(i,j)
        R=E[0]*E[1]*E[2]+E[0]*S.con2(1,2)+E[1]*S.con2(0,2)+E[2]*S.con2(0,1)
        for j in range(3):
            i,k=(j+1)%3,(j+2)%3; R=R+S.leg(i,j)*S.leg(k,j)*(2*S.c2)
        if S.cl[0]==S.cl[1]==S.cl[2]: R=R+S.C11(0,1)*S.C11(1,2)*S.C11(0,2)*(8*S.c2**3)
        return R
def binom_series(al,n):
    """coefficients of (1-s)^al"""
    c=[mp.mpf(1)]
    for i in range(n-1): c.append(c[-1]*(i-al)/(i+1))
    return np.array([ld(v) for v in c],dtype=LD)
JO=8; LO=6   # offsets: lowest powers t1^-JO , s^-LO
class Region:
    """arrays of coefficients of t1^(j-JO) s^(l-LO) for |t2|<|t1|<1, including 1/((1-t1^2)(1-t2^2))"""
    def __init__(R,al12,nj,nl):
        R.al=mp.mpf(al12); R.nj=nj; R.nl=nl; R.cache={}
    def X(R,m):
        if m in R.cache: return R.cache[m]
        nk=R.nj//2+1; nl=R.nl; cs=binom_series(R.al+m,nl); ct=binom_series(-R.al-m,nk)
        F=np.zeros((nk,nl),dtype=LD)
        for k in range(min(nk,nl)): F[k,k:]=ct[k]*cs[:nl-k]
        for k in range(1,nk): F[k]+=F[k-1]
        for k in range(1,nk): F[k,2:]+=F[k-1,:-2]
        R.cache[m]=F; return F
    def arr(R,P):
        A=np.zeros((R.nj,R.nl),dtype=LD)
        ms=sorted(set(k[2] for k in P))
        for m in ms:
            X=R.X(m)
            for (a,b,mm),v in P.items():
                if mm!=m or v==0: continue
                j0=a+b+m+JO; l0=b+LO; assert j0>=0 and l0>=0,(a,b,m)
                nr=(R.nj-j0+1)//2
                A[j0:j0+2*nr:2,l0:]+=ld(v)*X[:nr,:R.nl-l0]
        return A
CL=[((0,0,0),1),((0,0,1),-1),((0,1,0),-1),((1,0,0),-1),((0,1,2),2)]
def labelled(x,charges,assign,nj,nl,epsj,epsl,connected=True):
    """sum over signs of charges at sites 1,2 and over both regions of the integral over both discs.
    charges=(n1,n2,n3) absolute values ; assign: list of (sitesL,sitesR). returns array[assign][ie] of regulated sums (no 4^-x prefactors)"""
    x=mp.mpf(x); out=np.zeros((len(assign),len(epsj)),dtype=LD)
    j=np.arange(nj)-JO; l=np.arange(nl)-LO
    phij=[np.exp(-(LD(e)*(j+2))**4) for e in epsj]; phil=[np.exp(-(LD(e)*(l+1))**4) for e in epsl]
    for perm in ((0,1),(1,0)):      # which labelled operator is the outer one
        for s1,s2 in itertools.product((1,-1),repeat=2):
            chl=[charges[perm[0]]*s1,charges[perm[1]]*s2,charges[2]]
            mp_=lambda sites: tuple(sorted({perm[0]:0,perm[1]:1,2:2}[q_] for q_ in sites))
            for cl,sg in (CL if connected else CL[:1]):
                C=Chiral(x,chl,cl)
                same=lambda i,k: 1 if cl[i]==cl[k] else 0
                a12=x*chl[0]*chl[1]*same(0,1); a13=x*chl[0]*chl[2]*same(0,2); a23=x*chl[1]*chl[2]*same(1,2)
                R=Region(a12,nj,nl); e1=a12+a13+a23; e2=a23
                dj=np.array([ld(1/(e1+int(v)+2)) if abs(e1+int(v)+2)>mp.mpf(10)**-20 else LD(0) for v in j],dtype=LD); dl=np.array([ld(1/(e2+int(v)+1)) if abs(e2+int(v)+1)>mp.mpf(10)**-20 else LD(0) for v in l],dtype=LD)
                memo={}
                def get(sites):
                    if sites not in memo: memo[sites]=R.arr(C.corr(sites))
                    return memo[sites]
                for ia,(sL,sR) in enumerate(assign):
                    Y=get(mp_(sL))*get(mp_(sR))
                    assert np.all(Y[dj==0]==0) and np.all(Y[:,dl==0]==0)   # no logarithm at t=0
                    Y=Y*dj[:,None]*dl[None,:]
                    for ie in range(len(epsj)): out[ia,ie]+=sg*16*(phij[ie]@Y@phil[ie])
                memo.clear()
    return out
