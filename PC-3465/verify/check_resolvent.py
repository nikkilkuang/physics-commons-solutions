"""Numerical test of the resolvent estimate (3.4), the technical core of Prop. 3.2 (and so of the analyticity of smooth horizons, Prop. 3.3).
 L(p)=X^2/2-(2/3)(Y-1)p T p(Y-1), Y=p^2+A, X=Y^2-d GG'' d-p^2, on axisymmetric functions (Legendre-Galerkin matrices of size M, a!=b allowed).
 For windows [tau,tau+1] the script finds the line Re p=tau' with the smallest value of C(tau')=max_y ||(|p|^2-A)^4 L(p)^{-1}|| / tau'^4 (operator norm on L^2) and compares with the worst line of the window.
 Claim (3.4): the best values stay bounded for tau->infinity; the worst ones do not, because roots of L(p) lie on some lines."""
import numpy as np,sys
from numpy.polynomial import legendre as Lg
def setup(a,b,M):
    x,w=Lg.leggauss(M+8); V=np.array([np.sqrt((2*l+1)/2)*Lg.legval(x,np.eye(M)[l]) for l in range(M)]); l=np.arange(M)
    dV=np.zeros_like(V)                    # derivative by recursion P'_{l+1}=P'_{l-1}+(2l+1)P_l
    P=V/np.sqrt((2*l+1)/2)[:,None]; d=np.zeros_like(P)
    for i in range(1,M): d[i]=(d[i-2] if i>1 else 0)+(2*i-1)*P[i-1]
    dV=d*np.sqrt((2*l+1)/2)[:,None]
    G=(1-x*x)*((1+x)*a+(1-x)*b)/2; G2=-(a+b)-3*(a-b)*x; q=lambda f,B: (B*(f*w))@B.T
    return -q(G,dV),-q(G*G2,dV),q(1-G2,V)
def cnorm(p,A,C,T,m):
    M=len(A); I=np.eye(M); Y=p*p*I+A; X=Y@Y-C-p*p*I; Y1=Y-I; L=X@X/2-(2/3)*p*p*Y1@T@Y1; R=np.linalg.matrix_power(abs(p)**2*I-A,4)
    # truncated operator: right scaling by the diagonal part of R keeps the matrices well conditioned
    lam,U=np.linalg.eigh(-A); S=(abs(p)**2+lam)**-4.; B=(L@U)*S[None,:]; return 1/np.linalg.svd(B[:m],compute_uv=False)[-1]
if __name__=='__main__':
    ok=True
    for a,b in ((.3,.2),(1/6,1/6),(.45,.24)):
        best=[]; worst=[]; W=(2,4,8,16,24)
        for tau in W:
            M=int(3.2*(tau+1)/np.sqrt(min(a,b)))+30; A,C,T=setup(a,b,M); r=[]
            for tp in tau+(np.arange(12)+.5)/12:
                ys=np.concatenate([np.linspace(0,4,25),np.geomspace(4.3,6*tau+10,14)]); r.append(max(cnorm(complex(tp,y),A,C,T,M) for y in ys)/tp**4)
            best.append(min(r)); worst.append(max(r))
        print('a=%.4f b=%.4f  tau:'%(a,b),W,'\n   best line of the window:',' '.join('%.3g'%x for x in best),'\n   worst sampled line     :',' '.join('%.3g'%x for x in worst),flush=True); ok&=max(best)<100
    print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
