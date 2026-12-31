# Independent computation of the double eye with higher-order terms; residues at p,q ; comparison with the table of 6.4
import numpy as np
from scipy.integrate import solve_ivp
from numpy.polynomial import polynomial as Po
c=np.array([-1,0.3,1.4]); l=np.array([3.,1.,4.]); L=l.sum()
def Gf(): 
    g=np.zeros(3);h=np.zeros(3)
    for i in range(3):
        o=[j for j in range(3) if j!=i]; pr=Po.polymul([-c[o[0]],1],[-c[o[1]],1]); g+=l[i]*pr; h+=2*c[i]*l[i]*pr
    return g,h     # ascending in c
g,h=Gf()
# full field: P = LY^2+p1 X^2Y+p2X^4 + a(X)+Y b(X) + d R1x + d^2 R2x etc. unknown lower order polys determined by zero 1-jets at 0,1 and s-coefficients
R1x={(5,0):.7,(3,1):-1.1,(1,2):.9};R1y={(6,0):-.8,(4,1):.6,(2,2):1.2,(0,3):-.7}
R2x={(6,0):-.5,(2,2):.4,(0,3):.8};R2y={(7,0):.9,(3,2):.5,(1,3):-.6}
def build(d,s):
    P={(0,2):g[2],(2,1):g[1],(4,0):g[0]};Q={(1,2):h[2],(3,1):h[1],(5,0):h[0]}
    for k,v in R1x.items():P[k]=P.get(k,0)+d*v
    for k,v in R2x.items():P[k]=P.get(k,0)+d*d*v
    for k,v in R1y.items():Q[k]=Q.get(k,0)+d*v
    for k,v in R2y.items():Q[k]=Q.get(k,0)+d*d*v
    # P: add a(X) deg<=3, Y b(X) deg<=1
    def row(D,b): 
        m=max([k[0] for k in D if k[1]==b]+[0]); r=np.zeros(m+1)
        for (i,j),v in D.items():
            if j==b: r[i]+=v
        return r
    f=row(P,0); val=np.array([f[0],Po.polyval(1,f),Po.polyval(0,Po.polyder(f)),Po.polyval(1,Po.polyder(f))])
    M=np.array([[1,0,0,0],[1,1,1,1],[0,1,0,0],[0,1,2,3]],float); a=np.linalg.solve(M,-val)
    for i in range(4):P[(i,0)]=P.get((i,0),0)+a[i]
    f=row(P,1); v0,v1=f[0],Po.polyval(1,f); P[(0,1)]=P.get((0,1),0)-v0; P[(1,1)]=P.get((1,1),0)-(v1-v0)
    # Q: free s=(s2,s1,s0): Q_XX/2 at 0 = s2 , -Q_XY at 0 = s1, Q_YY/2 = s0
    f=row(Q,0); val=np.array([f[0],Po.polyval(1,f),Po.polyval(0,Po.polyder(f)),Po.polyval(1,Po.polyder(f)),f[2]-s[0]])
    M=np.array([[1,0,0,0,0],[1,1,1,1,1],[0,1,0,0,0],[0,1,2,3,4],[0,0,1,0,0]],float); a=np.linalg.solve(M,-val)
    for i in range(5):Q[(i,0)]=Q.get((i,0),0)+a[i]
    f=row(Q,1); f=np.pad(f,(0,3)); v0,v1=f[0],Po.polyval(1,f); b1=-s[1]-f[1]; Q[(0,1)]=Q.get((0,1),0)-v0; Q[(1,1)]=Q.get((1,1),0)+b1; Q[(2,1)]=Q.get((2,1),0)-(v1-v0)-b1
    Q[(0,2)]=Q.get((0,2),0)+s[2]
    return P,Q
ev=lambda D,x,y:sum(v*x**i*y**j for (i,j),v in D.items())
def quad(D,x,y):
    xx=sum(v*i*(i-1)*x**(i-2)*y**j for (i,j),v in D.items() if i>1)/2; xy=sum(v*i*j*x**(i-1)*y**(j-1) for (i,j),v in D.items() if i and j); yy=sum(v*j*(j-1)*x**i*y**(j-2) for (i,j),v in D.items() if j>1)/2
    return np.array([xx,xy,yy])
def residues(P,Q,x,y):
    A=quad(P,x,y);B=quad(Q,x,y)     # P2=A0 X^2+A1 XY+A2Y^2
    # directions Y=mX: B0+B1 m+B2m^2 - m(A0+A1m+A2m^2)=0
    cub=np.array([B[0],B[1]-A[0],B[2]-A[1],-A[2]]); m=np.sort(Po.polyroots(cub).real)
    # residue: P2(m)/( L_ prod(m-m_j)) with ell_j=Y-m_jX : P2=sum l_i prod_{j!=i}(Y-m_jX)
    P2=lambda t:A[0]+A[1]*t+A[2]*t*t
    r=np.array([P2(m[i])/np.prod([m[i]-m[j] for j in range(3) if j!=i]) for i in range(3)])
    return m,r
