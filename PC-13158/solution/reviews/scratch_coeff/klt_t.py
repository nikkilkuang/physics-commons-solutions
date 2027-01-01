# A(t) with equal auxiliary shifts for the two O's (required, see notes) ; plus a second route: arbitrary shifts, corrected analytically
import klt, mpmath as mp
mp.mp.dps=70
x=mp.mpf('0.14'); r8=1/mp.sqrt(2)**3
def lim(iL,iR,e1,e2):
    klt.memo.clear(); a=klt.full(x,(1,-1,-4),2,iL,iR,(e1,e2)); klt.memo.clear(); b=klt.full(x,(1,-1,-4),2,iL,iR,(-e1,-e2)); klt.memo.clear(); return (a+b)/2
e=mp.mpf(10)**-8
print("plain, equal shifts:",mp.nstr(lim((),(),e,e),15)," (direct sum -15.690109986631)",flush=True)
for f in (24,48):
    # vary the finite-part grid of the 3F2 evaluation
    import types
    def f32(a1,a2,a3,b1,b2,N0=f):
        s=b1+b2-a1-a2-a3; Ns=[N0*2**i for i in range(9)]; t=mp.mpf(1); S=mp.mpf(0); vals=[]; n=0
        for N in Ns:
            while n<N:
                S+=t; t*=(a1+n)*(a2+n)*(a3+n)/((b1+n)*(b2+n)*(1+n)); n+=1
            vals.append(S)
        p=-s
        for k in range(len(Ns)-1):
            g=mp.mpf(2)**(p-k); vals=[(vals[i+1]-g*vals[i])/(1-g) for i in range(len(vals)-1)]
        return vals[-1]
    klt.f32=f32
    LL=r8*lim((1,2),(),e,e); LLb=r8*lim((),(1,2),e,e); LR=r8*lim((1,),(2,),e,e); LRb=r8*lim((2,),(1,),e,e)
    print("N0",f,"t: LL",mp.nstr(LL,16),mp.nstr(LLb,16)," LR",mp.nstr(LR,16),mp.nstr(LRb,16))
    print("   A(t) row",mp.nstr(2*(LL+LR),14)," diag",mp.nstr(2*(LR-LL),14),flush=True)
    klt.memo.clear()
    pLL=r8/2*klt.full(x,(1,1,-4),1,(1,2),()); pLR=r8/2*klt.full(x,(1,1,-4),1,(1,),(2,))
    print("   A(p) row",mp.nstr(2*(pLL+pLR),14)," diag",mp.nstr(2*(pLR-pLL),14),flush=True)
