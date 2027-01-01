# Accumulating poles, M single-valued on S x S, S=C\{m_inf^2}, m_inf^2=1: tests of
#  (a) for EVERY real s0>m_inf^2 there is a zero (s0,t0) with t0 in (m_i^2,m_{i+1}^2)  (sign change +inf -> -inf)
#  (b) limits of t0 for s0->infinity (a zero function diverges there) and s0 -> m_inf^2+ (a zero function -> m_inf^2 there)
#  (c) branch points accumulating at t=m_2^2 for the scalar exchange example (failure of (A_O))
import mpmath as mp
mp.mp.dps=40
g=mp.euler
Phi=lambda s: mp.digamma(s/(s-1))+g                      # = sum_i i^-2/(s-(1-1/i))
mA=lambda i: 1-mp.mpf(1)/i
MA=lambda s,t: Phi(s)+Phi(t)                              # residues 1/i^2        (degree 0)
MB=lambda s,t: (t+1)*Phi(s)+(s+1)*Phi(t)                  # residues (t+1)/i^2    (degree 1)
mC=lambda j: 1-mp.mpf(2)**(1-j)
def MC(s,t,J=60):                                         # residue c_j (1+t)^(j-1)  (degree j-1: increases by one at each pole)
    r=mp.mpf(0)
    for j in range(1,J):
        c=mp.mpf(2)**(-j*j)
        r+=c*((1+t)**(j-1)/(s-mC(j))+(1+s)**(j-1)/(t-mC(j)))
    return r
def zeros_in(M,s0,a,b,n=400):
    # all sign changes of t -> M(s0,t) in (a,b); grid refined at both ends
    L=b-a; pts=[a+L*mp.mpf(k)/n for k in range(1,n)]
    pts+= [a+L*mp.mpf(10)**(-k/4) for k in range(12,120)]+[b-L*mp.mpf(10)**(-k/4) for k in range(12,120)]
    pts=sorted(pts); v=[mp.re(M(s0,x)) for x in pts]; out=[]
    for k in range(len(pts)-1):
        if v[k]*v[k+1]<0:
            lo,hi=pts[k],pts[k+1]; flo=v[k]
            for _ in range(110):
                mid=(lo+hi)/2; fm=mp.re(M(s0,mid))
                if fm*flo>0: lo=mid
                else: hi=mid
            out.append((lo+hi)/2)
    return out
for name,M,m in (('A: scalar exchange, d_i=0',MA,mA),('B: d_i=1',MB,mA),('C: d_i=i-1',MC,mC)):
    print(name)
    for i in (1,2,3):
        row=[]
        for s0 in (mp.mpf('1.000001'),mp.mpf('1.01'),mp.mpf('1.5'),mp.mpf(3),mp.mpf(30),mp.mpf(10)**4,mp.mpf(10)**8,mp.mpf(10)**12):
            z=zeros_in(M,s0,m(i),m(i+1)); row.append('/'.join(mp.nstr(x-m(i),6) for x in z) if z else 'NONE')
        print('  i=%d (t0-m_i^2, length of segment %s): s0=1+1e-6,1.01,1.5,3,30,1e4,1e8,1e12:'%(i,mp.nstr(m(i+1)-m(i),4)),row)
