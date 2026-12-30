# (4.1): L_0 on de Sitter for random static tensors, exact rational arithmetic at a point; independent route: covariant formula vs printed (4.1)
import sympy as sp, random, itertools
random.seed(9); t=sp.Symbol('t'); x=sp.symbols('x1:4'); X=[t]+list(x); n=4
Phi=1+sum(v**2 for v in x)/4; N0=(2-Phi)/Phi; g=sp.diag(N0**2,Phi**-2,Phi**-2,Phi**-2); gi=sp.diag(N0**-2,Phi**2,Phi**2,Phi**2)
pt={x[0]:sp.Rational(1,3),x[1]:-sp.Rational(2,5),x[2]:sp.Rational(1,2)}
def poly():
    return sum(sp.Rational(random.randint(-5,5),random.randint(2,7))*x[0]**i*x[1]**j*x[2]**k for i,j,k in itertools.product(range(3),repeat=3) if i+j+k<=2)
k=sp.zeros(4); k[0,0]=poly()
for i in range(1,4):
    for j in range(i,4): k[i,j]=poly(); k[j,i]=k[i,j]
Gam=[[[sp.together(sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(n))/2) for c in range(n)] for b in range(n)] for a in range(n)]
def cov(T,rank):
    out={}
    for idx in itertools.product(range(4),repeat=rank):
        for c in range(4):
            e=sp.diff(T[idx],X[c])
            for p in range(rank):
                for d in range(4):
                    if Gam[d][idx[p]][c]!=0:
                        j=list(idx); j[p]=d; e-=Gam[d][idx[p]][c]*T[tuple(j)]
            out[idx+(c,)]=e
    return out
T={(i,j):k[i,j] for i in range(4) for j in range(4)}; d1=cov(T,2); d2=cov(d1,3)
ev=lambda e:sp.sympify(e).subs(pt)
G=g.applyfunc(ev); Gi=gi.applyfunc(ev); D2={q:ev(v) for q,v in d2.items()}; K=k.applyfunc(ev)
tr=sum(gi[i,i]*k[i,i] for i in range(4)); dtr=cov({(i,):sp.diff(tr,X[i]) for i in range(4)},1); Ht=sp.Matrix(4,4,lambda i,j:ev(dtr[(i,j)])); trv=ev(tr)
lap=sp.Matrix(4,4,lambda i,j:sum(Gi[l,l]*D2[(i,j,l,l)] for l in range(4)))
A=sp.Matrix(4,4,lambda i,j:sum(Gi[l,l]*D2[(j,l,i,l)] for l in range(4)))   # nabla^l nabla_i k_jl
DR=(-lap-Ht+A+A.T)/2
ltr=sum(Gi[i,i]*Ht[i,i] for i in range(4)); dd=sum(Gi[i,i]*Gi[j,j]*D2[(i,j,i,j)] for i in range(4) for j in range(4))
DS=-ltr+dd-3*trv; Dv=sp.Matrix(4,4,lambda i,j:sum(Gi[l,l]*D2[(l,j,l,i)] for l in range(4)))  # nabla_i (div k)_j
L=DR-DS*G/2-6*K+3*K-(Dv+Dv.T)/2
Rm=trv*G-K
P=(-lap-2*Rm)/2-Ht/2+(ltr+3*trv-dd)*G/2
print('(4.1) exact:',sp.simplify(L-P)==sp.zeros(4))
