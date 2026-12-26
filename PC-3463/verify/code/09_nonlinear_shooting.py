"""Independent check with the FULL nonlinear ODEs (no perturbation theory): shooting for regular horizon at x_+ and
   asymptotic flatness, system (h),(b),(U) of 08 in double precision (DOP853).
   Compares with (i) h2 and (ii) the explicit third-order formula  b3 = y1 l + c_-2/x^2 + c_-1/x + Ob g*,  L g* = x^-4.
   Usage: python3 09_nonlinear_shooting.py x_+ x_- lambda"""
import numpy as np, sys, warnings
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
warnings.simplefilter('ignore')
def system(q,lam,J):
    def aux(x,h,b):
        A=x/4; B=A*np.exp(h); j=J+1.5*q*b-8*lam*b**3; e=q/8-2*lam*b*b
        w=-B*(2*A-B/2)+j*j/(2*B)+6*e*e+6*B*b*b
        Sh=2*B*(-(2*A-B/2)+B/2-j*j/(2*B*B)+6*b*b)+2*A*B
        return B,w,Sh,2*w+Sh,j*e/B-4*lam*b*e+B*b
    def rhs(x,y):
        h,h1,b,b1,V=y; B,w,Sh,SP,Sb=aux(x,h,b)
        c=V/x-x*SP/3+4*x*V*b1*b1/B; h2=(Sh-12*V*b1*b1/B-c*h1)/V; b2=(B*Sb-(c-V*(h1+1/x))*b1)/V
        g=(3+x*h1)/2; g1=(h1+x*h2)/2; Up=(V*g*g/x**2)*(h1+1.5/x-6*x*b1*b1/B)/g-(g/x)*w
        return [h1,h2,b1,b2,(Up*x*x+2*V*g*g/x)/g**2-2*V*g1/g]
    def hor(xp,h,b):
        B,w,Sh,SP,Sb=aux(xp,h,b); v1=-xp*SP/3; return Sh/v1,B*Sb/v1,v1
    return rhs,hor
def shoot(xp,xm,lam,J,guess,X=80.,d=1e-5):
    q=np.sqrt(xp*xm); rhs,hor=system(q,lam,J)
    def run(p,dense=False):
        h0,b0=p; h1,b1,v1=hor(xp,h0,b0)
        def G(c,t=1e-4):
            r=rhs(xp+t,[h0+h1*t+c[0]*t*t,h1+2*c[0]*t,b0+b1*t+c[1]*t*t,b1+2*c[1]*t,v1*t+c[2]*t*t]); return [r[1]-2*c[0],r[3]-2*c[1],(r[4]-v1-2*c[2]*t)/t]
        c=fsolve(G,np.zeros(3),xtol=1e-13)
        y0=[h0+h1*d+c[0]*d*d,h1+2*c[0]*d,b0+b1*d+c[1]*d*d,b1+2*c[1]*d,v1*d+c[2]*d*d]
        return solve_ivp(rhs,[xp+d,X],y0,method='DOP853',rtol=1e-13,atol=1e-16,dense_output=dense)
    def F(p):
        s=run(p); y=s.y[:,-1]; return [X*y[1]+2*y[0],X*y[3]+y[2]]             # kill growing modes h~x, b~x (up to O(1/X) corrections)
    p=fsolve(F,guess,xtol=1e-14); return p,run(p,True)
