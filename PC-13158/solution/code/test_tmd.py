import os
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tmdlib import *; import itertools,time
xi,W=0.7,3.3
def strings(N):
    out=[]
    for s in range(1<<(2*N)):
        r=((s<<1)|(s>>(2*N-1)))&((1<<(2*N))-1)
        if s&r==0: out.append(s)
    return out
def fullV(N,xi,W):
    st=strings(N); n=len(st); V=np.zeros((n,n))
    for ia,a in enumerate(st):
        for ib,b in enumerate(st):
            w=1.0
            for i in range(N):
                UL,UR,DL,DR=a>>(2*i)&1,a>>(2*i+1)&1,b>>(2*i)&1,b>>(2*i+1)&1; k=UL+UR+DL+DR
                if k>1: w=0;break
                if k==0: w*=xi
                j=(i+1)%N; UL2,DL2=a>>(2*j)&1,b>>(2*j)&1
                if UR and DL2: w*=W
                if DR and UL2: w*=W
            V[ia,ib]=w
    S=np.zeros((n,n)); P=np.zeros((n,n)); ix={s:i for i,s in enumerate(st)}; m=(1<<(2*N))-1
    for i,s in enumerate(st): S[ix[((s<<1)|(s>>(2*N-1)))&m],i]=1; P[ix[int(format(s,f'0{2*N}b')[::-1],2)],i]=1
    return V,S,P
def brute(N,R,xi,W):
    """direct enumeration on the rotated torus: rows r, sites x=2i+(r%2) mod 2N; up-left/up-right bonds; R even >=4"""
    sid={}; 
    for r in range(R):
        for i in range(N): sid[(r,(2*i+r%2)%(2*N))]=len(sid)
    pos=list(sid); E=[]; lab={}
    for (r,x) in pos:
        for d in (-1,1): lab[(r,x,d)]=len(E); E.append((sid[(r,x)],sid[((r+1)%R,(x+d)%(2*N))]))
    par=[]   # parallel pairs: UR(r,x)||UR(r-1,x+1);  UL(r,x+2)||UL(r-1,x+1)
    for (r,x) in pos: par.append((lab[(r,x,1)],lab[((r-1)%R,(x+1)%(2*N),1)])); par.append((lab[(r,(x+2)%(2*N),-1)],lab[((r-1)%R,(x+1)%(2*N),-1)]))
    n=len(pos); inc=[[] for _ in range(n)]
    for e,(u,v) in enumerate(E): inc[u].append((e,v)); inc[v].append((e,u))
    occ=[0]*n; on=[0]*len(E); tot=0.0
    def rec(i,mon):
        nonlocal tot
        while i<n and occ[i]: i+=1
        if i==n: tot+=xi**mon*W**sum(on[a]&on[b] for a,b in par); return
        occ[i]=1; rec(i+1,mon+1)
        for e,v in inc[i]:
            if not occ[v]: occ[v]=1; on[e]=1; rec(i+1,mon); on[e]=0; occ[v]=0
        occ[i]=0
    rec(0,0); return tot
which=sys.argv[1] if len(sys.argv)>1 else 'sectors'      # brute: enumeration of all configurations on small tori;  sectors: reduced against projected full matrices
if which=='brute':
    for N,R in ((3,4),(4,4)):
        V,S,P=fullV(N,xi,W); M=S@V@S.T@V; z=np.trace(np.linalg.matrix_power(M,R//2)); b=brute(N,R,xi,W); print('torus N,R=',N,R,'Tr',z,'brute',b,'rel',abs(z/b-1),flush=True)
else:
    for N in (2,3,4,5,6):
        V,S,P=fullV(N,xi,W); n=len(V); print('N',N,'dim',n,'V sym',abs(V-V.T).max(),'[V,S2]',abs(V@S@S-S@S@V).max(),'[V,P]',abs(V@P-P@V).max())
        S2=S@S
        for K in ((0,1) if N%2==0 else (0,)):
            pr=np.zeros((n,n)); X=np.eye(n)
            for t in range(N): pr+=(-1)**(K*t)*X; X=S2@X
            pr/=N
            for p in (1,-1):
                Pm=pr@(np.eye(n)+p*P)/2; e,U=np.linalg.eigh((Pm+Pm.T)/2); B=U[:,e>0.5]; o=VD(N,K,p)
                if o.dim!=B.shape[1]: print('DIM MISMATCH',N,K,p,o.dim,B.shape[1]); continue
                if o.dim==0: continue
                A=np.array([o.V(xi,W,np.eye(o.dim)[i]).copy() for i in range(o.dim)]); d1=abs(np.linalg.eigvalsh((A+A.T)/2)-np.linalg.eigvalsh(B.T@V@B)).max()
                msg=f'  K={K} P={p:+d} dim {o.dim} V-spectrum diff {d1:.1e} asym {abs(A-A.T).max():.1e}'
                if K==0:
                    q=OpK0(N,p); Q=np.array([q.apply(xi,W,np.eye(q.dim)[i]).copy() for i in range(q.dim)]).T; e1=np.linalg.eigvals(Q); e2=np.linalg.eigvals(B.T@S@V@B)
                elif p==1:
                    q=OpKpi(N); Q=np.array([q.apply(xi,W,np.eye(q.dim)[i]).copy() for i in range(q.dim)]).T; e1=np.linalg.eigvals(Q); e2=np.linalg.eigvals(B.T@S@V@S.T@V@B)
                else: print(msg); continue
                d2=max(min(abs(e2-z)) for z in e1); d3=max(min(abs(e1-z)) for z in e2); print(msg,f'Q/M-spectrum diff {max(d2,d3):.1e}  max|Im| {abs(e2.imag).max():.2e}')
