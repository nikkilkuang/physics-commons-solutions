"""Fields on S^3 given by lists of modes (files coef_*.npz); independent of the solver.
z1=sqrt(y)e^{i phi1}, z2=sqrt(x)e^{i phi2}, y=1-x.  mode(m,n,l) = sqrt(2^{|m|+|n|+1}) y^{|m|/2} x^{|n|/2} P_l(2x-1) e^{i(m phi1+n phi2)}, P_l = L2-normalised Jacobi polynomial with weight (1-t)^|m|(1+t)^|n|.
Components in the left-invariant frame E1,E2,E3: Gam, g33, gp=(g11+g22)/2, A3 (real), g3W=g13-i g23, AW=A1-i A2, gWW=g11-g22-2i g12."""
import numpy as np
from math import lgamma,log,exp
NAMES=['Gam','g33','gp','A3','g3W','AW','gWW']
def ortho(al,be,L,t):
    """2-jets (value, d/dx, d^2/dx^2), t=2x-1, of the orthonormal Jacobi polynomials of degree 0..L by the three-term recurrence; array (L+1,3,len(t))"""
    ab=al+be; h0=(ab+1)*log(2)+lgamma(al+1)+lgamma(be+1)-lgamma(ab+2); P=np.zeros((L+1,3,len(t))); P[0,0]=exp(-h0/2)
    b=lambda l: 2/(2*l+ab)*np.sqrt(l*(l+al)*(l+be)*(l+ab)/((2*l+ab-1)*(2*l+ab+1))) if l>1 or ab>0 else 2/(2+ab)*np.sqrt((1+al)*(1+be)/(3+ab))
    a=lambda l: (be*be-al*al)/((2*l+ab)*(2*l+ab+2)) if (l>0 or ab>0) else 0.0
    b1=lambda: 2/(2+ab)*np.sqrt((1+al)*(1+be)/(3+ab))                # l=1, factor (l+ab)/(2l+ab-1)=1 cancelled
    B=lambda l: b1() if l==1 else b(l)
    for l in range(L):
        q,qm=P[l],(P[l-1] if l else 0*P[0]); r=(t-a(l))*q; r[1]+=2*q[0]; r[2]+=4*q[1]; P[l+1]=(r-(B(l)*qm if l else 0))/B(l+1)
    return P
def pw(x,a,sg):
    """2-jet in x of (x)^a (sg=1) or (1-x)^a (sg=-1)"""
    u=x if sg==1 else 1-x; return np.array([u**a,sg*a*u**(a-1),a*(a-1)*u**(a-2)])
def mul(f,g): return np.array([f[0]*g[0],f[1]*g[0]+f[0]*g[1],f[2]*g[0]+2*f[1]*g[1]+f[0]*g[2]])
def evaluate(D,x,p1,p2,names=NAMES):
    """complex 2-jets of the fields at the points: value (N), gradient (3,N), Hessian (3,3,N) in (x,phi1,phi2)"""
    out={}; cache={}; t=2*x-1
    need={}
    for f in names:
        for m,n,l in D[f+'_mnl']: k=(abs(int(m)),abs(int(n))); need[k]=max(need.get(k,0),int(l))
    for (M,N),L in need.items():
        pre=mul(pw(x,M/2,-1),pw(x,N/2,1))*np.sqrt(2.0**(M+N+1)); P=ortho(M,N,L,t); cache[M,N]=np.array([mul(pre,P[l]) for l in range(L+1)])
    for f in names:
        v=np.zeros(len(x),complex); g=np.zeros((3,len(x)),complex); h=np.zeros((3,3,len(x)),complex); grp={}
        for (m,n,l),c in zip(D[f+'_mnl'],D[f+'_c']): grp.setdefault((int(m),int(n)),[]).append((int(l),c))
        for (m,n),L in grp.items():
            F=sum(c*cache[abs(m),abs(n)][l] for l,c in L)*np.exp(1j*(m*p1+n*p2)); im,jn=1j*m,1j*n
            v+=F[0]; g+=np.array([F[1],im*F[0],jn*F[0]]); h+=np.array([[F[2],im*F[1],jn*F[1]],[im*F[1],im*im*F[0],im*jn*F[0]],[jn*F[1],im*jn*F[0],jn*jn*F[0]]])
        out[f]=(v,g,h)
    return out
def real_components(E):
    """real frame components: dict name -> 2-jet"""
    op=lambda fn,*a: tuple(fn(*[z[i] for z in a]) for i in range(3)); r={}
    for f in ('Gam','g33','A3'): r[f]=op(np.real,E[f])
    r['g11']=op(lambda a,b:a.real+b.real/2,E['gp'],E['gWW']); r['g22']=op(lambda a,b:a.real-b.real/2,E['gp'],E['gWW']); r['g12']=op(lambda b:-b.imag/2,E['gWW'])
    r['g13']=op(np.real,E['g3W']); r['g23']=op(lambda a:-a.imag,E['g3W']); r['A1']=op(np.real,E['AW']); r['A2']=op(lambda a:-a.imag,E['AW']); r['imag']=max(abs(E[f][0].imag).max() for f in ('Gam','g33','gp','A3'))
    return r
