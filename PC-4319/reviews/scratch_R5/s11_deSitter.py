"""R5 script 11: kernel of L_0 = DEin + 3 - 1/2 Lie_{div k} g at de Sitter, static tensors of type l about x=0, metric f dtau^2+dr^2/f+r^2 Omega, f=1-r^2.
Collocation with polynomials in r on [0,1] for (A,B,I/r,J,G) resp. (P/r,Q): contains every bounded smooth solution.  Also (4.1) and its trace at a random point."""
import sympy as sp, numpy as np, pickle, os
import s1_brute_linear as S1
tau,r,th,ph=S1.tau,S1.r,S1.th,S1.ph; X=S1.X; s,c=S1.s,S1.c
f=1-r**2
g=sp.diag(f,1/f,r**2,r**2*s**2); gi=g.inv()
Gam=[[[sum(gi[c_,d]*(sp.diff(g[b,d],X[a])+sp.diff(g[a,d],X[b])-sp.diff(g[a,b],X[d])) for d in range(4))/2 for b in range(4)] for a in range(4)] for c_ in range(4)]
def cov2(T): return [[[sp.diff(T[b,c_],X[a])-sum(Gam[d][a][b]*T[d,c_]+Gam[d][a][c_]*T[b,d] for d in range(4)) for c_ in range(4)] for b in range(4)] for a in range(4)]
def Lop(k):
    Dk=cov2(k)
    C=[[[gi[c_,c_]*(Dk[a][b][c_]+Dk[b][a][c_]-Dk[c_][a][b])/2 for b in range(4)] for a in range(4)] for c_ in range(4)]
    def nabC(e,c_,a,b): return sp.diff(C[c_][a][b],X[e])+sum(Gam[c_][e][d]*C[d][a][b]-Gam[d][e][a]*C[c_][d][b]-Gam[d][e][b]*C[c_][a][d] for d in range(4))
    R=sp.zeros(4,4)
    for a in range(4):
        for b in range(a,4): R[a,b]=sum(nabC(c_,c_,a,b)-nabC(a,c_,c_,b) for c_ in range(4)); R[b,a]=R[a,b]
    trR=sum(gi[i,i]*R[i,i] for i in range(4)); trk=sum(gi[i,i]*k[i,i] for i in range(4))
    DR=trR-3*trk            # DR = g^{ab}DRic_ab - <Ric,k>, Ric=3g
    w=[sum(gi[i,i]*Dk[i][i][j] for i in range(4)) for j in range(4)]
    Lie=sp.Matrix(4,4,lambda i,j: sp.diff(w[j],X[i])+sp.diff(w[i],X[j])-2*sum(Gam[d][i][j]*w[d] for d in range(4)))
    return R-DR*g/2-12*k/2+3*k-Lie/2, w, trk
A,B,I,J,G,P,Q=S1.A,S1.B,S1.I,S1.J,S1.G,S1.P,S1.Q
def tensor(Y,A,B,I,J,G,P,Q):
    dY,H,st,L=S1.sphere_ops(Y); k=sp.zeros(4,4); k[0,0]=2*A*Y*f; k[1,1]=B*Y/f
    for i in range(2):
        k[1,2+i]=k[2+i,1]=I*dY[i]+P*st[i]
        for j in range(2): k[2+i,2+j]=r**2*(J*Y*S1.Om[i,j]+G*H[i,j]+Q*L[i,j])
    return k
def system(l,par):
    Y=S1.harm[(l,0)]; L_=l*(l+1); dY,H,st,Lst=S1.sphere_ops(Y)
    k=tensor(Y,A,B,I if l else 0,J,G if l>=2 else 0,0,0) if par=='even' else tensor(Y,0,0,0,0,0,P,Q if l>=2 else 0)
    T,_,_=Lop(k); ev=lambda e: e.subs(th,sp.Rational(7,10)); out=[]
    if par=='even':
        out+= [ev(T[0,0])/ev(f*Y), ev(T[1,1])/ev(Y/f)]
        if l>=1: out.append(ev(T[1,2])/ev(dY[0]))
        tr=(T[2,2]+T[3,3]/s**2)/(2*r**2); out.append(ev(tr)/ev(Y))
        if l>=2: out.append(ev(T[2,2]/r**2-tr)/ev((H+sp.Rational(L_,2)*Y*S1.Om)[0,0]))
        funs=[A,B]+([I] if l else [])+[J]+([G] if l>=2 else [])
    else:
        out.append(ev(T[1,3])/ev(st[1])); 
        if l>=2: out.append(ev(T[2,3]/r**2)/ev(Lst[0,1]))
        funs=[P]+([Q] if l>=2 else [])
    co=[]
    for e in out:
        e=sp.expand(sp.simplify(e)); row=[]
        for F in funs: row.append([sp.simplify(e.coeff(sp.diff(F,r,2))),sp.simplify(e.coeff(sp.diff(F,r))),sp.simplify(sp.expand(e.subs(sp.diff(F,r,2),0).subs(sp.diff(F,r),0)).coeff(F))])
        co.append(row)
    return co,[str(F.func) for F in funs]
