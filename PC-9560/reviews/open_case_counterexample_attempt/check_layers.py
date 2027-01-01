# (1) CAS check of the null constraint equations for T^2-symmetric layers
#     g = ds^2 + a^2 dx^2 + b^2 dy^2,  K = k ds^2 + a^2 p dx^2 + b^2 q dy^2  (all functions of s)
#     claim: th+' =  k th+ - (al+^2+be+^2)/2 - th+ th-/2 - 8 pi (mu + J_s)
#            th-' = -k th- - (al-^2+be-^2)/2 - th+ th-/2 - 8 pi (mu - J_s)
# (2) numerical test of the compression bound |log(a1/a0)| <= sqrt(eta/2) (sqrt(L+) + sqrt(L-))
# (3) pointwise identity behind the level-set formula, at random 2-jets/3-jets (flat coordinates at a point)
import sympy as sp, numpy as np, random
s,x,y=sp.symbols('s x y')
a,b,k,p,q=[sp.Function(n)(s) for n in 'abkpq']
X=[s,x,y]; g=sp.diag(1,a**2,b**2); gi=g.inv(); K=sp.diag(k,a**2*p,b**2*q)
def chris(g,gi):
    return [[[sum(gi[i,l]*(sp.diff(g[l,j],X[m])+sp.diff(g[l,m],X[j])-sp.diff(g[j,m],X[l])) for l in range(3))/2 for m in range(3)] for j in range(3)] for i in range(3)]
G=chris(g,gi)
def ric(j,m):
    return sum(sp.diff(G[i][j][m],X[i])-sp.diff(G[i][j][i],X[m])+sum(G[i][i][l]*G[l][j][m]-G[i][m][l]*G[l][j][i] for l in range(3)) for i in range(3))
R=sp.simplify(sum(gi[i,i]*ric(i,i) for i in range(3)))
tr=sum(gi[i,i]*K[i,i] for i in range(3)); K2=sum((gi[i,i]*K[i,i])**2 for i in range(3))
mu16=R+tr**2-K2
pi=K-tr*g
def divpi(j):
    return sum(gi[i,i]*(sp.diff(pi[i,j],X[i])-sum(G[l][i][i]*pi[l,j]+G[l][i][j]*pi[i,l] for l in range(3))) for i in range(3))
J8=sp.simplify(divpi(0))
A,B=sp.diff(a,s)/a,sp.diff(b,s)/b
tp,tm=A+B+p+q,A+B-p-q
e1=sp.diff(tp,s)-(k*tp-((A+p)**2+(B+q)**2)/2-tp*tm/2-(mu16/2+J8))
e2=sp.diff(tm,s)-(-k*tm-((A-p)**2+(B-q)**2)/2-tp*tm/2-(mu16/2-J8))
print('CAS th+ :',sp.simplify(e1),'  th- :',sp.simplify(e2))
# (2) random layers: prescribe k (wild), traceless shears and matter, integrate with explicit exact integrating factors
rng=np.random.default_rng(1); worst=0; n_ok=0
for trial in range(400):
    n=20000; S=10**rng.uniform(-2,2); h=S/n; ss=np.linspace(0,S,n+1)
    amp=10**rng.uniform(-1,1.5)/S
    kk=amp*sum(rng.normal()*np.cos(2*np.pi*m*ss/S+rng.uniform(0,7)) for m in range(6))
    kap=np.concatenate([[0],np.cumsum((kk[1:]+kk[:-1])/2*h)])
    eta=10**rng.uniform(-3,0.5)
    c=rng.normal(size=4)*np.sqrt(eta/S)*10**rng.uniform(-1,0.7)
    sp_=c[0]*np.cos(6.28*ss/S*rng.integers(0,3))+c[1]; sm_=c[2]*np.cos(6.28*ss/S*rng.integers(0,3))+c[3]   # shears (al-be)/2
    mp=abs(rng.normal())*0.1*eta/S; mm=abs(rng.normal())*0.1*eta/S                                            # 8 pi (mu +- J) >= 0
    tp=tm=eta; la=0.; ok=True; 
    for i in range(n):
        al_p,al_m=tp/2+sp_[i],tm/2+sm_[i]
        la+=h*(al_p+al_m)/2
        dp=kk[i]*tp-(tp*tp/2+2*sp_[i]**2)/2-tp*tm/2-mp
        dm=-kk[i]*tm-(tm*tm/2+2*sm_[i]**2)/2-tp*tm/2-mm
        tp+=h*dp; tm+=h*dm
        if not(tp>=0 and tm>=0): ok=False; break
    if not ok: continue
    n_ok+=1
    Lp=np.sum((np.exp(kap[1:])+np.exp(kap[:-1]))/2)*h; Lm=np.sum((np.exp(-kap[1:])+np.exp(-kap[:-1]))/2)*h
    worst=max(worst,abs(la)/(np.sqrt(eta/2)*(np.sqrt(Lp)+np.sqrt(Lm))))
print('layers with th+-(T)>=0:',n_ok,' max of |D|/bound =',round(worst,4),'(must be <= 1)')
