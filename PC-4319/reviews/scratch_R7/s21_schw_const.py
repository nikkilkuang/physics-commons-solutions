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

from glue import chi012
def poly_chi(t):   # C^4 polynomial cut-off, for comparison
    y=np.clip(2-t,0,1); return y**5*(126-420*y+540*y**2-315*y**3+70*y**4)
def const(n,nu,cut,scale=8.,with_lambda=True,split=(1/16.,1/8.,.25,.5)):
    """Schwarzschild m=1, l=1 even: inf |L_S u - lam Theta|_{nu-2}/|u|_nu over u with int<u,Theta>dv=0; piecewise polynomials in x=2/r, C^1 matching"""
    Lv=2; ed=[0.,2/16.,2/8.,.5,1.]          # Theta changes between r=8 and r=16
    ne=len(ed)-1; nb=n+1; rows_N=[[] for _ in range(4)]; g,w=np.polynomial.legendre.leggauss(2*n+12); tot=4*ne*nb
    NN,RR,TH,CO=[],[],[],[]
    for e in range(ne):
        a,b=ed[e],ed[e+1]; x=(a+b)/2+(b-a)/2*g; ww=w*(b-a)/2; R=2/x; F=1-x; j=2/(b-a)
        V=[np.array([Ch.Chebyshev.basis(k).deriv(q)(g)*j**q if q else Ch.Chebyshev.basis(k)(g) for k in range(nb)]).T for q in range(3)]
        D=[V[0],-(x**2/2)[:,None]*V[1],(x**4/4)[:,None]*V[2]+(x**3/2)[:,None]*V[1]]
        ms=np.sqrt(ww*2/x**2*R**(-2*nu-1)); wt=[np.sqrt(2)+0*x,np.sqrt(2)*F,np.sqrt(2*Lv*F),np.sqrt(2)+0*x]
        T=[[sum(np.broadcast_to(np.asarray(fe[i][jj][q](R,Lv),float),x.shape)[:,None]*D[q] for q in range(3)) for jj in range(5)] for i in range(5)]
        T[3]=[T[3][q]-T[4][q] for q in range(5)]
        c=cut(R/scale); t4=[(1/R**2*2+2/R**2)/2,0*x,2/R**2,-2/R**2]   # p=(2A+B)/2=2/r^2, q=(2A-B)/(2f)=0, Ihat=2/r^2, J=-2/r^2
        for i in range(4):
            r_=np.zeros((x.size,tot)); r_[:,(i*ne+e)*nb:(i*ne+e+1)*nb]=(ms*wt[i])[:,None]*V[0]; NN.append(r_)
            r_=np.zeros((x.size,tot))
            for q in range(4): r_[:,(q*ne+e)*nb:(q*ne+e+1)*nb]=(ms*R**2*wt[i])[:,None]*T[i][q]
            RR.append(r_); TH.append(ms*R**2*wt[i]*c*t4[i]); 
            r_=np.zeros(tot); r_[(i*ne+e)*nb:(i*ne+e+1)*nb]=(ww*2/x**2*R**2*wt[i]**2*c*t4[i])@V[0]; CO.append(r_)
    NN=np.vstack(NN); RR=np.vstack(RR); th=np.concatenate(TH); co=np.sum(CO,0)
    cons=[]
    for i in range(4):
        z=np.zeros(tot); z[(i*ne)*nb:(i*ne+1)*nb]=(-1.)**np.arange(nb); cons.append(z)      # vanish at infinity
        for e in range(ne-1):
            k=np.arange(nb); j0,j1=2/(ed[e+1]-ed[e]),2/(ed[e+2]-ed[e+1])
            z=np.zeros(tot); z[(i*ne+e)*nb:(i*ne+e+1)*nb]=1; z[(i*ne+e+1)*nb:(i*ne+e+2)*nb]=-(-1.)**k; cons.append(z)
            z=np.zeros(tot); z[(i*ne+e)*nb:(i*ne+e+1)*nb]=k**2*j0; z[(i*ne+e+1)*nb:(i*ne+e+2)*nb]=-(-1.)**(k+1)*k**2*j1; cons.append(z)
    if with_lambda: cons.append(co/np.linalg.norm(co)); RR=RR-np.outer(th,th@RR)/(th@th)
    C=np.array([c/np.linalg.norm(c) for c in cons]); _,sv,Vt=np.linalg.svd(C); Z=Vt[(sv>1e-12).sum():].T
    Q,Rf=np.linalg.qr(NN@Z); return 1/np.linalg.svd(RR@Z @ np.linalg.inv(Rf),compute_uv=False)[-1]
for nu in (-.5,-.1):
    print('Schwarzschild, l=1 even, nu=%.1f, with Theta: smooth cut-off'%nu,[round(float(const(n,nu,lambda t:chi012(t)[0])),4) for n in (8,12,16,20)],' C^4 polynomial cut-off',[round(float(const(n,nu,poly_chi)),4) for n in (12,16)],flush=True)
print('without lambda (exact kernel, so the inverse is unbounded):',['%.1e'%const(n,-.5,poly_chi,with_lambda=False) for n in (8,12)])
