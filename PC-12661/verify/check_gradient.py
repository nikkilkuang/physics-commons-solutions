"""Check of Case D in the proof of Proposition 5.1 (gradient bound for the coupled system), including the clamped coupling.
At a critical point of w=log N+Theta(log S) the operator D(w)=k e1e1 w+e2e2 w is computed exactly from random jets (metric, beta=log b, K, lambda,
rhobar, f), using (5.3)-(5.5) and the exact chain rule for log N=P(rhobar,beta,lambda).  Then we test
  D(w) >= Th'(1+Th')(1-g Th') L2^2 + Th'(1-Th')(2(1-k)-tau^2-g Th') k L1^2 + Th' kappa C/N - C*(1+|L2|+k|L1|) - (C*/S)(L2^2+k L1^2)
with C* independent of S: the printed number min_res must stay bounded as S -> infinity."""
import numpy as np
rng=np.random.default_rng(7)
def run(g,delta,M,Srange,n=400000):
    c=1+1/g; a=(c-1)/(c+1)
    vp =lambda t: np.where(t<=0,0,np.where(t<1,t**3-t**4/2,t-.5)); vp1=lambda t: np.where(t<=0,0,np.where(t<1,3*t**2-2*t**3,1.)); vp2=lambda t: np.where((t>0)&(t<1),6*t-6*t**2,0.)
    def ct(y):
        s=np.clip((y-M)/M,0,1); return np.where(y<=M,y,M+M*(s-s**3+s**4/2)), np.where(y<=M,1.,1-3*s**2+2*s**3)
    # G by quadrature on a table
    ys=np.linspace(0,6*M,200001); gg=g*ct(ys)[0]**(g-1); Gt=np.concatenate([[0],np.cumsum((gg[1:]+gg[:-1])/2*np.diff(ys))])
    S=10**rng.uniform(*Srange,n); C=np.sqrt(1+S**2); k=c/(c+S**2); tau2=S**2/C**2
    Th1=(c-1)*S**2/(2*c+(c+1)*S**2); Th2=4*c*(c-1)*S**2/(2*c+(c+1)*S**2)**2          # Theta', Theta'' (derivatives in L=log S)
    Y=np.exp(rng.uniform(np.log(delta*1.01),np.log(5*M),n)); beta=rng.uniform(-2,1,n); b=np.exp(beta); rb=Y*b
    G=np.interp(Y,ys,Gt); c0,c1=ct(Y); Gp=g*c0**(g-1); Gpp=g*(g-1)*c0**(g-2)*c1
    lam=rng.uniform(0,1,n)*np.log(G**(1/g)/delta); lam[::3]=0
    cG=delta**(-g)*np.exp(-g*lam)*G; ok=cG>1.0001
    Ph=1+vp(cG-1); N=delta*Ph**(1/g); w0=vp1(cG-1)*cG/Ph; gs=Y*Gp/(g*G); ok&=w0>1e-3
    b1,b2,l1,l2,b11,b22,l11,l22,K11,K12,dK,Kq=rng.uniform(-1,1,(12,n)); f=rng.uniform(0,3,n); kap=10**rng.uniform(-3,0,n)
    L2=rng.normal(size=n)*10**rng.uniform(-1,3,n); L1=rng.normal(size=n)*10**rng.uniform(-1,3,n)/np.sqrt(k)
    p1,p2=-Th1*L1,-Th1*L2
    r1=rb*((p1/w0+l1)/gs+b1); r2=rb*((p2/w0+l2)/gs+b2)                              # rhobar_i from grad log N=w(g grad U-grad lambda)
    m=(1-k)*C/S; k1=L2-p2; k2=k*(L1+p1)+b1+m*K11-C/S*kap*f
    # chain rule for cG(rb,beta,lam)
    X=delta**(-g)*np.exp(-g*lam)
    cr=X*Gp/b; crr=X*Gpp/b**2; cb=-X*Gp*Y; cbb=X*(Gpp*Y**2+Gp*Y); crb=-X*(Gpp*Y+Gp)/b; cl=-g*cG; cll=g*g*cG; crl=-g*cr; cbl=-g*cb
    def dd(ri,bi,li,rii,bii,lii):
        d1=cr*ri+cb*bi+cl*li
        d2=cr*rii+cb*bii+cl*lii+crr*ri**2+cbb*bi**2+cll*li**2+2*(crb*ri*bi+crl*ri*li+cbl*bi*li)
        P1=vp1(cG-1)*d1/Ph/g; P2=(vp2(cG-1)*d1**2+vp1(cG-1)*d2)/Ph/g-g*P1**2
        return P1,P2
    comb=(tau2*L1+k2)*r1+C**2*(k1-tau2*L2)*r2                                         # (5.5): e1e1 rb + C^2 e2e2 rb
    r22=rng.uniform(-1,1,n); r11=comb-C**2*r22
    e11=lambda h11,h1,h2: h11+k1*h2
    e22=lambda h22,h1,h2: h22+k2*h1
    P1,p11=dd(r1,b1,l1,r11,e11(b11,b1,b2),e11(l11,l1,l2)); Q1,p22=dd(r2,b2,l2,r22,e22(b22,b1,b2),e22(l22,l1,l2))
    s=ok&np.isfinite(p11)&np.isfinite(p22)
    chk=np.max(np.abs(P1-p1)[s]/(1+np.abs(p1)[s]))
    dm=(2*(1-k)*k)*C/S-(1-k)/(S*C)                                                    # d m/dL
    R=Kq+k1**2+k2**2+2*k*(1-k)*L1*(L1+p1)-(b11+k1*b2)-(m*(dK+2*k1*K12)+K11*dm*L1)+kap*C/N-kap*f*L1/(S*C)
    D=(1-Th1)*k*(p11+C**2*p22)+Th1*R+Th2*(k*L1**2+L2**2)
    main=Th1*(1+Th1)*(1-g*Th1)*L2**2+Th1*(1-Th1)*(2*(1-k)-tau2-g*Th1)*k*L1**2+Th1*kap*C/N
    res=(D-main)/(1+np.abs(L2)+k*np.abs(L1)+(L2**2+k*L1**2)/S)
    return s.sum(),chk,res[s].min()
if __name__=='__main__':
    for g,dl,M in ((4,.3,2.),(8,.3,2.),(6,.5,3.)):
        for sr in ((1,2),(2,3),(3,4),(4,5)):
            n,chk,mn=run(g,dl,M,sr); print(f'gamma={g} delta={dl} M={M} S in 10^{sr}: samples={n} consistency={chk:.1e} min_res={mn:.2f}')
