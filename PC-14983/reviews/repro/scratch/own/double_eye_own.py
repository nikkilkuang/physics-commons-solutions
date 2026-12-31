# Own evaluation of the double eye found by my run of check_double_eye.py (redirected copy). Own field evaluation, own residues (partial fractions), own gap test
# on a different section (X=0.3) with a different start (power series of the separatrix in the slope variable, order 12). Field data (R1,R2,c,l) retyped from 6.4/program.
import numpy as np
from math import log
from scipy.integrate import solve_ivp
c=[-1.0,0.3,1.4]; l=[3.,1.,4.]
def addto(D,m,v): D[m]=D.get(m,0.)+v
def base():
    P={};Q={}
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]
        for (a,b),v in (((0,2),1.),((2,1),-(c[j]+c[k])),((4,0),c[j]*c[k])):
            addto(P,(a,b),l[i]*v); addto(Q,(a+1,b),2*c[i]*l[i]*v)
    return P,Q
MX=[(0,0),(1,0),(2,0),(3,0),(0,1),(1,1)]; MY=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
R1=({(5,0):.7,(3,1):-1.1,(1,2):.9},{(6,0):-.8,(4,1):.6,(2,2):1.2,(0,3):-.7}); R2=({(6,0):-.5,(0,3):.8,(2,2):.4},{(7,0):.9,(1,3):-.6,(3,2):.5})
for r,g in ((R1,4),(R2,5)): assert all(a+2*b-1==g for a,b in r[0]) and all(a+2*b-2==g for a,b in r[1])
print('R1 has degree 4, R2 degree 5: yes')
def field(beta,d):
    P,Q=base()
    for m,v in zip(MX,beta[:6]): addto(P,m,v)
    for m,v in zip(MY,beta[6:]): addto(Q,m,v)
    for f,r in ((d,R1),(d*d,R2)):
        for m,v in r[0].items(): addto(P,m,f*v)
        for m,v in r[1].items(): addto(Q,m,f*v)
    return P,Q
ev=lambda D,x,y: sum(v*x**a*y**b for (a,b),v in D.items())
def shift(D,x0):        # polynomial in (x-x0,y)
    from math import comb
    r={}
    for (a,b),v in D.items():
        for k in range(a+1): addto(r,(k,b),v*comb(a,k)*x0**(a-k))
    return r
def residues(P,Q):      # quadratic parts of the shifted field; slopes m with Q2(1,m)=m P2(1,m); l_i=P2(1,m_i)/prod(m_i-m_j)
    g=lambda D:[D.get((2,0),0),D.get((1,1),0),D.get((0,2),0)]; p,q=g(P),g(Q)
    s=np.sort(np.roots([-p[2],q[2]-p[1],q[1]-p[0],q[0]]).real); return s,[ (p[0]+p[1]*m+p[2]*m*m)/np.prod([m-w for w in s if w!=m]) for m in s]
def sep(Pn,Qn,m,sgn,N=12):   # y=x*(m+a1 x+a2 x^2+...) separatrix of the shifted field, solved order by order numerically in series arithmetic
    co=[0.,m]+[0.]*(N-1)
    def series(D,Y):
        out=np.zeros(N+3); pw=[np.zeros(N+3) for _ in range(5)]; pw[0][0]=1.; y=np.zeros(N+3); y[:N+1]=Y[:N+1]
        for b in range(1,5): pw[b]=np.convolve(pw[b-1],y)[:N+3]
        for (a,b),v in D.items():
            if a<N+3: out[a:]+=v*pw[b][:N+3-a]
        return out
    for k in range(2,N+1):
        def res(t):
            Y=co[:]; Y[k]=t; dY=np.array([(i+1)*Y[i+1] if i+1<=N else 0. for i in range(N+3)]); return (series(Qn,Y)-np.convolve(series(Pn,Y),dY)[:N+3])[k+1]
        r0,r1=res(0.),res(1.); co[k]=-r0/(r1-r0)
    return co
rows=[]
for d in (0.02,0.05,0.1):
    beta=np.load('reviews/repro/scratch/ptmp/T_beta_%g.npy'%d); P,Q=field(beta,d); data={}
    jets=max(abs(shift(D,x0).get(m,0.)) for D in (P,Q) for x0 in (0.,1.) for m in ((0,0),(1,0),(0,1)))
    for nm,x0 in (('p',0.),('q',1.)): data[nm]=(shift(P,x0),shift(Q,x0))
    sp,rp=residues(*data['p']); sq,rq=residues(*data['q']); sp,rp=sp[::-1],rp[::-1]          # slope at p is -c_i
    gaps=[]
    for i in range(3):
        ends=[]
        for (Pn,Qn),x0,m,sg in ((data['p'],0.,sp[i],1),(data['q'],1.,sq[i],-1)):
            co=sep(Pn,Qn,m,sg); h=0.01*sg; y=sum(a*h**k for k,a in enumerate(co)); f=lambda x,y: ev(Q,x,y[0])/ev(P,x,y[0])
            ends.append(solve_ivp(f,(x0+h,0.3),[y],rtol=1e-12,atol=1e-15,method='DOP853').y[0,-1])
        gaps.append(ends[0]-ends[1])
    lp=[v/rp[1] for v in rp]; lq=[v/rq[1] for v in rq]
    ratio=log(lq[2]/lq[0]*lp[2]/lp[0]*lp[0]/lp[1])/-log(lq[2]/lq[0]*lp[2]/lp[0]*lq[1]/lq[2])
    E=[]
    P2,Q2=data['p']
    for ci,li in zip(c,range(3)):   # e_i = S_e(c_i)+c_i G(c_i), S from the quadratic part of Q at p in the variable c=-y/x
        G=sum(l[a]*np.prod([ci-c[b] for b in range(3) if b!=a]) for a in range(3)); E.append(Q2[(2,0)]-Q2[(1,1)]*ci+Q2[(0,2)]*ci*ci+ci*G)
    print('d=%.2f  max |1-jet|=%.1e  gaps at X=0.3: %s  residues p %.3f %.3f  q %.3f %.3f  limit ratio %.4f  max|e|/d=%.3f'%(d,jets,' '.join('%.1e'%g for g in gaps),lp[0],lp[2],lq[0],lq[2],ratio,max(map(abs,E))/d))
