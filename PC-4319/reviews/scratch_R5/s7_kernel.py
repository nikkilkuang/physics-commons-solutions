"""R5 script 7: kernel of L_S = DEin - 1/2 Lie_{div k} g on type-l tensors, by Chebyshev collocation in z=2/r in (0,1],
   unknowns (A,B,I/r,J,G) resp. (P/r,Q) = z*(polynomial in z)  (i.e. decay O(1/r), the only possibility for O(r^delta), delta in (-1,0), up to logs),
   smooth at the horizon z=1.  No gauge argument is used.  ODE systems come from the brute-force operator of s1."""
import sympy as sp, numpy as np, sys, pickle, os
from s1_brute_linear import *
zz=sp.symbols('z',positive=True)
def div2(k,g,gi):
    Gam=[[[sum(gi[c_,d]*(sp.diff(g[b,d],X[a])+sp.diff(g[a,d],X[b])-sp.diff(g[a,b],X[d])) for d in range(4))/2 for b in range(4)] for a in range(4)] for c_ in range(4)]
    w=[]
    for j in range(4):
        w.append(sum(gi[i,i]*(sp.diff(k[i,j],X[i])-sum(Gam[d][i][i]*k[d,j]+Gam[d][i][j]*k[i,d] for d in range(4))) for i in range(4)))
    Lie=sp.Matrix(4,4,lambda i,j: sp.diff(w[j],X[i])+sp.diff(w[i],X[j])-2*sum(Gam[d][i][j]*w[d] for d in range(4)))
    return Lie
def system(l,parity):
    fn='sys_%d_%s.pkl'%(l,parity)
    if os.path.exists(fn): return pickle.load(open(fn,'rb'))
    Y=harm[(l,0)] if l<4 else 35*z**4-30*z**2+3
    L_=l*(l+1); dY,H,st,Lst=sphere_ops(Y)
    if parity=='even': k=tensor(Y,A,B,I if l>=1 else 0,J,G if l>=2 else 0,0,0)
    else: k=tensor(Y,0,0,0,0,0,P,Q if l>=2 else 0)
    R,g,gi=ricci_linear(k); trR=sum(gi[i,i]*R[i,i] for i in range(4))
    T=R-trR*g/2-div2(k,g,gi)/2
    pt={th:sp.Rational(7,10)}; ev=lambda e: e.subs(pt)
    pt2={th:sp.Rational(13,10)}
    out=[]
    if parity=='even':
        out.append(sp.simplify(ev(T[0,0])/ev(f*Y))); out.append(sp.simplify(ev(T[1,1])/ev(Y/f)))
        if l>=1: out.append(sp.simplify(ev(T[1,2])/ev(dY[0])))
        tr=(T[2,2]+T[3,3]/s**2)/(2*r**2); out.append(sp.simplify(ev(tr)/ev(Y)))
        if l>=2:
            Htf=H+sp.Rational(L_,2)*Y*Om; out.append(sp.simplify(ev(T[2,2]/r**2-tr)/ev(Htf[0,0])))
        funs=[A,B]+([I] if l>=1 else [])+[J]+([G] if l>=2 else [])
    else:
        out.append(sp.simplify(ev(T[1,3])/ev(st[1])))
        if l>=2: out.append(sp.simplify(ev(T[2,3]/r**2)/ev(Lst[0,1])))
        funs=[P]+([Q] if l>=2 else [])
    # extract coefficients
    co=[]
    for e in out:
        e=sp.expand(e); row=[]
        for F in funs:
            row.append([sp.nsimplify(sp.simplify(e.coeff(sp.diff(F,r,2)))), sp.nsimplify(sp.simplify(e.coeff(sp.diff(F,r)))), sp.nsimplify(sp.simplify(sp.expand(e.subs(sp.diff(F,r,2),0).subs(sp.diff(F,r),0)).coeff(F)))])
        co.append(row)
    names=[str(F.func) for F in funs]
    pickle.dump((co,names),open(fn,'wb')); return co,names
