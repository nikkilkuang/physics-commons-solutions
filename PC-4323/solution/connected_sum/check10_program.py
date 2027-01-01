"""Independent test of the program: the ansatz, the equations and the trial functions are coded again from the text with mpmath (numerical differentiation, 70 digits) and compared with fields.py and trial.py.
(1) residual G of the approximate solution at random points, and the number J of (11.3) at a0-delta, a0+delta (compared with residual.json); (2) derivative of the nonlinear map in the direction of trial functions = columns of the matrix A (tests (11.11), (11.12) and trial.py);
(3) the bounds D_j used for the quadrature error are above |L t_j| at random complex points of the Bernstein ellipses."""
import sys,json,random,numpy as np; import mpmath as mp
from mpmath import mpf,mpc
import fields as FF, trial as TR
from fields import *
mp.mp.dps=70; random.seed(5); d=json.load(open('ubar.json')); m,mq=d['m'],d['mq']; a=mpf(d['a0_frac'][0])/d['a0_frac'][1]; Z=lambda k:[mpf(int(v))/mpf(2)**80 for v in d[k]]; cA,cB,cC=Z('A'),Z('B'),Z('C'); ij=[(i,j) for i in range(mq) for j in range(mq) if i+j<mq]; n2=m*m
P=mp.legendre
def leg(nmax,t):
    v=[mpc(1) if isinstance(t,mpc) else mpf(1),t]
    for k in range(1,nmax): v.append(((2*k+1)*t*v[k]-k*v[k-1])/(k+1))
    return v
def N(L,j): return L[0] if j==0 else L[2*j+2]-mpf((2*j+2)*(2*j+3))/((2*j)*(2*j+1))*L[2*j]
def T(L,j): return L[2*j+3]-mpf((2*j+3)*(2*j+4))/((2*j+1)*(2*j+2))*L[2*j+1]
def Df(L,j): return L[2*j+2]-L[2*j]
def eta(x,Y): return (1-x*x/a**2)**2*(1-Y*Y)**2
def rho(x,Y): return mp.sqrt(x*x+Y*Y)
sb=cB[n2]
def raw(x,Y,cC00):
    u=x/a; Lx,Ly,L1=leg(2*m+3,u),leg(2*m+3,Y),leg(2*m+3,mpf(1)); X=[N(Lx,i) for i in range(m)]; TY=[T(Ly,j) for j in range(m)]; NY=[N(Ly,j) for j in range(m)]; DY=[Df(Ly,j) for j in range(m)]; T1=[T(L1,j) for j in range(m)]; N1=[N(L1,j) for j in range(m)]; re=rho(x,Y)*eta(x,Y)
    s=sum(cA[i*m+j]*X[i]*TY[j] for i in range(m) for j in range(m))+re*Y*sum(c*u**(2*i)*Y**(2*j) for c,(i,j) in zip(cA[n2:],ij)); p=sum(cB[i*m+j]*X[i]*NY[j] for i in range(m) for j in range(m))+re*sum(c*u**(2*i)*Y**(2*j) for c,(i,j) in zip(cB[n2:],ij))
    s1=sum(cA[i*m+j]*X[i]*T1[j] for i in range(m) for j in range(m)); p1=sum(cB[i*m+j]*X[i]*N1[j] for i in range(m) for j in range(m)); qc=[sb]+cC[n2+1:]; l=cC00*X[0]*DY[0]+sum(cC[i*m+j]*X[i]*DY[j] for i in range(m) for j in range(m) if (i,j)!=(0,0))+re*sum(c*u**(2*i)*Y**(2*j) for c,(i,j) in zip(qc,ij))
    Nf=lambda Y_:(x*x+Y_*Y_)*(1-(x*x-Y_*Y_)/(2*a*a)); return s,p,-mp.log(Nf(Y)/Nf(mpf(1)))/2+2*p1+2*s1+1+l
def fields_(x,Y): s,p,l=raw(x,Y,C00); return mp.log((1-Y)/(1+Y))+Y/2+s,p,l
# C_00 from the relation at O : 2 lim rho e^{Lam-3phi} = -sb
def lim0():
    # Lam+ln rho at O for C_00=0, using the exact expression at rho=0
    x=Y=mpf(0); s,p,l=None,None,None; Lx=leg(2*m+3,mpf(0)); L1=leg(2*m+3,mpf(1)); X=[N(Lx,i) for i in range(m)]; p1=sum(cB[i*m+j]*X[i]*N(L1,j) for i in range(m) for j in range(m)); s1=sum(cA[i*m+j]*X[i]*T(L1,j) for i in range(m) for j in range(m)); p0=sum(cB[i*m+j]*X[i]*N(Lx,j) for i in range(m) for j in range(m)); l0=sum(cC[i*m+j]*X[i]*Df(Lx,j) for i in range(m) for j in range(m) if (i,j)!=(0,0)); lam=mp.log(1+1/(2*a*a))/2+2*p1+2*s1+1+l0; return (mp.log(-sb/2)-(lam-3*p0))/Df(Lx,0)
