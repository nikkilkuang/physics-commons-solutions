"""End-to-end numerical test of Section 3: integrate the raw 4-field linear system from the axis (check_matching.basis), form
 y=e^{-2 i theta}{a-c/2+i h-[G''+(beta'-P')G'-i Theta G']/(n(n-1))},  G=b+c/2   ('=d/dtheta),
and compare with (A1+i A2) e^{-2 i theta_1} Y_n, Y_n=d^2+..., integrated separately, with A1,A2 from the axis map (3.5);
then test the equator maps (3.6), (3.6') (odd and even data) and the lower bounds of Lemma 3.5 for |Y_n(0)|, |Y_n'(0)|."""
import sys
from check_matching import *; import numpy as np
def Yn(z,n,ds):
    lam,dl,E,th0,al=setup(z); u2=(1+dl)/(2*E)
    def f(d,v):
        x,y,yd=v; p0=max((1-x*x)*(1+dl*x*x),1e-300); xd=-np.sqrt(p0/E); p1=-2*x*(1+dl*x*x)+2*dl*x*(1-x*x)
        V=4-4*dl-2*lam+2*dl*x*x+4*(1+dl)**2*x*x/p0; return [xd,yd,-(p1/(2*p0)*xd)*yd+(V/E-n*(n+1))*y]
    e=ds[0]; s=solve_ivp(f,(e,ds[-1]),[1-u2*e*e,e*e,2*e],method='DOP853',rtol=1e-11,atol=1e-18,t_eval=ds); return s.y[1],s.y[2]
def test(z,n):
    lam,dl,E,th0,al=setup(z); mu=2*lam/E; w=np.sqrt(z); d,U,x=basis(z,n); p0=(1-x*x)*(1+dl*x*x); B=1+z*x*x; xd=-np.sqrt(p0/E); p1=-2*x*(1+dl*x*x)+2*dl*x*(1-x*x)
    Pd=p1/(2*p0)*xd; bd=2*z*x/B*xd; Th=2*w/B*np.sqrt(p0/E); ps=2*Pd-bd; t1=2*w*(1+dl)/(E*(1+z)); Y,Yd=Yn(z,n,d); th=np.arctan(w*x); err=[]; eq=[]
    for q,(a0,b0,h2) in enumerate(((1,0,0),(0,1,0),(0,0,1))):
        a,ad,b,b_d,c,cd,h,hd=U[:,q]; V=-Th*(hd+ps*h)-Th*Th*(b+2*a); bdd=-(n*n+n)*b-Pd*b_d+2*n*a+bd*ad-2*V+mu*B*(b+c); cdd=-n*n*c+2*n*b+bd*b_d+3*V-mu*B*(b+c)
        G1=-(b_d+cd/2); G2=bdd+cdd/2                                      # theta-derivatives
        y=np.exp(-2j*th)*(a-c/2+1j*h-(G2+(-bd+Pd)*G1-1j*Th*G1)/(n*(n-1)))
        A=-(n+2)*(2*a0+(n+1)*b0)/8+1j*(h2+t1*(a0+b0/2)); r=A*np.exp(-2j*np.arctan(w))*Y; m=d>0.3*th0; err.append(np.max(np.abs(y-r)[m])/np.max(np.abs(r)[m]))
        bp,cp,h0=-b_d[-1],-cd[-1],h[-1]; T0=np.sqrt(2*(2+mu)); yp=-(A*np.exp(-2j*np.arctan(w))*Yd[-1])
        eq+=[abs((r[-1]).imag-(h0+T0*(bp+cp/2)/(n*(n-1))))/abs(r[-1]),abs(yp.real-((n*n+n-2-mu)*bp+(2*n-2-mu)*cp/2)/(n*(n-1)))/abs(yp)]
        s0,k0,h1=b[-1]+2*a[-1],b[-1]+c[-1],-hd[-1]; eq+=[abs(r[-1].real-s0)/abs(r[-1]),abs(yp.imag-(h1-T0/2*(k0+3*s0)))/abs(yp)]
    return max(err),max(eq)
if __name__=='__main__':
    if len(sys.argv)==1:
        for z,n in ((0.6968275698883117,6),(0.6968275698883117,31.7),(1.6421035661491643,4),(1.6421035661491643,57.3),(2.6,9.1)): print('z=%.6f n=%5.1f  rel. error of y vs multiple of Y_n: %.1e ; equator map: %.1e'%((z,n)+test(z,n)),flush=True)
    else:
        z=float(sys.argv[1]); nmax=float(sys.argv[2]); al=setup(z)[4]; G=gammas(z,int(nmax/al)+12); lo=[1e9,1e9]; th0=setup(z)[3]
        for n in np.concatenate([np.arange(2.05,12,.53),np.geomspace(12,nmax,40)]):
            Y,Yd=Yn(z,n,np.array([0.02/n,th0])); d1=min(1,np.min(np.abs(n-G))); lo=[min(lo[0],abs(Y[-1])*n**2.5/d1),min(lo[1],abs(Yd[-1])*n**1.5/d1)]
        print('z=%.6f: min over 2<n<%g of |Y_n(0)| n^{5/2}/delta1 = %.3f, |Y_n\'(0)| n^{3/2}/delta1 = %.3f  (normalised Y_n=d^2+...)'%(z,nmax,lo[0],lo[1]),flush=True)
