"""Theorem A, part 3: deformation of the extremal Kerr-(A)dS horizon ITSELF (non-zero first-order trace) at a resonance z=z_{l,n0}.
Exponents n=k=1,2,3,...  Seed k=1: the first-order Kerr-(A)dS coefficients in conformal gauge, closed form
   a1=-2eta/3, b1=4/(1+z)-2/B+4eta/3, c1=4/B-4/(1+z)-4eta/3, h1=-4w^3 x(1-x^2)/((3+z)B(1+q x^2)).
Every further order is the unique solution of the recursion except k=n0, where eps*(resonant mode) is added.
Checks: (1) the seed solves the n=1 linear system; (2) with eps=0 the series reproduces Kerr-(A)dS (a = 1/2 log(Delta_r/(E e^{2s})));
(3) with eps!=0 the summed metric has 4D Ricci residual -> 0; (4) the growth m^(1/k) of the coefficients.   usage: kerr_deformation.py key M K bits eps"""
import sys, time
from conformal_series import *
from check_metric import residual
class KSeries(Series):
    def seed(S):
        z,d,mu,M=S.z,S.d,S.mu,S.M; w=z.sqrt(); A=arb_mat(M,M); R=arb_mat(M,4)
        for i,f in enumerate(S.F):
            x,B=f['x'],f['B']
            for j in range(M): A[i,j]=S.even[i][j][0]
            R[i,0]=-2*mu/3; R[i,1]=4/(1+z)-2/B+4*mu/3; R[i,2]=4/B-4/(1+z)-4*mu/3
        X=A.solve(R); Ao=arb_mat(M,M); Ro=arb_mat(M,1)
        for i,f in enumerate(S.F):
            x,B=f['x'],f['B']
            for j in range(M): Ao[i,j]=S.odd[i][j][0]
            Ro[i,0]=-4*w**3*x*(1-x*x)/((3+z)*B*(1+d*x*x))
        Xo=Ao.solve(Ro); s=arb_mat(4*M,1)
        for j in range(M): s[j,0]=X[j,0]; s[M+j,0]=X[j,1]; s[2*M+j,0]=X[j,2]; s[3*M+j,0]=Xo[j,0]
        res=S.matrix(arb(1))*s; S.push(s); return max(float(abs(mid(res[i,0]))) for i in range(4*M))
    def resonant(S,k,eps):
        """bordered solve: matrix(k) u + tau*g = source, l.u = eps ; returns tau (must be ~0: Fredholm condition)"""
        M=S.M; L=4*M; A=S.matrix(arb(k)); N=S.source(k); G=arb_mat(L+1,L+1); r=arb_mat(L+1,1)
        for i in range(L):
            for j in range(L): G[i,j]=mid(A[i,j])
            G[i,L]=arb((i*7919+13)%101)/101; r[i,0]=N[i,0]
        for j in range(M): G[L,M+j]=1
        r[L,0]=eps; s=G.solve(r); S.push(s); return float(abs(s[L,0]))
def kds_a(S,K):
    """coefficients of a=1/2 log(Delta_r/(E e^{2s})) in powers of T=e^s, by series arithmetic (rho=rhat-1)"""
    z,lam,E=S.z,S.lam,S.E; e1=-4*lam/(3*E); e2=-lam/(3*E)              # Delta_r=E rho^2(1+e1 rho+e2 rho^2)
    N=K+2; mul=lambda p,q:[sum((p[i]*q[m-i] for i in range(m+1)),arb(0)) for m in range(N)]
    u=[arb(1),e1,e2]+[arb(0)]*(N-3); q=[arb(1)]+[arb(0)]*(N-1)           # q=(1+e1 rho+e2 rho^2)^(-1/2) : 2 u q' = -u' q
    up=[(i+1)*u[i+1] for i in range(N-1)]+[arb(0)]
    for m in range(1,N): q[m]=-(sum((up[i]*q[m-1-i] for i in range(m)),arb(0))+2*sum((u[i]*(m-i)*q[m-i] for i in range(1,m)),arb(0)))/(2*m)
    lg=[arb(0)]+[q[m]/m for m in range(1,N)]                              # s=log rho + sum q_m rho^m/m
    ex=[arb(1)]+[arb(0)]*(N-1)
    for m in range(1,N): ex[m]=sum((i*lg[i]*ex[m-i] for i in range(1,m+1)),arb(0))/m      # T=rho*ex(rho)
    lu=[arb(0)]*N                                                         # log u
    for m in range(1,N): lu[m]=(up[m-1]-sum((i*lu[i]*u[m-i] for i in range(1,m)),arb(0)))/m
    a=[lu[m]/2-lg[m] for m in range(N)]                                   # a as series in rho
    out=[]; T=[arb(0)]+ex[:-1]; P=[T]                                     # triangular inversion: a(rho)=sum c_k T^k
    for k in range(2,K+1): P.append(mul(P[-1],T))
    r=a[:]
    for k in range(1,K+1): c=r[k]/P[k-1][k]; out.append(c); r=[r[i]-c*P[k-1][i] for i in range(N)]
    return out
if __name__=='__main__':
    key,M,K,bits=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); eps=arb(sys.argv[5]); z0,l,n0=RES[key]; ctx.prec=bits; t=time.time()
    z=find_resonance(arb(z0),l,n0,max(M,48),bits)
    for e in (arb(0),eps):
        S=KSeries(z,1,M,K); r1=S.seed(); taus=[]
        for k in range(2,K+1):
            if k==n0:
                if float(e)==0:                                          # choose eps so that a_{n0} is the Kerr value: a-component at x=1
                    ka=kds_a(S,K)[k-1]; T0=S.resonant(k,arb(0)); a0=S.value(k,1,'a'); S0=(S.c.pop(),[S.v[q].pop() for q in S.v],S.ek.pop(),S.ep.pop()); T1=S.resonant(k,arb(1)); a1=S.value(k,1,'a'); S.c.pop(); [S.v[q].pop() for q in S.v]; S.ek.pop(); S.ep.pop()
                    eK=(ka-a0)/(a1-a0); taus.append(S.resonant(k,mid(eK)))
                else: taus.append(S.resonant(k,mid(eK+e)))
            else: S.step(k)
        print('z_{%s} eps=%s: seed residual at n=1 %.1e ; Fredholm border at k=n0: %s  (%.0fs)'%(key,e.str(3,radius=False),r1,' '.join('%.1e'%q for q in taus),time.time()-t),flush=True)
        ka=kds_a(S,K); dv=[max(float(abs(S.value(k,x,'a')-ka[k-1])) for x in ('0','0.5','1')) for k in range(1,K+1)]
        print('   max_x|a_k-a_k^Kerr| k=1..%d:'%K,' '.join('%.0e'%q for q in dv))
        m=[max(float(abs(u)) for q in 'abch' for u in S.v[q][k-1]) for k in range(1,K+1)]; print('   m^(1/k):',' '.join('%.3f'%(q**(1/k)) for k,q in enumerate(m,1)))
        for tt in ('0.05','0.15','-0.05'):
            for x in ('0.0','0.6'): print('   T=r=%s x=%s 4D residual'%(tt,x),' '.join('K=%d: %.1e'%(q,residual(S,q,arb(tt),x)) for q in (1,2,4,8,K)),flush=True)