C00=lim0()
def d1(f,x,Y,h=mpf(10)**-14):     # value, gradient, Laplacian of a vector function by central differences of order 4
    c=[mpf(1)/12,-mpf(2)/3,0,mpf(2)/3,-mpf(1)/12]; e=[-mpf(1)/12,mpf(4)/3,-mpf(5)/2,mpf(4)/3,-mpf(1)/12]; fx=[f(x+k*h,Y) for k in range(-2,3)]; fY=[f(x,Y+k*h) for k in range(-2,3)]; n=len(fx[2]); return [(fx[2][q],sum(c[k]*fx[k][q] for k in range(5))/h,sum(c[k]*fY[k][q] for k in range(5))/h,sum(e[k]*(fx[k][q]+fY[k][q]) for k in range(5))/h**2) for q in range(n)]
def G(jets,Y):
    (s,sx,sY,Ls),(p,px,pY,Lp),(l,lx,lY,Ll)=jets; k=-mp.tanh(s); V2=1-k*k; g=lambda u,v,w,z:u*w+v*z; E=2*mp.exp(l-3*p); G1=Ls+g(px,pY,sx,sY)+k*g(sx,sY,sx,sY); G2=Lp+g(px,pY,px,pY)+k*g(sx,sY,px,pY)+E-V2*g(sx,sY,sx,sY); G3=Ll+mpf(3)/2*g(px,pY,px,pY)-mpf(3)/2*V2*g(sx,sY,sx,sY)+E; return [G1+Y*(3-Y*Y)/2*G2,G2,G3]
def J_text(d,t,n=60):       # J of (11.3) for the functions (11.9), (11.10) with a=a0+t*delta: Gauss quadrature on two triangles, numpy in double precision, nothing taken from fields.py
    from fractions import Fraction as Fr; from numpy.polynomial import legendre as Lg
    m,k=d['m'],d['m']**2; a=float(Fr(*d['a0_frac'])+t*Fr(*d['delta_frac'])); c=[np.array([float(Fr(int(u)+t*int(v),2**80)) for u,v in zip(d[q],d[q+'1'])]) for q in 'ABC']; A,B,C=[v[:k].reshape(m,m) for v in c]; A_,B_,C_=[dict(zip(ij,v[k:])) for v in c]; C_[0,0]=B_[0,0]
    def tab(z):             # N_j, T_j, D_j and their derivatives at the points z
        M=2*m+3; V=Lg.legvander(z,M).T; W=np.array([Lg.legval(z,Lg.legder(np.eye(M+1)[q])) if q else 0*z for q in range(M+1)])
        return [(np.array([P[0]]+[P[2*j+2]-(2*j+2)*(2*j+3)/(2*j*(2*j+1))*P[2*j] for j in range(1,m)]),np.array([P[2*j+3]-(2*j+3)*(2*j+4)/((2*j+1)*(2*j+2))*P[2*j+1] for j in range(m)]),np.array([P[2*j+2]-P[2*j] for j in range(m)])) for P in (V,W)]
    g,w=np.polynomial.legendre.leggauss(n); g,w=(1+g)/2,w/2; xi,s=[v.ravel() for v in np.meshgrid(g,g,indexing='ij')]; wt=np.outer(w,w).ravel()*a*xi; x=np.r_[a*xi,a*xi*s]; Y=np.r_[xi*s,xi]; wt=np.r_[wt,wt]; S=lambda M,u,v:np.einsum('ij,ip,jp->p',M,u,v)
    (X,_,_),(X1,_,_)=tab(x/a); (N,T,D),(N1,T1,_)=tab(Y); one=tab(np.array([1.]))[0]; o=tab(np.array([0.]))[0]; full=lambda v:v@np.ones((1,len(x))); r=np.hypot(x,Y); ax,ay=1-x*x/a**2,1-Y*Y; eta=ax**2*ay**2; ex,eY=-4*x/a**2*ax*ay**2,-4*Y*ay*ax**2
    q=lambda c:[sum(v*(x/a)**(2*i)*Y**(2*j) for (i,j),v in c.items()),sum(v*2*i*(x/a)**(2*i-1)/a*Y**(2*j) for (i,j),v in c.items() if i),sum(v*2*j*(x/a)**(2*i)*Y**(2*j-1) for (i,j),v in c.items() if j)]
    sing=lambda h,hx,hY:(r*eta*h,(x/r*eta+r*ex)*h+r*eta*hx,(Y/r*eta+r*eY)*h+r*eta*hY)       # rho*eta*h and its gradient
    qa,qb,qc=q(A_),q(B_),q(C_); sa=sing(Y*qa[0],Y*qa[1],qa[0]+Y*qa[2]); sb_=sing(*qb); sg=S(A,X,T)+sa[0]; sx=S(A,X1,T)/a+sa[1]; sY=S(A,X,T1)+sa[2]-2/(1-Y*Y)+.5; p=S(B,X,N)+sb_[0]; px=S(B,X1,N)/a+sb_[1]; pY=S(B,X,N1)+sb_[2]
    at=lambda M,u,v:float((u.T@M@v)[0,0]); C[0,0]=0; C[0,0]=(np.log(-B_[0,0]/2)-.5*np.log(1+1/(2*a*a))-2*at(B,o[0],one[0])-2*at(A,o[0],one[1])-1+3*at(B,o[0],o[0])-at(C,o[0],o[2]))/float(o[2][0,0])       # (11.10)
    Nf=lambda Y_:(x*x+Y_*Y_)*(1-(x*x-Y_*Y_)/(2*a*a)); la=-.5*np.log(Nf(Y)/Nf(1.))+2*S(B,X,full(one[0]))+2*S(A,X,full(one[1]))+1+S(C,X,D)+sing(*qc)[0]; V=1/np.cosh(np.log((1-Y)/(1+Y))+Y/2+sg)
    return -np.pi/2-float((wt*(1.5*(px**2+pY**2)-1.5*V*V*(sx**2+sY**2)+2*np.exp(la-3*p))).sum())