def Delta(d,s):
    P,Q=build(d,s); out=[]
    mp_,rp=residues(P,Q,0.,0.);mq,rq=residues(P,Q,1.,0.)
    for i in range(3):
        vals=[]
        for (x0,sg,mm) in ((0.,1,mp_[2-i]),(1.,-1,mq[i])):     # slope at p: -rho_i (c_1 smallest -> largest slope) ; at q: sigma_i
            # start: Y=mm*(X-x0)+k (X-x0)^2 from the ODE at second order, find k,k3 by collocation
            f=lambda X,Y:ev(Q,X,Y[0])/ev(P,X,Y[0])
            # series by Newton on coefficients
            import numpy.polynomial.polynomial as PP
            K=9; co=np.zeros(K+1);co[1]=mm
            Pm={k:0 for k in ()}
            def shift(D):
                R={}
                from math import comb
                for (a,b),v in D.items():
                    for t in range(a+1): R[(t,b)]=R.get((t,b),0)+v*comb(a,t)*x0**(a-t)
                return R
            Ps,Qs=shift(P),shift(Q)
            def res(co):
                F=np.zeros(K+4);pw=[np.array([1.]),co]
                for b in range(2,4):pw.append(PP.polymul(pw[-1],co)[:K+4])
                dY=PP.polyder(co);Pp=np.zeros(1);Qq=np.zeros(1)
                for (a,b),v in Ps.items():Pp=PP.polyadd(Pp,v*np.concatenate([np.zeros(a),pw[b]]))
                for (a,b),v in Qs.items():Qq=PP.polyadd(Qq,v*np.concatenate([np.zeros(a),pw[b]]))
                r=PP.polysub(PP.polymul(Pp,dY),Qq); r=np.pad(r,(0,K+5)); return r
            for n in range(2,K+1):
                r0=res(co)[n+1]; co[n]=1.; r1=res(co)[n+1]; co[n]=-r0/(r1-r0)
            h0=0.02*sg; Y0=PP.polyval(h0,co)
            so=solve_ivp(f,(x0+h0,.5),[Y0],method='DOP853',rtol=1e-13,atol=1e-14)
            vals.append(so.y[0,-1]/(-0.25))     # c=Y/Z at X=1/2
        out.append(vals[0]-vals[1])
    return np.array(out),rp[::-1],rq
def s_of_e(e): # S_e=e-cG-F/2 with F=H-2cG  => S_e=e(c)-H/2
    ei=np.linalg.solve(np.vander(c,3,increasing=True),e); S=ei-h/2; return S   # ascending: s2,s1,s0
print('d=0,e=0 check', Delta(0.,s_of_e(np.zeros(3))))
from scipy.optimize import fsolve
for d in (0.1,0.05,0.02):
    e=np.zeros(3)
    for it in range(12):
        D0,rp,rq=Delta(d,s_of_e(e))
        if np.abs(D0).max()<1e-11: break
        J=np.array([(Delta(d,s_of_e(e+1e-5*np.eye(3)[k]))[0]-D0)/1e-5 for k in range(3)]).T
        e=e-np.linalg.solve(J,D0)
    lp=rp/rp[1];lq=rq/rq[1]
    num=np.log(lp[2]/lp[0])+np.log(lq[2]/lq[0])+np.log(lp[0]/lp[1]); den=np.log(lp[2]/lp[0])+np.log(lq[2]/lq[0])+np.log(lq[1]/lq[2])
    print('d',d,'max|Delta| %.1e'%np.abs(D0).max(),'|e|/d %.3f'%(np.abs(e).max()/d),'res p',np.round(lp,4),'res q',np.round(lq,4),'ratio (3.2)',round(num/abs(den),4))
# Lemma 6: derivative of Delta at e=0,d=0
from scipy.integrate import quad as Q1
J=np.array([(Delta(0.,s_of_e(1e-5*np.eye(3)[k]))[0]-Delta(0.,s_of_e(-1e-5*np.eye(3)[k]))[0])/2e-5 for k in range(3)]).T
Gc=np.polynomial.polynomial.polyval(c,g)
k=[-4**(L/l[i])*Q1(lambda X:(X*(1-X))**(L/l[i]-1),0,1)[0]/Gc[i] for i in range(3)]
print('dDelta/de numeric\n',np.round(J,6),'\nformula k_i',np.round(k,6))
