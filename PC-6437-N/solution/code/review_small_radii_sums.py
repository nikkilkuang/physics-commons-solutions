# Lemma 4: dyadic sums with the extremal growth of U allowed by Lemma 2(ii); exact extremal ODE.
import numpy as np, sympy as sp
# exact extremal solution of Lemma 2(ii)
s,a,e,U1,tp=sp.symbols('s a e U1 tp',positive=True)
Usol=s**a*(U1-e*(1-s**(1-a))/(1-a))
print('ODE residual s U\' - a U - e s =',sp.simplify(s*sp.diff(Usol,s)-a*Usol-e*s), ' U(1)=',sp.simplify(Usol.subs(s,1)))
rng=np.random.default_rng(0)
worst=dict(N1=0,om=0,h=0,N2=0)
for trial in range(20000):
    n=rng.integers(2,60)                       # t_0 = 2^n t
    k=10**rng.uniform(-6,-1.5)
    Y=2**rng.uniform(0,n+5)
    # K as function of log2 scale: k up to Y, up to 2 beyond (random profile, or extremal)
    i=np.arange(0,n+1); K=np.where(2.0**i<=Y,k,2.0)
    if trial%2: K=K*rng.uniform(0,1,n+1)
    # U grows at most like exp(int K/(4pi) dlog s): extremal
    U=np.ones(n+1)
    for j in range(1,n+1): U[j]=U[j-1]*np.exp(max(K[j],K[j-1])/(4*np.pi)*np.log(2))
    eps_t0=k*U[-1]                              # eps*t_0 = k U(t_0), worst case of (b)
    epst=eps_t0*2.0**(-n)
    bound=(np.sqrt(k)+Y**-0.5)
    N1=np.sum(2.0**(-i[1:])*K[1:]*U[1:])
    N2=epst*np.log(2*2.0**n)
    K0=K[-1]; h=2.0**(-n)*(np.sqrt(k)+K0)*U[-1]
    om=np.sum(2.0**(-i[1:])*np.sqrt(K[1:])*U[1:])+epst*np.log(2*2.0**n)+2.0**(-n)*np.sqrt(k)*U[-1]
    for nm,v in (('N1',N1),('N2',N2),('h',h),('om',om)):
        worst[nm]=max(worst[nm],v/bound)
print('sup of (term)/((k^{1/2}+Y^{-1/2}) U(y,t)) :',worst)
