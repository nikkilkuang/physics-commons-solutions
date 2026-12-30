"""R5 script 13a: symbolic ODE systems of L k = DEin(k)+3k-1/2 Lie_{div k} g for g = N(t)^2 dtau^2 + W(t)^2 (dt^2+Omega), type-l tensors
 k_tautau=N^2 a Y, k_tt=W^2 b Y, k_t.=W^2 (i dY + p *dY), k_S2=W^2 ( j Y Omega + g (Hess Y)_tf + q Lie_{*dY}Omega )."""
import sympy as sp, pickle, sys
tau,t,th,ph=sp.symbols('tau t theta phi',real=True); X=[tau,t,th,ph]; s,c=sp.sin(th),sp.cos(th)
N,W=sp.Function('N')(t),sp.Function('W')(t)
met=sp.diag(N**2,W**2,W**2,W**2*s**2); gi=met.inv()
Gam=[[[sum(gi[c_,d]*(sp.diff(met[b,d],X[a])+sp.diff(met[a,d],X[b])-sp.diff(met[a,b],X[d])) for d in range(4))/2 for b in range(4)] for a in range(4)] for c_ in range(4)]
def ricci():
    R=sp.zeros(4,4)
    for a in range(4):
        R[a,a]=sum(sp.diff(Gam[c_][a][a],X[c_])-sp.diff(Gam[c_][a][c_],X[a]) for c_ in range(4))+sum(Gam[c_][c_][d]*Gam[d][a][a]-Gam[c_][a][d]*Gam[d][a][c_] for c_ in range(4) for d in range(4))
    return R.applyfunc(sp.simplify)
Ric=ricci(); Rs=sp.simplify(sum(gi[i,i]*Ric[i,i] for i in range(4)))
def cov2(T): return [[[sp.diff(T[b,c_],X[a])-sum(Gam[d][a][b]*T[d,c_]+Gam[d][a][c_]*T[b,d] for d in range(4)) for c_ in range(4)] for b in range(4)] for a in range(4)]
def Lop(k):
    Dk=cov2(k); C=[[[gi[c_,c_]*(Dk[a][b][c_]+Dk[b][a][c_]-Dk[c_][a][b])/2 for b in range(4)] for a in range(4)] for c_ in range(4)]
    def nabC(e,c_,a,b): return sp.diff(C[c_][a][b],X[e])+sum(Gam[c_][e][d]*C[d][a][b]-Gam[d][e][a]*C[c_][d][b]-Gam[d][e][b]*C[c_][a][d] for d in range(4))
    R=sp.zeros(4,4)
    for a in range(4):
        for b in range(a,4): R[a,b]=sum(nabC(c_,c_,a,b)-nabC(a,c_,c_,b) for c_ in range(4)); R[b,a]=R[a,b]
    DR=sum(gi[i,i]*R[i,i] for i in range(4))-sum(gi[i,i]**2*Ric[i,i]*k[i,i] for i in range(4))
    w=[sum(gi[i,i]*Dk[i][i][j] for i in range(4)) for j in range(4)]
    Lie=sp.Matrix(4,4,lambda i,j: sp.diff(w[j],X[i])+sp.diff(w[i],X[j])-2*sum(Gam[d][i][j]*w[d] for d in range(4)))
    return R-DR*met/2-Rs*k/2+3*k-Lie/2
z=c
harm={0:sp.Integer(1),1:z,2:3*z**2-1,3:5*z**3-3*z}
F={n:sp.Function(n)(t) for n in 'abijgpq'}
Om=sp.diag(1,s**2)
def build(l,par):
    Y=harm[l]; L=l*(l+1); dY=[sp.diff(Y,th),0]; H=sp.diag(sp.diff(Y,th,2),s*c*sp.diff(Y,th)); Htf=H+sp.Rational(L,2)*Y*Om
    st=[0,s*dY[0]]; Lst=sp.zeros(2,2); Lst[0,1]=Lst[1,0]=sp.diff(st[1],th)-2*c/s*st[1]
    k=sp.zeros(4,4)
    if par=='even':
        names=['a','b']+(['i'] if l else [])+['j']+(['g'] if l>=2 else [])
        k[0,0]=N**2*F['a']*Y; k[1,1]=W**2*F['b']*Y
        for u in range(2):
            if l: k[1,2+u]=k[2+u,1]=W**2*F['i']*dY[u]
            for v in range(2): k[2+u,2+v]=W**2*(F['j']*Y*Om[u,v]+(F['g']*Htf[u,v] if l>=2 else 0))
    else:
        names=['p']+(['q'] if l>=2 else [])
        for u in range(2):
            k[1,2+u]=k[2+u,1]=W**2*F['p']*st[u]
            for v in range(2): k[2+u,2+v]=(W**2*F['q']*Lst[u,v] if l>=2 else 0)
    T=Lop(k); ev=lambda e: e.subs(th,sp.Rational(7,10)); out=[]
    if par=='even':
        out+=[ev(T[0,0])/(N**2*ev(Y)),ev(T[1,1])/(W**2*ev(Y))]
        if l: out.append(ev(T[1,2])/(W**2*ev(dY[0])))
        tr=(T[2,2]+T[3,3]/s**2)/(2*W**2); out.append(ev(tr)/ev(Y))
        if l>=2: out.append(ev(T[2,2]/W**2-tr)/ev(Htf[0,0]))
    else:
        out.append(ev(T[1,3])/(W**2*ev(st[1])))
        if l>=2: out.append(ev(T[2,3])/(W**2*ev(Lst[0,1])))
    n0,n1,n2,w0,w1,w2=sp.symbols('n0 n1 n2 w0 w1 w2')
    def bg(e):
        e=e.subs(sp.diff(N,t,3),sp.Symbol('n3')).subs(sp.diff(W,t,3),sp.Symbol('w3')).subs(sp.diff(N,t,2),n2).subs(sp.diff(W,t,2),w2).subs(sp.diff(N,t),n1).subs(sp.diff(W,t),w1).subs(N,n0).subs(W,w0)
        return e
    co=[]
    for e in out:
        e=sp.expand(e); row=[]
        for nm in names:
            f=F[nm]; d2=e.coeff(sp.diff(f,t,2)); d1=e.coeff(sp.diff(f,t)); d0=e.subs(sp.diff(f,t,2),0).subs(sp.diff(f,t),0).coeff(f)
            row.append([sp.simplify(bg(q)) for q in (d2,d1,d0)])
        co.append(row)
    return co,names
if __name__=='__main__':
    l=int(sys.argv[1]); par=sys.argv[2]
    co,names=build(l,par); pickle.dump((co,names),open('oh_%d_%s.pkl'%(l,par),'wb')); print(l,par,'done',max(len(str(q)) for r_ in co for x_ in r_ for q in x_), set().union(*[q.free_symbols for r_ in co for x_ in r_ for q in x_]))
