# Smallest singular values of L_S on each mode space: smooth at the horizon, 2A(2)=B(2), vanishing at infinity.
import numpy as np, pickle, sympy as sp
from numpy.polynomial import chebyshev as Ch
ops=pickle.load(open('modeops.pkl','rb')); r,L=sp.symbols('r L')
fun={key:[[ [sp.lambdify((r,L),sp.sympify(e,locals={'r':r,'L':L}),'numpy') for e in cell] for cell in row] for row in M] for key,M in ops.items()}
def system(par,l,n,no=None):
    Lv=l*(l+1); no=no or int(1.6*n)+10
    g,w=np.polynomial.legendre.leggauss(no); x=(g+1)/2; w=w/2; R=2/x; f=1-x; sw=np.sqrt(w)
    V=np.array([Ch.Chebyshev.basis(k)(g) for k in range(n+1)]).T; V1=np.array([Ch.Chebyshev.basis(k).deriv(1)(g)*2 if k else 0*g for k in range(n+1)]).T; V2=np.array([Ch.Chebyshev.basis(k).deriv(2)(g)*4 if k>1 else 0*g for k in range(n+1)]).T
    D0=V; D1=-(x**2/2)[:,None]*V1; D2=(x**4/4)[:,None]*V2+(x**3/2)[:,None]*V1
    names=['A','B','I','J','G'] if par=='even' else ['P','Q']
    sc={'I':1,'P':1}
    def block(i,j):
        a=[np.broadcast_to(np.asarray(fun[par][i][j][q](R,Lv),float),R.shape)[:,None] for q in range(3)]
        rr=R[:,None]
        if names[j] in sc: B=a[0]*rr*D0+a[1]*(D0+rr*D1)+a[2]*(2*D1+rr*D2)
        else: B=a[0]*D0+a[1]*D1+a[2]*D2
        fac=R**2*(1/R if names[i] in sc else 1)*(f if names[i] in('A','B') else 1)
        return fac[:,None]*B
    keep=list(range(len(names)))
    M=[[block(i,j) for j in keep] for i in keep]
    if par=='even' and l==1:   # Hess Y=-Y Omega: G absorbed in J
        M[3]=[M[3][j]-M[4][j] for j in keep]; keep=[0,1,2,3]
    if par=='even' and l==0: keep=[0,1,3]
    if par=='odd' and l==1: keep=[0]
    T=np.block([[sw[:,None]*M[i][j] for j in keep] for i in keep])
    nb=n+1; e0=np.array([(-1.0)**k for k in range(n+1)]); e1=np.ones(n+1); rows=[]
    for q in range(len(keep)): z=np.zeros(nb*len(keep)); z[q*nb:(q+1)*nb]=e0; rows.append(z)
    if par=='even': z=np.zeros(nb*len(keep)); z[0:nb]=2*e1; z[nb:2*nb]=-e1; rows.append(z)
    T=np.vstack([T,np.array(rows)])
    # orthonormalise the unknowns in L2(dx)
    Q,Rf=np.linalg.qr(sw[:,None]*V); Ri=np.linalg.inv(Rf); RI=np.kron(np.eye(len(keep)),Ri)
    return T@RI,keep,Ri,V,x
if __name__=='__main__':
    print('three smallest singular values, n = 24, 48, 72')
    for par in('even','odd'):
        for l in list(range(0,9))+[12,20,30]:
            if par=='odd' and l==0: continue
            out=[]
            for n in (24,48,72):
                T,_,_,_,_=system(par,l,n); s=np.linalg.svd(T,compute_uv=False); out.append(' '.join('%.3e'%v for v in s[::-1][:3]))
            print(par,'l=%2d'%l,' | '.join(out),flush=True)
    T,keep,Ri,V,x=system('even',1,24); U,s,Vt=np.linalg.svd(T); v=Vt[-1].reshape(4,-1); fn=[V@(Ri@v[i]) for i in range(4)]
    R=2/x; F=np.array([1/R**2])[0]
    # expected: T^(v): A=f'/2=1/r^2, B=2f*1 ... compute from (4.5) with a=(r-1)'=1,b=r-1: A=1/r^2,B=2/r^2,I=1+1-2(r-1)/r=2/r, J=2f/r-2(r-1)/r^2=-2/r^2
    ex=[1/R**2,2/R**2,(2/R)/R,-2/R**2]; c=fn[0]@ex[0]/(ex[0]@ex[0]); print('null vector equals T^(v):',[float(abs(fn[i]-c*ex[i]).max()/abs(c)) for i in range(4)])
