# 6.3(ii), accumulating poles: test on the Coon amplitude.  sigma = 1-(s-m2)(1-q), poles sigma=q^n, m_inf^2 = m2+1/(1-q)
import mpmath as mp, cmath
mp.mp.dps=40
q=mp.mpf('0.5'); m2=mp.mpf(0); minf=m2+1/(1-q)
sig=lambda s: 1-(s-m2)*(1-q)
pole=lambda n: m2+(1-q**n)/(1-q)          # n=0,1,2,..  (these are m_{n+1}^2)
f=lambda n,t: minf+q**n/((1-q)**2*(t-minf))   # zeros sigma*tau=q^n
print('zeros move as a train: f_n(m_i^2)=m_{n-i}^2 :',all(abs(f(n,pole(i))-pole(n-i))<1e-30 for i in range(4) for n in range(i,9)))
Nn=lambda s,t,K=140: mp.fprod(1-q**n/(sig(s)*sig(t)) for n in range(K))     # numerator, holomorphic on S x S
d=lambda s,K=140: mp.fprod(1-q**n/sig(s) for n in range(K))
# (C_O) with A=1: N = prod (s-f_n(t)) * 1/(s-m_inf^2)
s,t=mp.mpc('0.3','0.7'),mp.mpc('0.9','-0.2')
print('(C_O) with A_n=1, B_n=1/(s-minf):',abs(mp.fprod((s-f(n,t))/(s-minf) for n in range(140))/Nn(s,t)-1)<1e-30)
# enhanced crossing symmetry in the two normalisations at (m_j^2,m_i^2)
s,t=pole(1),pole(2)
for K in (5,10,20,40):
    r1=mp.fprod(((t-minf)/(s-minf)) for n in range(K))              # prod B_n(s,t)/B_n(t,s), A_n=1
    r2=mp.fprod((1/((s-minf)*(t-minf)))/(1/((t-minf)*(s-minf))) for n in range(K))   # A_n=t-minf  [GJ (6.15)]
    # directly from the zeros (generic nearby point, because of 0/0 on the poles)
    s1,t1=s+mp.mpf('1e-6'),t+mp.mpf('2e-6')
    r3=mp.fprod((t1-f(n,s1))/(s1-f(n,t1)) for n in range(K))
    print('K=%d: prod_{n<K} B_n(s,t)/B_n(t,s): A_n=1: %s (from zeros: %s);  A_n=t-m_inf^2: %s'%(K,mp.nstr(r1,6),mp.nstr(r3,6),mp.nstr(r2,6)))
# residues: with and without the prefactor exp(log sigma log tau/log q)
pref=lambda s,t: mp.exp(mp.log(sig(s))*mp.log(sig(t))/mp.log(q))
def wind(fun,c,r,n=400):
    tot=0; z=fun(c+r); 
    for k in range(1,n+1):
        z2=fun(c+r*mp.expjpi(mp.mpf(2*k)/n)); tot+=mp.arg(z2/z); z=z2
    return tot/(2*mp.pi)
for i in range(0,4):
    R0=lambda s: Nn(s,pole(i))/d(s)              # ~ residue at t=pole(i) without prefactor
    r=mp.mpf('0.03')
    w0=wind(R0,minf,r)
    # with the prefactor sigma^i the residue is a polynomial in s of degree i
    R1=lambda s: R0(s)*sig(s)**i
    pts=[mp.mpf(j)/7+mp.mpf('0.013') for j in range(i+2)]
    dd=[R1(x) for x in pts]
    for lev in range(1,i+2): dd=[(dd[j+1]-dd[j])/(pts[j+lev]-pts[j]) for j in range(len(dd)-1)]
    print('i=%d: winding of N(.,m_i^2)/d around m_inf^2 = %s ; with prefactor: divided difference of order i+1 = %s (polynomial of degree i)'%(i,mp.nstr(w0,5),mp.nstr(dd[0],3)))
# prefactor is multivalued around s=m_inf^2 for generic t
t=mp.mpc('0.9','0.1')
print('monodromy of the prefactor for one turn of s around m_inf^2 at t=0.9+0.1i:',mp.nstr(mp.exp(2j*mp.pi*mp.log(sig(t))/mp.log(q)),8))