def analyse(l,parity,Ns=(16,24,32,40)):
    co,names=system(l,parity); n=len(names)
    lam=[[[sp.lambdify(r,c_,'numpy') for c_ in cc] for cc in row] for row in co]
    res=[]
    for N in Ns:
        # nodes in (0,1): Gauss-Legendre with weights, M>N
        M=N+12; x_,w_=np.polynomial.legendre.leggauss(M); zn=(x_+1)/2; w=w_/2; rn=2/zn
        T=np.polynomial.chebyshev.Chebyshev
        Phi=np.zeros((M,N)); D1=np.zeros((M,N)); D2=np.zeros((M,N))
        for j in range(N):
            p=T.basis(j,domain=[0,1]); Phi[:,j]=p(zn); D1[:,j]=p.deriv(1)(zn) if j>0 else 0; D2[:,j]=p.deriv(2)(zn) if j>1 else 0
        # F=z p(z) * (r if I or P); derivatives wrt r: d/dr=-(z^2/2) d/dz
        z_=zn[:,None]
        u=z_*Phi; uz=Phi+z_*D1; uzz=2*D1+z_*D2
        ur=-(z_**2/2)*uz; urr=(z_**4/4)*uzz+(z_**3/2)*uz
        rr=rn[:,None]
        def F012(name):
            if name in 'IP': return rr*u, u+rr*ur, 2*ur+rr*urr
            return u,ur,urr
        Mx=np.zeros((M*n,N*n)); B0=np.zeros((M*n,N*n))
        for e in range(n):
            # row weights: component norms: tau tau, rr, trace, tf: natural; r. : /r ; multiply by r^2/z (operator scaling), horizon factor f to remove 1/f singularity
            sc=rn**2/zn*np.sqrt(w)
            if (parity=='even' and names[e]=='I') or (parity=='odd' and names[e]=='P'): sc=sc/rn*np.sqrt(1-2/rn)
            for q in range(n):
                F0,F1,F2=F012(names[q]); c2,c1,c0=[np.broadcast_to(np.asarray(g_(rn),float),rn.shape) for g_ in lam[e][q]]
                Mx[e*M:(e+1)*M,q*N:(q+1)*N]=(sc[:,None])*(c2[:,None]*F2+c1[:,None]*F1+c0[:,None]*F0)
            hs=np.sqrt(1-2/rn) if names[e] in 'IP' else np.ones_like(rn)
            B0[e*M:(e+1)*M,e*N:(e+1)*N]=np.sqrt(w)[:,None]*hs[:,None]*Phi
        # norm: L2 of coefficient functions p (weighted) -> generalized singular values
        Qm,Rm=np.linalg.qr(B0); K=Mx @ np.linalg.inv(Rm)
        sv=np.linalg.svd(K,compute_uv=False); res.append((N,sv[-3:][::-1]))
        last=(K,Rm,N,names)
    U,S_,Vt=np.linalg.svd(last[0]); vec=np.linalg.inv(last[1])@Vt[-1]
    return res,vec.reshape(len(names),last[2]),names
if __name__=='__main__':
    for l in range(0,5):
        for par in ('even','odd'):
            if par=='odd' and l==0: continue
            res,vec,names=analyse(l,par)
            print('l=%d %s'%(l,par),' '.join('N=%d: %s'%(N,np.array2string(sv,precision=2)) for N,sv in res),flush=True)
            if l==1 and par=='even':
                z0=np.array([0.2,0.5,0.8]); vals={nm:z0*np.polynomial.chebyshev.Chebyshev(vec[i],domain=[0,1])(z0) for i,nm in enumerate(names)}
                nrm=vals['A'][1]/(z0[1]**2/4)
                print('   kernel vector / T^(v): A',vals['A']/nrm/(z0**2/4),'B',vals['B']/nrm/(z0**2/2),'I/r',vals['I']/nrm/(z0**2/2),'J',vals['J']/nrm/(-z0**2/2))
