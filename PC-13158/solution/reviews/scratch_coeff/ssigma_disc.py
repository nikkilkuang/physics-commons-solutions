# second-order S_sigma in the disc representation (O at t=0, O at t1): strict test of the representation with chi insertions
from disc import *
mp.mp.dps=40
x=mp.mpf('0.14')
def lab(sL,sR,J):
    """partial sums up to t1-power J (even/odd powers together)"""
    tot=[mp.mpf(0)]*len(J)
    for s1 in (1,-1):
        for cl,sg in (((0,1,0),1),((0,1,2),-1)):
            C=Chiral(x,[s1,0,1],cl); e=x*s1 if cl[0]==cl[2] else mp.mpf(0)
            PL,PR=C.corr(sL),C.corr(sR); N=max(J)+1
            def arr(P):
                a=[mp.mpf(0)]*(N+12)
                for (p,q_,m),v in P.items():
                    assert q_==0 and m==0
                    a[p+8]+=v
                for i in range(2,len(a)): a[i]+=a[i-2]      # 1/(1-t^2)
                return a
            A,B=arr(PL),arr(PR); s=mp.mpf(0); k=0
            for i in range(len(A)):
                d=e+i-8+1; v=A[i]*B[i]
                if v!=0: s+=v/d
                if k<len(J) and i-8==J[k]: tot[k]+=4*sg*s; k+=1
    return tot
J=[63*2**i+(2**i-1) for i in range(7)]   # J+1 = 64*2^i
def rich(v):
    p=1; v=list(v)
    while len(v)>1: v=[(2**p*v[i+1]-v[i])/(2**p-1) for i in range(len(v)-1)]; p+=1
    return v[0]
LL=mp.mpf(4)**(-2*x)*rich(lab((0,2),(),J)); LR=mp.mpf(4)**(-2*x)*rich(lab((0,),(2,),J))
row,diag=2*(LL+LR),2*(LR-LL)
print("S_sigma row",mp.nstr(row,12),"diag",mp.nstr(diag,12))
S0r,S0d=mp.mpf('0.0272937958465'),mp.mpf('-0.0170194254633')
print("S_sigma-S_0 row",mp.nstr(row-S0r,10),"(table -0.0442602)  diag",mp.nstr(diag-S0d,10),"(table 0.0319963)")
