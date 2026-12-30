# Same test with regular unknowns p,q: 2A=p+f q, B=p-f q  (then 2A-B=2 f q vanishes at the horizon automatically) and
# regular outputs p_L=(2A_L+B_L)/2, q_L=(2A_L-B_L)/(2f). No weights that degenerate at the horizon.
import numpy as np, pickle, sympy as sp
from numpy.polynomial import chebyshev as Ch
ops=pickle.load(open('modeops.pkl','rb')); r,L=sp.symbols('r L'); f=1-2/r
M=[[[sp.sympify(e,locals={'r':r,'L':L}) for e in cell] for cell in row] for row in ops['even']]
names=['p','q','I','J','G']
J={(n,k):sp.Symbol('%s_%d'%(n,k)) for n in names for k in range(3)}
def jet(expr_c,n):  # jets of c(r)*n(r)
    c=[sp.diff(expr_c,r,k) for k in range(3)]; b=[J[(n,k)] for k in range(3)]
    return [c[0]*b[0],c[1]*b[0]+c[0]*b[1],c[2]*b[0]+2*c[1]*b[1]+c[0]*b[2]]
one=sp.Integer(1)
A=[(a+b)/2 for a,b in zip(jet(one,'p'),jet(f,'q'))]; B=[a-b for a,b in zip(jet(one,'p'),jet(f,'q'))]
inp=[A,B,jet(r,'I'),jet(one,'J'),jet(one,'G')]     # I = r*Ihat
out=[sum(M[i][j][k]*inp[j][k] for j in range(5) for k in range(3)) for i in range(5)]
new=[(2*out[0]+out[1])/2,(2*out[0]-out[1])/(2*f),out[2]/r,out[3],out[4]]
C=[[[sp.factor(sp.simplify(sp.diff(sp.expand(e),J[(n,k)]))) for k in range(3)] for n in names] for e in new]
poles=[(names[i],names[j],k) for i in range(5) for j in range(5) for k in range(3) if sp.limit(C[i][j][k]*(r-2),r,2)!=0]
print('entries with a pole at r=2:',poles)
fe=[[[sp.lambdify((r,L),C[i][j][k],'numpy') for k in range(3)] for j in range(5)] for i in range(5)]
of=[[[sp.lambdify((r,L),sp.sympify(e,locals={'r':r,'L':L}),'numpy') for e in cell] for cell in row] for row in ops['odd']]
def basis(n,no):
    g,w=np.polynomial.legendre.leggauss(no); x=(g+1)/2; w=w/2; R=2/x
    V=np.array([Ch.Chebyshev.basis(k)(g) for k in range(n+1)]).T; V1=np.array([Ch.Chebyshev.basis(k).deriv(1)(g)*2 if k else 0*g for k in range(n+1)]).T; V2=np.array([Ch.Chebyshev.basis(k).deriv(2)(g)*4 if k>1 else 0*g for k in range(n+1)]).T
    # basis functions vanish at x=0 (decay): multiply by x
    U=x[:,None]*V; U1=V+x[:,None]*V1; U2=2*V1+x[:,None]*V2
    return x,w,R,U,-(x**2/2)[:,None]*U1,(x**4/4)[:,None]*U2+(x**3/2)[:,None]*U1
def system(par,l,n):
    Lv=l*(l+1); no=2*n+10; x,w,R,D0,D1,D2=basis(n,no); meas=np.sqrt(w)/x   # L2 norm with weight x^-2 dx, i.e. |k|^2 r^{2*1}dr/r-type (space of r^{-1+} decay)
    def ev(fn): return np.broadcast_to(np.asarray(fn(R,Lv),float),R.shape)[:,None]
    if par=='even':
        T=[[(R**2)[:,None]*(ev(fe[i][j][0])*D0+ev(fe[i][j][1])*D1+ev(fe[i][j][2])*D2) for j in range(5)] for i in range(5)]
        keep=[0,1,2,3,4]
        if l==1: T[3]=[T[3][j]-T[4][j] for j in range(5)]; keep=[0,1,2,3]
        if l==0: keep=[0,1,3]
    else:
        def blk(i,j):
            a=[ev(of[i][j][k]) for k in range(3)]; rr=R[:,None]
            X=(a[0]*rr*D0+a[1]*(D0+rr*D1)+a[2]*(2*D1+rr*D2)) if j==0 else a[0]*D0+a[1]*D1+a[2]*D2
            return (R**2)[:,None]*X/(rr if i==0 else 1)
        T=[[blk(i,j) for j in range(2)] for i in range(2)]; keep=[0,1] if l>=2 else [0]
    # for l>=2 use the norm of k: trace and trace-free part of the G-term scale with L; normalise G by L
    sc=[1,1,1/np.sqrt(max(Lv,1)),1,1/max(Lv,1)] if par=='even' else [1/np.sqrt(Lv),1/Lv]
    rowsc=[1/a for a in sc]
    TT=np.block([[meas[:,None]*T[i][j]*sc[j]*rowsc[i] for j in keep] for i in keep])
    Q,Rf=np.linalg.qr(meas[:,None]*D0); Ri=np.linalg.inv(Rf)
    return TT @ np.kron(np.eye(len(keep)),Ri),keep,Ri,D0,x
print('three smallest singular values, n = 16, 32, 64')
for par in('even','odd'):
    for l in list(range(0,11))+[15,20,30,50]:
        if par=='odd' and l==0: continue
        o=[]
        for n in (16,32,64):
            T,_,_,_,_=system(par,l,n); s=np.linalg.svd(T,compute_uv=False); o.append(' '.join('%.3e'%v for v in s[::-1][:3]))
        print(par,'l=%2d'%l,' | '.join(o),flush=True)
