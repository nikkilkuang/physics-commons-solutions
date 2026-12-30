"""R5 script 15: kernel of P_S xi = div(Lie_xi g_S) on static 1-forms of type l on X_S, growth < r (a, b/r, p r polynomials in z=2/r)."""
import sympy as sp, numpy as np
from s1_brute_linear import *
a,b,p=[sp.Function(n)(r) for n in ('a','b','p')]
g=sp.diag(f,1/f,r**2,r**2*s**2); gi=g.inv()
Gam=[[[sum(gi[c_,d]*(sp.diff(g[b_,d],X[a_])+sp.diff(g[a_,d],X[b_])-sp.diff(g[a_,b_],X[d])) for d in range(4))/2 for b_ in range(4)] for a_ in range(4)] for c_ in range(4)]
def PS(xi):
    K=sp.Matrix(4,4,lambda i,j: sp.diff(xi[j],X[i])+sp.diff(xi[i],X[j])-2*sum(Gam[d][i][j]*xi[d] for d in range(4)))
    return [sum(gi[i,i]*(sp.diff(K[i,j],X[i])-sum(Gam[d][i][i]*K[d,j]+Gam[d][i][j]*K[i,d] for d in range(4))) for i in range(4)) for j in range(4)]
def system(l,par):
    Y=harm[(l,0)]; dY,H,st,Lst=sphere_ops(Y); ev=lambda e: e.subs(th,sp.Rational(7,10))
    if par=='even':
        w=PS([0,a*Y,b*dY[0] if l else 0,0]); out=[ev(w[1])/ev(Y)]+([ev(w[2])/ev(dY[0])] if l else []); funs=[a]+([b] if l else [])
    else: w=PS([0,0,0,p*r**2*st[1]]); out=[ev(w[3])/ev(st[1])]; funs=[p]
    co=[]
    for e in out:
        e=sp.expand(sp.simplify(e)); co.append([[sp.simplify(e.coeff(sp.diff(F,r,2))),sp.simplify(e.coeff(sp.diff(F,r))),sp.simplify(sp.expand(e.subs(sp.diff(F,r,2),0).subs(sp.diff(F,r),0)).coeff(F))] for F in funs])
    return co,[str(F.func) for F in funs]
for l in range(0,4):
    for par in ('even','odd'):
        if l==0 and par=='odd': continue
        co,names=system(l,par); n=len(names); lam=[[[sp.lambdify(r,q,'numpy') for q in x] for x in row] for row in co]; res=[]
        for Nn in (12,20,28):
            M=Nn+12; x_,w_=np.polynomial.legendre.leggauss(M); zn=(x_+1)/2; w=w_/2; rn=2/zn; T=np.polynomial.chebyshev.Chebyshev
            Phi=np.zeros((M,Nn)); D1=Phi.copy(); D2=Phi.copy()
            for j in range(Nn):
                q=T.basis(j,domain=[0,1]); Phi[:,j]=q(zn); D1[:,j]=q.deriv(1)(zn) if j else 0; D2[:,j]=q.deriv(2)(zn) if j>1 else 0
            z_=zn[:,None]; u=Phi; ur=-(z_**2/2)*D1; urr=(z_**4/4)*D2+(z_**3/2)*D1; rr=rn[:,None]
            K=np.zeros((M*n,Nn*n)); B0=np.zeros((M*n,Nn*n))
            for e in range(n):
                hs=np.sqrt(1-2/rn) if names[e]=='a' else np.ones(M)   # |xi| = sqrt f |a| + |b|/r
                sc=np.sqrt(w)*rn**2*(1.0 if names[e]=='a' else 1/rn)*(np.sqrt(1-2/rn) if names[e]=='a' else 1)/np.sqrt(zn)   # weight: growth r^{1/2}
                for q in range(n):
                    if names[q]=='a': F=(u,ur,urr)
                    elif names[q]=='b': F=(rr*u,u+rr*ur,2*ur+rr*urr)
                    else: F=(u/rr,ur/rr-u/rr**2,urr/rr-2*ur/rr**2+2*u/rr**3)   # p = P(z)/r, so |xi|=r|p| ~ 1
                    c2,c1,c0=[np.broadcast_to(np.asarray(h(rn),float),rn.shape) for h in lam[e][q]]
                    K[e*M:(e+1)*M,q*Nn:(q+1)*Nn]=sc[:,None]*(c2[:,None]*F[2]+c1[:,None]*F[1]+c0[:,None]*F[0])*np.sqrt(zn)[:,None]
                B0[e*M:(e+1)*M,e*Nn:(e+1)*Nn]=(np.sqrt(w)*hs)[:,None]*Phi
            _,Rm=np.linalg.qr(B0); sv=np.linalg.svd(K @ np.linalg.inv(Rm),compute_uv=False); res.append((Nn,sv[-2:][::-1]))
        print('1-forms l=%d %s'%(l,par),' '.join('N=%d %s'%(Nn,np.array2string(v,precision=3)) for Nn,v in res),flush=True)
