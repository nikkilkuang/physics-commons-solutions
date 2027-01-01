"""6.5(ii): Coon amplitude.  (1) residue formula const*sigma^{-i} prod_{n<i}(sigma q^i-q^n), constant q^i/(prod_{n<i}(q^i-q^n) prod_{m>=1}(1-q^m));
(2) winding number -i on a small circle; (3) zeros and derivative; (4) with exp(log sigma log tau/log q) polynomial residues, multivalued;
(5) a SINGLE-VALUED symmetric holomorphic factor F on (C\\{0})^2 -- with zeros -- with F(sigma,q^i)=sigma^i for all i:
    F = sum_i [sigma^i l_i(tau)+tau^i l_i(sigma)] - sum_{i,j} q^{ij} l_i(tau) l_j(sigma),  l_i(x)=E(x)/(E'(q^i)(x-q^i)), E(x)=prod_{n>=0}(1-q^n/x)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp, random
mp.mp.dps=30; random.seed(7)
q=mp.mpf('0.5'); NN=110
def P(s,t): return mp.fprod((s*t-q**n)/((s-q**n)*(t-q**n)) for n in range(NN))
qp=mp.fprod(1-q**m for m in range(1,NN))
def res(i,s): return q**i/(mp.fprod(q**i-q**n for n in range(i))*qp)*s**(-i)*mp.fprod(s*q**i-q**n for n in range(i))
w=0
for i in range(0,6):
    s=mp.mpc(random.uniform(-2,2),random.uniform(0.2,1)); K=48; rad=q**i*mp.mpf('0.15')
    I=sum(P(s,q**i+rad*mp.expjpi(mp.mpf(2*k)/K))*rad*mp.expjpi(mp.mpf(2*k)/K) for k in range(K))/K
    w=max(w,abs(I/res(i,s)-1))
print("(1) residue at tau=q^i versus formula, i=0..5: max rel. error",mp.nstr(w,3))
def wind(f,r,K=400):
    v=[f(r*mp.expjpi(mp.mpf(2*k)/K)) for k in range(K+1)]; return mp.nstr(sum(mp.arg(v[k+1]/v[k]) for k in range(K))/(2*mp.pi),6)
print("(2) winding numbers of the residue around sigma=0, i=0..5:",[wind(lambda s:res(i,s),mp.mpf('0.1')) for i in range(6)])
t=mp.mpc('0.7','0.2'); n=3; f=q**n/t; e=mp.mpf(10)**-15
print("(3) P(q^n/tau,tau)=",mp.nstr(abs(P(f,t)),3)," d(sigma)/d(tau)=",mp.nstr((q**n/(t+e)-q**n/(t-e))/(2*e),8)," -q^n/tau^2=",mp.nstr(-q**n/t**2,8))
X=lambda s,t,k=0: mp.exp((mp.log(s)+2j*mp.pi*k)*mp.log(t)/mp.log(q))
s=mp.mpc('0.4','0.9')
print("(4) exp(log s log t/log q) at tau=q^i divided by sigma^i:",[mp.nstr(X(s,q**i)/s**i,5) for i in range(4)]," ; after one turn of sigma around 0 at tau=0.3+0.2i the factor changes by",mp.nstr(X(s,mp.mpc('0.3','0.2'),1)/X(s,mp.mpc('0.3','0.2')),5))
E=lambda x: mp.fprod(1-q**n/x for n in range(NN))
I0=16
Ep=[mp.fprod(1-q**(n-i) for n in range(NN) if n!=i)/q**i for i in range(I0)]      # E'(q^i)
def l(i,x):
    if abs(x-q**i)<mp.mpf(10)**-25: return mp.mpf(1)
    return E(x)/(Ep[i]*(x-q**i))
def lv(x):
    for i in range(I0):
        if abs(x-q**i)<mp.mpf(10)**-25: return [mp.mpf(1) if j==i else mp.mpf(0) for j in range(I0)]
    e=E(x); return [e/(Ep[i]*(x-q**i)) for i in range(I0)]
def F(s,t):
    a=lv(s); b=lv(t)
    return mp.fsum(s**i*b[i]+t**i*a[i] for i in range(I0))-mp.fsum(q**(i*j)*b[i]*a[j] for i in range(I0) for j in range(I0))
print("(5) size of l_i at x=0.05: ",[mp.nstr(abs(l(i,mp.mpf('0.05'))),2) for i in (0,3,6,9,12,15)],"(superexponential decay in i: the series converge on (C minus 0)^2)")
for s in (mp.mpc('0.4','0.9'),mp.mpc('-1.3','0.2'),mp.mpc('0.11','-0.07')):
    print("    F(sigma,q^i)/sigma^i-1, i=0..6, sigma=%s: %s"%(mp.nstr(s,4),[mp.nstr(abs(F(s,q**i)/s**i-1),2) for i in range(7)]))
s,t=mp.mpc('0.4','0.9'),mp.mpc('-0.5','0.3')
print("    symmetric:",mp.nstr(abs(F(s,t)-F(t,s)),3)," real on real points:",mp.nstr(F(mp.mpf('0.3'),mp.mpf('-0.8')),8))
# residue of F*P at tau=q^i : polynomial of degree i in sigma: fit on i+1 points, test on others; sign for sigma<1/q
for i in (1,2,3,4):
    def rr(s):
        K=24; rad=q**i*mp.mpf('0.1')
        return sum(F(s,q**i+rad*mp.expjpi(mp.mpf(2*k)/K))*P(s,q**i+rad*mp.expjpi(mp.mpf(2*k)/K))*rad*mp.expjpi(mp.mpf(2*k)/K) for k in range(K))/K
    xs=[mp.mpf('-0.9')+mp.mpf('0.37')*k+mp.mpf('0.011') for k in range(i+1)]; ys=[rr(x) for x in xs]
    def lag(x): return mp.fsum(ys[a]*mp.fprod((x-xs[b])/(xs[a]-xs[b]) for b in range(i+1) if b!=a) for a in range(i+1))
    tst=[mp.mpc('0.7','0.8'),mp.mpc('-2.1','0.3')]
    print("    i=%d: residue of F*P at tau=q^i is a polynomial of degree i in sigma (test at 2 other points): %s; equals sigma^i*res_i: %s; values at sigma=.9,.3,0.01,-1,-5: %s"%(i,mp.nstr(max(abs(lag(x)/rr(x)-1) for x in tst),2),mp.nstr(abs(rr(tst[0])/(tst[0]**i*res(i,tst[0]))-1),2),[mp.nstr(mp.re(rr(mp.mpf(x))),4) for x in ('0.9','0.3','0.01','-1','-5')]))
# F must have zeros: winding number of F(.,tau) on a small/large circle changes between tau=q^1 and q^2
print("    winding numbers of F(.,q^i) on |sigma|=0.5, i=0..4:",[wind(lambda s:F(s,q**i),mp.mpf('0.5'),80) for i in range(5)]," -> F has zeros")
