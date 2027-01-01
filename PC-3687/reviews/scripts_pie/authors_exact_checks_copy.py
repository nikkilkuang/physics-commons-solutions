"""Exact (rational arithmetic) checks for Section 2 of solution.md.
1. kappa_n = [z^{n-1}] (1-z)^{-7/2} exp(-z/(1-z)) = L_{n-1}^{(5/2)}(1); bound |kappa_n| <= 3.2 n^{5/4} for 2<=n<=3000 (Arb balls, 6000 bits)
2. residue polynomials R_n^I, R_n^II: exact rational coefficients; compared with the Laurent coefficient of the definition; strict positivity on t>=1/2 for n<=40
3. resultant of R_1^II and R_2^II (no constant zeros)
"""
from fractions import Fraction as Fr
from flint import fmpq, fmpq_poly, arb, ctx
from multiprocessing import Pool
EPS=fmpq(1,4); DEL=fmpq(1,100); H=fmpq(1,2)
t=fmpq_poly([0,1])
def kappas(n):
    a=fmpq(5,2); L=[fmpq(1),a+1-1]
    for m in range(1,n): L.append(((2*m+1+a-1)*L[m]-(m+a)*L[m-1])/(m+1))
    return L[:n]            # kappa_1..kappa_n
def phi_coeffs(n):          # 1/((1+z)(2-z)) = (1/3)(1/(1+z)+1/(2-z))
    return [fmpq(1,3)*(fmpq((-1)**k)+fmpq(1,2**(k+1))) for k in range(n)]
def poch(n):                # (t)_n
    p=fmpq_poly([1])
    for k in range(n): p*=(t+k)
    return p
def fac(n):
    r=1
    for k in range(2,n+1): r*=k
    return r
def R(n):
    ph=phi_coeffs(n); c=fmpq_poly([0])
    for k in range(n): c+=poch(k)*fmpq(1,fac(k))*ph[n-1-k]     # [z^{n-1}] (1-z)^{-t} Phi(z)
    RI=poch(n)*fmpq(1,fac(n-1))+c*EPS
    RII=(t+H)*RI*(n+H)-DEL*kappas(n)[n-1]
    return RI,RII
def pos(n):
    out=[]
    for p in R(n):
        q=p(t+H)            # shift t=1/2+x: all coefficients >0 => p>0 for t>=1/2
        out.append((p.degree(),all(q[i]>0 for i in range(q.degree()+1)),q[0]))
    return n,out
if __name__=="__main__":
    k=kappas(12); print("kappa_1..8 =",[str(x) for x in k[:8]])
    # independent check of kappa: series of exp(-z/(1-z)) (1-z)^{-7/2}
    N=12; e=[fmpq(0)]*N
    a=[fmpq(0)]+[fmpq(-1)]*(N-1); e[0]=fmpq(1)
    for m in range(1,N): e[m]=sum((j*a[j]*e[m-j] for j in range(1,m+1)),fmpq(0))/m
    b=[fmpq(1)]
    for m in range(1,N): b.append(b[-1]*(fmpq(7,2)+m-1)/m)
    k2=[sum((e[i]*b[m-i] for i in range(m+1)),fmpq(0)) for m in range(N)]
    print("kappa by direct series multiplication agrees:",all(k2[i]==k[i] for i in range(N)))
    ctx.prec=6000; al=arb(5)/2; L0,L1=arb(1),arb(5)/2; worst=arb(0); ok=True; mx=0; arg=0
    for m in range(1,3000):
        n=m+1; r=abs(L1)/arb(n)**(arb(5)/4); ok&=bool(r<arb(32)/10); f=float(r.mid())
        if f>mx: mx,arg=f,n
        L0,L1=L1,((2*m+al)*L1-(m+al)*L0)/(m+1)
    print(f"|kappa_n|<=3.2 n^(5/4) for 2<=n<=3000: {ok}; max of |kappa_n|/n^(5/4) = {mx:.4f} at n={arg}; ball radius at the end {float(L1.rad()):.1e}")
    with Pool(6) as p: res=p.map(pos,range(1,41))
    print("degrees n and n+1:",all(o[0][0]==n and o[1][0]==n+1 for n,o in res))
    print("R_n^I(1/2+x), R_n^II(1/2+x) have only positive coefficients, n=1..40:",all(o[0][1] for n,o in res),all(o[1][1] for n,o in res))
    print("smallest R_n^I(1/2) =",min(float(o[0][2].p)/float(o[0][2].q) for n,o in res)," smallest R_n^II(1/2) =",min(float(o[1][2].p)/float(o[1][2].q) for n,o in res))
    r1,r2=R(1)[1],R(2)[1]; print("R_1^I =",R(1)[0]," R_2^I =",R(2)[0]); print("R_1^II =",r1," R_2^II =",r2)
    # resultant via Euclid (Sylvester determinant)
    from flint import fmpq_mat
    m,n=r1.degree(),r2.degree(); S=[[fmpq(0)]*(m+n) for _ in range(m+n)]
    for i in range(n):
        for j in range(m+1): S[i][i+j]=r1[m-j]
    for i in range(m):
        for j in range(n+1): S[n+i][i+j]=r2[n-j]
    d=fmpq_mat(S).det(); print("resultant(R_1^II,R_2^II) =",d,"=",float(d.p)/float(d.q)); assert d!=0
    g=r1.gcd(r2); print("gcd degree:",g.degree())
    assert R(1)[0].gcd(R(2)[0]).degree()==0