def analyse(l,par,Ns=(12,18,24,30)):
    co,names=system(l,par); n=len(names); lam=[[[sp.lambdify(r,c_,'numpy') for c_ in cc] for cc in row] for row in co]; res=[]
    for N in Ns:
        M=N+12; x_,w_=np.polynomial.legendre.leggauss(M); rn=(x_+1)/2; w=w_/2
        T=np.polynomial.chebyshev.Chebyshev; Phi=np.zeros((M,N)); D1=Phi.copy(); D2=Phi.copy()
        for j in range(N):
            p=T.basis(j,domain=[0,1]); Phi[:,j]=p(rn); D1[:,j]=p.deriv(1)(rn) if j else 0; D2[:,j]=p.deriv(2)(rn) if j>1 else 0
        rr=rn[:,None]; K=np.zeros((M*n,N*n)); B0=np.zeros((M*n,N*n))
        for e in range(n):
            sc=rn**2*np.sqrt(w)
            if names[e] in 'IP': sc=sc/rn*np.sqrt(1-rn**2)
            for q in range(n):
                F0,F1,F2=(rr*Phi,Phi+rr*D1,2*D1+rr*D2) if names[q] in 'IP' else (Phi,D1,D2)
                c2,c1,c0=[np.broadcast_to(np.asarray(g_(rn),float),rn.shape) for g_ in lam[e][q]]
                K[e*M:(e+1)*M,q*N:(q+1)*N]=sc[:,None]*(c2[:,None]*F2+c1[:,None]*F1+c0[:,None]*F0)
            B0[e*M:(e+1)*M,e*N:(e+1)*N]=np.sqrt(w)[:,None]*(np.sqrt(1-rn**2) if names[e] in 'IP' else np.ones_like(rn))[:,None]*Phi
        _,Rm=np.linalg.qr(B0); sv=np.linalg.svd(K @ np.linalg.inv(Rm),compute_uv=False); res.append((N,sv[-3:][::-1]))
    return res
if __name__=='__main__':
    # (4.1) at a point, random static polynomial-type tensor
    import random; random.seed(2)
    pt={r:sp.Rational(3,5),th:sp.Rational(9,10),ph:sp.Rational(4,10)}
    rnd=lambda: sum(sp.Rational(random.randint(-5,5),random.randint(2,6))*m for m in (1,r,r**2,s*sp.cos(ph),r*s*sp.sin(ph),r*c,sp.cos(2*ph)*s**2))
    k=sp.zeros(4,4); k[0,0]=rnd()
    for i in range(1,4):
        for j in range(i,4): k[i,j]=k[j,i]=rnd()
    T,w,trk=Lop(k); Dk=cov2(k)
    ev=lambda e: sp.N(e.subs(pt),30)
    def D2k(a,b,i,j): # nabla_a nabla_b k_ij
        return sp.diff(Dk[b][i][j],X[a])-sum(Gam[d][a][b]*Dk[d][i][j]+Gam[d][a][i]*Dk[b][d][j]+Gam[d][a][j]*Dk[b][i][d] for d in range(4))
    lapk=sp.Matrix(4,4,lambda i,j: sum(gi[a,a]*D2k(a,a,i,j) for a in range(4)))
    ht=sp.Matrix(4,4,lambda i,j: sp.diff(trk,X[i],X[j])-sum(Gam[d][i][j]*sp.diff(trk,X[d]) for d in range(4)))
    lapt=sum(gi[a,a]*ht[a,a] for a in range(4)); dd=sum(gi[a,a]*(sp.diff(w[a],X[a])-sum(Gam[d][a][a]*w[d] for d in range(4))) for a in range(4))
    rhs=(-lapk-2*(trk*g-k))/2-ht/2+(lapt+3*trk-dd)*g/2
    print('(4.1) max deviation:',max(abs(ev(T[i,j]-rhs[i,j])) for i in range(4) for j in range(i,4)))
    for l in range(0,4):
        for par in ('even','odd'):
            if par=='odd' and l==0: continue
            print('l=%d %s'%(l,par),' '.join('N=%d: %s'%(N,np.array2string(sv,precision=2)) for N,sv in analyse(l,par)),flush=True)