def formulas(xp,xm,lam):
    q=np.sqrt(xp*xm); s=xp+xm; be=1-lam**2; lp=np.log1p(-xm/xp)
    h2=lambda x:-64*be/q**2*((x-s/2)*np.log1p(-xm/x)+xm)+32*be/x+16*(s-2*lam*q)/x**2-16*q*q/x**3
    import pickle, sympy as sp, cas
    D=pickle.load(open('pert.pkl','rb')); S30,S31=D['S3']
    c0=-64*be/q; cm=32*be*(s*s+8*q*q-3*lam*q*s)/(3*q*(s-lam*q))
    sub={cas.u:sp.sqrt(sp.Float(xp,30)),cas.v:sp.sqrt(sp.Float(xm,30)),cas.lam:sp.Float(lam,30),cas.lp:sp.Float(np.log1p(-xm/xp),30)}
    x=cas.x; y1=c0+cm/x; T=sp.diff(cas.De/x*y1*cas.dl,x)+cas.De/x*sp.diff(y1,x)*cas.dl
    f=sp.lambdify(x,(S30-T).subs(sub)*x**5,'mpmath'); import mpmath as mp; mp.mp.dps=25
    # sigma_k by exact interpolation of the quadratic x^5 S~ = sig5+sig4 x+sig3 x^2
    v=[f(mp.mpf(k)) for k in (2,3,5)]; M=mp.matrix([[1,k,k*k] for k in (2,3,5)]); sg=mp.lu_solve(M,mp.matrix(v)); s5,s4,s3=[float(t) for t in sg]
    c2=s5/(5*q*q); c1=(3*c2-s3)/(2*(s-lam*q)); Ob=128/3*q*q*be*(3*lam*s-(8+lam**2)*q)/(s-lam*q)
    print('   sigma4+(6s-2lam q)c_-2 - Ob(formula) = %.2e'%(s4+(6*s-2*lam*q)*c2-Ob), ' Ob=%.8f'%Ob)
    # g*: regular at x_+, decaying: solve linear BVP
    def lin(src):
        def r(x,y): cc=(x-xp)*(x-xm)/x; return [y[1],(src*x**-4.-(1-q*q/x/x)*y[1]+(1/x+3*q*q/x**3-2*lam*q/x/x)*y[0])/cc]
        return r
    X=80.; d=1e-6; cp=1-q*q/xp**2; G=1/xp+3*q*q/xp**3-2*lam*q/xp**2
    def st(y0,src):
        y1=(src*xp**-4.+G*y0)/cp; c1=(xp-xm)/xp; c2=(1-c1)/xp; dG=-1/xp**2-9*q*q/xp**4+4*lam*q/xp**3
        y2=(-4*src*xp**-5.+dG*y0+G*y1-2*c2*y1)/(4*c1); return [y0+y1*d+y2*d*d,y1+2*y2*d]
    a=solve_ivp(lin(1.),[xp+d,X],st(0.,1.),method='DOP853',rtol=1e-13,atol=1e-16,dense_output=True); b=solve_ivp(lin(0.),[xp+d,X],st(1.,0.),method='DOP853',rtol=1e-13,atol=1e-16,dense_output=True)
    L=lambda y:X*y[1]+y[0]; k=-L(a.y[:,-1])/L(b.y[:,-1]); gs=lambda t:a.sol(t)[0]+k*b.sol(t)[0]
    b3=lambda t:(c0+cm/t)*np.log1p(-xm/t)+c2/t**2+c1/t+Ob*gs(t)
    return h2,b3,gs,Ob
if __name__=='__main__':
    xp,xm,lam=[float(t) for t in sys.argv[1:4]]; q=np.sqrt(xp*xm); s=xp+xm; xs=np.array([1.05,1.5,3.,8.])*xp
    print('x_+=%g x_-=%g lambda=%g'%(xp,xm,lam)); h2,b3,gs,Ob=formulas(xp,xm,lam)
    H,Bn=[],[]
    for al in (0.02,0.01):
        p,sol=shoot(xp,xm,lam,al*(s-lam*q),[al**2*h2(xp),-q*al/xp]); H.append(np.array([sol.sol(t)[0] for t in xs])/al**2); Bn.append(np.array([(sol.sol(t)[2]+q*al/t) for t in xs])/al**3)
    ric=lambda a: (4*a[1]-a[0])/3
    print('   x          :',xs); print('   h2 nonlinear (Richardson):',ric(H)); print('   h2 formula               :',h2(xs))
    print('   b3 nonlinear (Richardson):',ric(Bn)); print('   b3 explicit formula      :',np.array([b3(t) for t in xs])); print('   g*                       :',np.array([gs(t) for t in xs]))
