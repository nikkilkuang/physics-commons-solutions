# Lemma 4.5: regular 1-forms on Schwarzschild with div Lie_xi g=0 and |xi|=O(r^beta), beta<1.   xi=a Y dr+b dY + p r^2 *dY
import sympy as sp, numpy as np
from numpy.polynomial import chebyshev as Ch
r=sp.Symbol('r',positive=True); x=sp.Symbol('x'); f=1-2/r; fp=sp.diff(f,r)
def Dv(l):
    LL=l*(l+1); a,b,p=[sp.Function(n)(r) for n in 'abp']
    if l==0:b=sp.Integer(0)
    D=lambda e,n=1: sp.diff(e,r,n)
    A=fp*a/2;B=2*f*D(a)+fp*a;I=a+D(b)-2*b/r;J=2*f/r*a;G=2*b/r**2;P=r**2*D(p);Q=p
    if l==1: J=J-G; G=sp.Integer(0); Q=sp.Integer(0)
    al=LL*G/r-LL*I/r**2-A*fp/f+B*fp/(2*f)+D(B)+2*B/r-2*J/r
    be=(1-LL)*G+fp*I+J+f*D(I)+2*I*f/r
    pp=((2-LL)*Q/r**2+P*fp/r**2+f*D(P)/r**2+2*P*f/r**3)
    ev=([al*r**2],[a]) if l==0 else ([al*r**2,be*r],[a,b])
    od=([pp*r**3],[p]) if l>0 else ([],[])
    return ev,od
def run(eqs,un,pw,N=40):
    ne=3*(N+1); y=np.cos(np.pi*(np.arange(ne)+.5)/ne); X=(y+1)/2; n=N+1
    T0=np.zeros((ne,n));T1=T0.copy();T2=T0.copy()
    for j in range(n):
        c=np.zeros(n);c[j]=1;T0[:,j]=Ch.chebval(y,c)
        if j>0:T1[:,j]=2*Ch.chebval(y,Ch.chebder(c))
        if j>1:T2[:,j]=4*Ch.chebval(y,Ch.chebder(c,2))
    big=[]
    for e in eqs:
        e=sp.expand(e); blk=[]
        for u,p in zip(un,pw):
            c2=e.coeff(sp.diff(u,r,2)); c1=e.coeff(sp.diff(u,r)); c0=e.subs(sp.diff(u,r,2),0).subs(sp.diff(u,r),0).coeff(u)
            w=sp.Function('w')(x); d1=lambda q:-(x**2/2)*sp.diff(q,x); s=x**(-p)*w
            ex=sp.expand(sp.simplify(c2.subs(r,2/x)*d1(d1(s))+c1.subs(r,2/x)*d1(s)+c0.subs(r,2/x)*s)*x**0)
            q2=sp.lambdify(x,sp.simplify(ex.coeff(sp.diff(w,x,2))),'numpy');q1=sp.lambdify(x,sp.simplify(ex.coeff(sp.diff(w,x))),'numpy');q0=sp.lambdify(x,sp.simplify(ex.subs(sp.diff(w,x,2),0).subs(sp.diff(w,x),0).coeff(w)),'numpy')
            ev=lambda g:np.broadcast_to(np.asarray(g(X),float),X.shape)
            blk.append(ev(q0)[:,None]*T0+ev(q1)[:,None]*T1+ev(q2)[:,None]*T2)
        big.append(np.concatenate(blk,1))
    M=np.concatenate(big,0)/np.sqrt(ne); S=np.tile(1/(1.+np.arange(n))**2,len(un))
    return np.linalg.svd(M*S[None],compute_uv=False)[-3:][::-1]
for l in range(0,7):
    (e,u),(o,uo)=Dv(l)
    # O(1) growth allowed (integer indicial roots): a=O(1), b=O(r), p r^2*(1/r)=O(1) -> p=O(1/r)
    print('l=%d even:'%l,' '.join('%.2e'%v for v in run(e,u,[0,1][:len(u)])),'  odd:',' '.join('%.2e'%v for v in run(o,uo,[-1])) if o else '-')
