"""Formal/convergent series of the reflection-symmetric deformed horizon at a resonance z=z_{l,n0} in conformal gauge.
Unknowns (solution.md, Sections 2 and 4): om1=a, psi1=b+2a, kap1=b+c, Y=Y0+e^{psi0} h ; each = sum_k U_k(x) t^k, t=r^{n0}, d/ds=n0 k.
a,b,c even polynomials, h=(1-x^2)*odd polynomial in x (parity <=> equatorial reflection; regularity at the axes automatic).
High precision (python-flint midpoints): numerical, not certified."""
import sys, time, pickle
from kds import *
class Series:
    te=staticmethod(lambda j:2*j); to=staticmethod(lambda j:2*j+1)   # degrees of the basis functions (parity); overridden in nonsymmetric.py
    def nodes(S): return cheb_nodes(S.M)
    def __init__(S,z,n0,M,K):
        S.z=z;S.n0=n0;S.M=M;S.K=K; S.lam,S.d,S.E=params(z); lam,d,E=S.lam,S.d,S.E; S.mu=2*lam/E; w=z.sqrt()
        S.xs=xs=S.nodes(); te,to=S.te,S.to; T,D,DD=cheb_table(xs,2*M+2)
        F=S.F=[]                                # per node coefficient functions
        for x in xs:
            o=1-x*x; e=1+d*x*x; B=1+z*x*x; p0=o*e; p1=-2*x*e+2*d*x*o; p2=-2*e-8*d*x*x+2*d*o
            be=2*z*x/B; bex=2*z/B-be*be; q=p0/E; th2=2*w/B; ps=p1/p0-be; psx=p2/p0-(p1/p0)**2-bex
            W=(p0*psx+p1*ps)/E-q*ps*ps          # psi0''-psi0'^2+P'psi0' ; (p0 ps)_x/E - q ps^2
            F.append(dict(x=x,B=B,p0=p0,p1=p1,q=q,be=be,th2=th2,ps=ps,W=W,o=o))
        # basis tables: ev[f][i][j]=(value,x-derivative,second)
        S.even=[[(T[i][te(j)],D[i][te(j)],DD[i][te(j)]) for j in range(M)] for i in range(M)]
        S.odd=[[None]*M for _ in range(M)]
        for i,x in enumerate(xs):
            o=1-x*x
            for j in range(M):
                t,t1,t2=T[i][to(j)],D[i][to(j)],DD[i][to(j)]; S.odd[i][j]=(o*t,-2*x*t+o*t1,-2*t-4*x*t1+o*t2)
        S.c=[]                                  # coefficient vectors per order k (index k-1): 4M list
        S.v={q:[] for q in ('a','ax','b','bx','c','h','v')}   # node values; v=h_x+psi0_x h
        S.ek=[]; S.ep=[]                        # exp(kap1)-1, exp(-2psi1)-1 (node values per order)
    def matrix(S,n):
        M=S.M; A=arb_mat(4*M,4*M); E=S.E; mu=S.mu
        for i,f in enumerate(S.F):
            p0,p1,q,be,th2,ps,W,B=f['p0'],f['p1'],f['q'],f['be'],f['th2'],f['ps'],f['W'],f['B']; mB=mu*B
            for j in range(M):
                t,t1,t2=S.even[i][j]; o,o1,o2=S.odd[i][j]; v=o1+ps*o
                sl=(p0*t2+p1*t1)/E
                A[i,j]=sl+p1*t1/(2*E)+(n*n+2*n)*t; A[i,M+j]=mB*t; A[i,2*M+j]=mB*t
                A[M+i,j]=-2*n*t-q*be*t1-4*q*th2*th2*t; A[M+i,M+j]=sl+(n*n+n)*t-2*q*th2*th2*t-mB*t; A[M+i,2*M+j]=-mB*t; A[M+i,3*M+j]=2*q*th2*v
                A[2*M+i,j]=6*q*th2*th2*t; A[2*M+i,M+j]=-2*n*t-q*be*t1+3*q*th2*th2*t+mB*t; A[2*M+i,2*M+j]=sl-p1*t1/(2*E)+n*n*t+mB*t; A[2*M+i,3*M+j]=-3*q*th2*v
                A[3*M+i,j]=-3*q*th2*t1; A[3*M+i,M+j]=-2*q*th2*t1; A[3*M+i,3*M+j]=(p0*o2+p1*o1)/E+(n*n+n+W)*o
        return A
    def push(S,sol):
        M=S.M; cs=[mid(sol[k,0]) for k in range(4*M)]; S.c.append(cs); ca,cb,cc,ch=[cs[q*M:(q+1)*M] for q in range(4)]
        R=range(M); ev=lambda i,c,s: mid(sum((c[j]*S.even[i][j][s] for j in R),arb(0))); od=lambda i,c,s: mid(sum((c[j]*S.odd[i][j][s] for j in R),arb(0)))
        a=[ev(i,ca,0) for i in R]; b=[ev(i,cb,0) for i in R]; c=[ev(i,cc,0) for i in R]; h=[od(i,ch,0) for i in R]
        S.v['a'].append(a);S.v['b'].append(b);S.v['c'].append(c);S.v['h'].append(h)
        S.v['ax'].append([ev(i,ca,1) for i in R]);S.v['bx'].append([ev(i,cb,1) for i in R]); S.v['v'].append([od(i,ch,1)+S.F[i]['ps']*h[i] for i in R])
        # exponentials: order k of e^u: (1/k) sum j u_j (e^u)_{k-j}
        k=len(S.c)
        for st,u in ((S.ek,lambda j,i:S.v['b'][j-1][i]+S.v['c'][j-1][i]),(S.ep,lambda j,i:-2*(S.v['b'][j-1][i]+2*S.v['a'][j-1][i]))):
            st.append([mid(u(k,i)+sum((j*u(j,i)*st[k-j-1][i] for j in range(1,k)),arb(0))/k) for i in R])
    def source(S,k):
        """order-k nonlinear terms from orders <k"""
        M=S.M; n0=S.n0; v=S.v; N=arb_mat(4*M,1); J=range(1,k)
        for i,f in enumerate(S.F):
            q,th2,B=f['q'],f['th2'],f['B']; mB=S.mu*B
            g=lambda A,Ax,C,Cx: sum((n0*n0*j*(k-j)*v[A][j-1][i]*v[C][k-j-1][i]+q*v[Ax][j-1][i]*v[Cx][k-j-1][i] for j in J),arb(0))
            aa=g('a','ax','a','ax'); ab=g('a','ax','b','bx'); bb=g('b','bx','b','bx')
            ah=g('a','ax','h','v'); bh=g('b','bx','h','v')
            VV=[arb(0)]*(k+1)                   # |V1|^2 at orders 2..k
            for m in range(2,k+1): VV[m]=sum((n0*n0*j*(m-j)*v['h'][j-1][i]*v['h'][m-j-1][i]+q*v['v'][j-1][i]*v['v'][m-j-1][i] for j in range(1,m)),arb(0))
            # nonlinear parts of the exponentials at order k (need order-k linear part removed)
            epsk=sum((j*(v['b'][j-1][i]+v['c'][j-1][i])*S.ek[k-j-1][i] for j in J),arb(0))/k
            epsp=sum((-2*j*(v['b'][j-1][i]+2*v['a'][j-1][i])*S.ep[k-j-1][i] for j in J),arb(0))/k
            Q=VV[k]+epsp*q*th2*th2+sum((S.ep[j-1][i]*(2*q*th2*v['v'][k-j-1][i]+VV[k-j]) for j in J),arb(0))
            N[i,0]=mid(-aa-mB*epsk); N[M+i,0]=mid(-ab-Q+mB*epsk); N[2*M+i,0]=mid(-bb/2+3*Q/2-mB*epsk); N[3*M+i,0]=mid(2*bh+3*ah)
        return N
    def first(S):
        """null vector at k=1 by bordering; returns border residual"""
        M=S.M; A=S.matrix(S.n0); L=4*M; G=arb_mat(L+1,L+1)
        for i in range(L):
            for j in range(L): G[i,j]=mid(A[i,j])
            G[i,L]=arb((i*7919+13)%101)/101
        for j in range(M): G[L,M+j]=1          # normalisation b(x=1)=1
        r=arb_mat(L+1,1); r[L,0]=1; s=G.solve(r); S.push(s); return s[L,0]
    def step(S,k): S.push(S.matrix(arb(S.n0*k)).solve(S.source(k)))
    def value(S,k,x,which):
        """evaluate order-k coefficient at arbitrary x: which in a,b,c,h"""
        x=arb(x); T,_,_=cheb_table([x],2*S.M+2); c=S.c[k-1]; M=S.M; q='abch'.index(which)
        return sum((c[q*M+j]*(T[0][S.te(j)] if q<3 else (1-x*x)*T[0][S.to(j)]) for j in range(M)),arb(0))
RES={'2,3':('0.6968275698883117',2,3),'3,2':('1.6421035661491643',3,2)}
if __name__=='__main__':
    key=sys.argv[1]; M=int(sys.argv[2]); K=int(sys.argv[3]); bits=int(sys.argv[4]) if len(sys.argv)>4 else 300
    z0,l,n0=RES[key]; ctx.prec=bits; z=find_resonance(arb(z0),l,n0,max(M,48),bits); S=Series(z,n0,M,K)
    t=time.time(); print('z',z.str(40,radius=False),'border residual at k=1: %.1e'%float(abs(S.first())))
    f=lambda q: float(abs(q))
    for k in range(1,K+1):
        if k>1: S.step(k)
        sup={q:max(f(u) for u in S.v[q][k-1]) for q in ('a','b','c','h')}
        con=f(S.value(k,1,'c')-2*S.value(k,1,'a')); tail=max(f(S.c[k-1][q*M+M-1]) for q in range(4))
        m=max(sup.values()); print(k,' '.join('%s %.4e'%(q,sup[q]) for q in sup),'conicity %.1e tail %.1e'%(con,tail),'m^(1/k) %.5f'%(m**(1/k)),'%.1fs'%(time.time()-t),flush=True)
