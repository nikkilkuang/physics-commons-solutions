"""Build the numerator and norm using only covariant first derivatives of H."""
import sympy as S

x = S.Symbol('x',real=True,positive=True)

def density(k, coeffs, phi_poly=0, mode=2):
    k=S.sympify(k); P=x*phi_poly
    p=k*(1-x)+x/k
    B=p**2/4; e=S.sqrt(3)/4
    G=[p**2/(4*x*(1-x)),k**3*x/p,(1-x)/(k**3*p)]
    I=[1/g for g in G]
    z0=S.Integer(0)
    H=S.zeros(3)
    a,b,c=coeffs
    H[0,0]=a/(4*x)+b/2+c*x
    H[0,1]=H[1,0]=S.I*(a+b*x)/2
    H[1,1]=-a*x
    tr=S.factor(sum(H[i,i]*I[i] for i in range(3)))
    for i in range(3):
        H[i,i]=S.factor(H[i,i]-tr*G[i]/3)
    def grad(j,y):
        if j==0: return S.diff(y,x)
        if j==1: return mode*S.I*y
        return z0
    gamma=S.MutableDenseNDimArray.zeros(3,3,3)
    for l in range(3):
        for i in range(3):
            for j in range(3):
                gamma[l,i,j]=S.factor(I[l]/2*(
                    (S.diff(G[l],x) if i==0 and j==l else 0)
                    +(S.diff(G[l],x) if j==0 and i==l else 0)
                    -(S.diff(G[i],x) if l==0 and i==j else 0)))
    deriv=S.MutableDenseNDimArray.zeros(3,3,3)
    for t in range(3):
        for i in range(3):
            for j in range(3):
                deriv[t,i,j]=S.factor(grad(t,H[i,j])-sum(
                    gamma[l,t,i]*H[l,j]+gamma[l,t,j]*H[i,l] for l in range(3)))
    div=[S.factor(sum(I[t]*deriv[t,t,i] for t in range(3))) for i in range(3)]
    X=[S.factor(B/(4*e)*I[i]*(div[i]-grad(i,P))) for i in range(3)]
    db=S.factor(sum(grad(i,X[i]) for i in range(3)))
    normH=S.factor(sum(I[i]*I[j]*S.conjugate(H[i,j])*H[i,j] for i in range(3) for j in range(3)))
    kin=S.factor(normH/2+4*sum(G[i]*X[i]*S.conjugate(X[i]) for i in range(3)))
    weightedL=0
    for t in range(3):
        for i in range(3):
            for j in range(3):
                weightedL+=I[t]*I[i]*I[j]*S.conjugate(deriv[t,i,j])*(deriv[t,i,j]/2-deriv[i,t,j])
    gradP=sum(I[i]*S.conjugate(grad(i,P))*grad(i,P) for i in range(3))
    numerator=S.factor(B*(weightedL-2*e**2/(3*B**2)*normH+gradP+4*db*S.conjugate(db)))
    return numerator,kin


def integrate_rational(f,k):
    # Transform to p to make the only denominator a monomial, then integrate term by term.
    p=S.Symbol('p',positive=True)
    slope=k-1/k
    fp=S.cancel(f.subs(x,(k-p)/slope)/slope)
    den=S.denom(fp)
    dpoly=S.Poly(den,p)
    assert len(dpoly.terms())==1,den
    ((d,),den0),=dpoly.terms()
    result=0
    for (m,),coef in S.Poly(S.numer(fp),p).terms():
        power=m-d
        moment=(2*S.log(k) if power==-1 else (k**(power+1)-k**(-power-1))/(power+1))
        result+=coef*moment/den0
    return S.factor(result)

if __name__=='__main__':
    k=S.Integer(2)
    N,K=density(k,[S.Integer(1),S.Integer(-1),S.Rational(1,4)])
    N,K=[integrate_rational(v,k) for v in (N,K)]
    ln2 = S.log(2)
    assert S.expand(N-(77515739853-189687070720*ln2)/1083553873920) == 0
    assert S.expand(K-(-2209994571+5183252480*ln2)/33861058560) == 0
    bf = S.factor(N+K/4)
    assert S.expand(bf-(3989052219-9881403392*ln2)/72236924928) == 0
    assert bf.subs(ln2,S.Rational(1,2)) < 0
    print('N',N,'K',K)
    print('N/K',S.N(N/K,24),'N+K/4',S.factor(N+K/4))