def main():
    dd=FF.load('ubar.json'); S=FF.sol(dd); mx=0
    for _ in range(12):
        tri=random.choice((1,2)); xi,sv=mpf(random.uniform(.02,.98)),mpf(random.uniform(.02,.98)); x,Y=(a*xi,xi*sv) if tri==1 else (a*xi*sv,xi); g=G(d1(fields_,x,Y),Y); R=S.derived(S(tri,arb(str(xi)),arb(str(sv)))); mx=fmax([mx]+[abs(u-mpf(v.mid().str(30,radius=False))) for u,v in zip(g,R['G'])])
    print('(1) residual at 12 random points: largest difference program - independent code %.1e'%mx)
    rs=fetch('residual.json'); Jt=[J_text(d,t) for t in (-1,1)]; dJ=fmax(abs(u-v) for u,v in zip(Jt,(rs['-1']['Jlo'],rs['+1']['Jup']))); print('    J at a0-delta, a0+delta computed from the text: %.5e, %.5e ; largest difference to the bounds in residual.json %.0e'%(*Jt,dJ))
    z=np.load('finite.npz'); sp=TR.Spec(float(a),[float(v) for v in z['Rt']],int(z['mq']),[float(v) for v in z['R']]); n1,n2_=6,5; b=TR.build(sp,n1,n2_,8,procs=4); A,W=b['A'],b['W']; dO=TR.dO(sp); e0=-sb; w=(1,1,.5); worst=0; cnt=0; wab=0
    def tf(j,x,Y):      # trial function j as (T, phi_r, Lam_r)
        nm=[k for k in sp.names if sp.sl[k].start<=j<sp.sl[k].stop][0]; i,k=sp.I[nm][j-sp.sl[nm].start]; sc=lambda q:mpf(TR.scale(q)); Lx,Ly=leg(130,x/a),leg(130,Y); re=rho(x,Y)*eta(x,Y); z0=mpf(0)
        if nm=='T': c=sc(i)*sc(k); return c*N(Lx,i)*T(Ly,k),z0,2*c*N(Lx,i)*T(leg(130,mpf(1)),k)
        if nm=='P': return z0,sc(i)*sc(k)*N(Lx,i)*N(Ly,k),z0
        if nm=='D': return z0,z0,sc(i)*sc(k)*N(Lx,i)*Df(Ly,k)
        L0=leg(130,mpf(0)); q=Lx[2*i]*Ly[2*k]
        if nm=='QT': return re*Y*q,z0,z0
        q=re*(q-L0[2*i]*L0[2*k]); return (z0,q,z0) if nm=='QP' else (z0,z0,q)
    for _ in range(40):
        j=random.randrange(sp.dim) if _>5 else [sp.sl[k].start+1 for k in sp.names][_]; tri=random.choice((1,2)); i1,i2=random.randrange(n1),random.randrange(n2_); xi,sv=[mpf(TR.node(n,k)[0].mid().str(45,radius=False)) for n,k in ((n1,i1),(n2_,i2))]; x,Y=(a*xi,xi*sv) if tri==1 else (a*xi*sv,xi); L0=mpf(0)
        dl=mpf(float(dO[j])); s=-e0*dl          # linear part of the relation at O
        def pert(eps):
            def f(x_,Y_):
                t,p,l=tf(j,x_,Y_); re=rho(x_,Y_)*eta(x_,Y_); p=p+s*re; l=l+s*re; s0,p0,l0=fields_(x_,Y_); return s0+eps*(t-Y_*(3-Y_*Y_)/2*p),p0+eps*p,l0+eps*l
            return f
        ep=mpf(10)**-15; lin=[(u-v)/(2*ep) for u,v in zip(G(d1(pert(ep),x,Y),Y),G(d1(pert(-ep),x,Y),Y))]; row=(tri-1)*n1*n2_+i1*n2_+i2; Nt=2*n1*n2_; col=[A[r*Nt+row,j]/(w[r]*W[row]) for r in range(3)]; dif=[abs(float(u-mpf(float(v)))) for u,v in zip(lin,col)]; worst=fmax([worst,fmax(dif)/(fmax(abs(float(v)) for v in lin)+1e-3)]); wab=fmax([wab]+[q/(b['Ab'][r*Nt+row,j]/(w[r]*W[row])+1e-30) for r,q in enumerate(dif)]); cnt+=1
    print('(2) derivative of G along %d random trial functions at random nodes: largest relative difference to the matrix A %.1e ; relative to the sum of the absolute values of the terms %.1e'%(cnt,worst,wab))
    w2=worst
    # (3) majorants
    from finite import majorants; from cover import arc
    cv=fetch('cover_fields.json'); D,g,h,wt,rh=majorants(sp,cv,arb(fmpq(*d['a0_frac']))); S=FF.sol(dd,zs=1.06); worst=0; ctx.prec=300
    dq=lambda f,h=mpf(10)**-15:None
    for _ in range(60):
        j=random.randrange(sp.dim); tri=random.choice((1,2)); th=random.uniform(0,2*np.pi); E_=mpc(.5+(1.5+1/1.5)/4*np.cos(th),(1.5-1/1.5)/4*np.sin(th)); r=mpf(random.uniform(.05,1)); xi,sv=(E_,r) if _%2 else (r,E_); x,Y=(a*xi,xi*sv) if tri==1 else (a*xi*sv,xi); dl=mpf(float(dO[j])); s=-e0*dl
        # derivatives of the trial function with respect to complex x,Y by complex differences; coefficients from the independent code
        def pj(eps):
            def f(x_,Y_):
                re=xi_rho(x_,Y_,xi,sv,tri)*eta(x_,Y_); global rho; old=rho; rho=lambda p,q:xi_rho(p,q,xi,sv,tri)
                try: t,p,l=tf(j,x_,Y_); p=p+s*re; l=l+s*re; s0,p0,l0=fields_c(x_,Y_)
                finally: rho=old
                return s0+eps*(t-Y_*(3-Y_*Y_)/2*p),p0+eps*p,l0+eps*l
            return f
        ep=mpf(10)**-15; lin=[(u-v)/(2*ep) for u,v in zip(G(d1(pj(ep),x,Y),Y),G(d1(pj(-ep),x,Y),Y))]; val=mp.sqrt(sum(abs(w[k]*lin[k])**2 for k in range(3))); worst=fmax([worst,float(val)/D[j]])
    print('(3) |L t_j|/D_j at 60 random points of the ellipses: largest quotient %.2e (must be <1)'%worst); ctx.prec=128
    need(mx<1e-20 and dJ<1e-12 and w2<1e-12 and wab<1e-12 and worst<1,'test of the programs'); print('ALL OK')
def xi_rho(x,Y,xi,sv,tri):      # branch of sqrt(x^2+Y^2) with rho=xi r(s) near the point
    r=mp.sqrt(x*x+Y*Y); r0=xi*(mp.sqrt(a*a+sv*sv) if tri==1 else mp.sqrt(1+a*a*sv*sv)); return r if abs(r-r0)<abs(r+r0) else -r
def fields_c(x,Y):
    s,p,l=raw(x,Y,C00); return mp.log((1-Y)/(1+Y))+Y/2+s,p,l
if __name__=='__main__': main()
