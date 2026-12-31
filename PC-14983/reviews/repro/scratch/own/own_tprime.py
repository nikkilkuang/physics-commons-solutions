# Independent check of the column "ratio at T', eps=0.04/0.02/0.01" of table 1 of 6.4. No author code imported; same recipe (start: double eye + tilted second parabola,
# minimal-norm Newton for the nine gaps at the middle abscissae), but own field, own series start on the separatrices (order 10), own Newton loop.
import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[v]='1'
import numpy as np, time
from math import log,comb,sqrt
from multiprocessing import Pool
from scipy.integrate import solve_ivp
c=[-1.0,0.3,1.4]; l=[3.,1.,4.]
MX=[(0,0),(1,0),(2,0),(3,0),(0,1),(1,1)]; MY=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]
R1=({(5,0):.7,(3,1):-1.1,(1,2):.9},{(6,0):-.8,(4,1):.6,(2,2):1.2,(0,3):-.7}); R2=({(6,0):-.5,(0,3):.8,(2,2):.4},{(7,0):.9,(1,3):-.6,(3,2):.5})
def add(D,m,v): D[m]=D.get(m,0.)+v
def mul(A,B):
    R={}
    for (a,b),u in A.items():
        for (p,q),v in B.items(): add(R,(a+p,b+q),u*v)
    return R
def parab(eps):          # y - g_i(x), g_i=c_i(x^2-x), g_2 tilted by eps(2x-1); returned as coefficient lists of g_i
    g=[[0.,-ci,ci] for ci in c]; g[1][0]-=eps; g[1][1]+=2*eps; return g
def threeparab(g):       # sum_i l_i prod_{j!=i}(y-g_j) (1,g_i')
    f=[{(0,1):1.,(0,0):-h[0],(1,0):-h[1],(2,0):-h[2]} for h in g]; P={};Q={}
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]; w=mul(f[j],f[k])
        for m,v in w.items(): add(P,m,l[i]*v)
        for m,v in mul(w,{(0,0):g[i][1],(1,0):2*g[i][2]}).items(): add(Q,m,l[i]*v)
    return P,Q
P00,Q00=threeparab([[0.,0.,ci] for ci in c])          # v* itself
def dbeta(eps):
    A=threeparab(parab(eps)); B=threeparab(parab(0.)); return np.array([A[0].get(m,0.)-B[0].get(m,0.) for m in MX]+[A[1].get(m,0.)-B[1].get(m,0.) for m in MY])
def field(beta,d):
    P,Q=dict(P00),dict(Q00)
    for m,v in zip(MX,beta[:6]): add(P,m,v)
    for m,v in zip(MY,beta[6:]): add(Q,m,v)
    for f,r in ((d,R1),(d*d,R2)):
        for m,v in r[0].items(): add(P,m,f*v)
        for m,v in r[1].items(): add(Q,m,f*v)
    return P,Q
def ev(D,x,y): return sum(v*x**a*y**b for (a,b),v in D.items())
def dx(D): return {(a-1,b):a*v for (a,b),v in D.items() if a}
def dy(D): return {(a,b-1):b*v for (a,b),v in D.items() if b}
def shift(D,x0,y0):
    r={}
    for (a,b),v in D.items():
        for i in range(a+1):
            for j in range(b+1): add(r,(i,j),v*comb(a,i)*comb(b,j)*x0**(a-i)*y0**(b-j))
    return r
def saddle(P,Q,x,y):
    J=[dx(P),dy(P),dx(Q),dy(Q)]
    for _ in range(40):
        a,b=ev(P,x,y),ev(Q,x,y); A,B,C,D=[ev(j,x,y) for j in J]; e=A*D-B*C; sx,sy=(D*a-B*b)/e,(A*b-C*a)/e; x-=sx;y-=sy
        if abs(sx)+abs(sy)<1e-15: break
    A,B,C,D=[ev(j,x,y) for j in J]; T=A+D; R=sqrt(T*T/4-(A*D-B*C)); return x,y,A,B,T/2-R,T/2+R
def sep(Pn,Qn,m,N=10):
    co=[0.,m]+[0.]*(N-1); K=N+2
    def ser(D,Y):
        y=np.zeros(K); y[:N+1]=Y; pw=[np.eye(K)[0]]; out=np.zeros(K)
        for b in range(3): pw.append(np.convolve(pw[-1],y)[:K])
        for (a,b),v in D.items():
            if a<K: out[a:]+=v*pw[b][:K-a]
        return out
    for k in range(2,N+1):
        def res(t):
            Y=co[:]; Y[k]=t; dY=np.array([(i+1)*Y[i+1] if i+1<=N else 0. for i in range(K)]); return (ser(Qn,Y)-np.convolve(ser(Pn,Y),dY)[:K])[k]
        co[k]=-res(0.)/(Qn[(0,1)]-Pn[(0,1)]*m-k*(Pn[(1,0)]+Pn[(0,1)]*m))      # the equation of order k is linear in a_k with this coefficient
    return co
EDG=[('S1','M'),('S1',"I'"),('S2',"I'"),('M','I'),("I'",'I'),("I'","M'"),('I','S1'),('I','S2'),("M'",'S2')]
def gaps(beta,d,V):
    P,Q=field(beta,d); S={v:saddle(P,Q,*V[v]) for v in V}; g=[]
    f=lambda x,y: ev(Q,x,y[0])/ev(P,x,y[0])
    for a,b in EDG:
        xm=(S[a][0]+S[b][0])/2; e=[]
        for v,mu in ((a,S[a][5]),(b,S[b][4])):
            x,y,A,B=S[v][:4]; m=(mu-A)/B; co=sep(shift(P,x,y),shift(Q,x,y),m); r=min(abs(S[w][0]-x)+abs(S[w][1]-y) for w in S if w!=v); h=np.sign(xm-x)*min(0.02*abs(xm-x),0.08*r);   # inside the disc of convergence
            Y0=y+sum(q*h**k for k,q in enumerate(co))
            e.append(solve_ivp(f,(x+h,xm),[Y0],rtol=1e-11,atol=1e-14,method='DOP853').y[0,-1])
        g.append(e[0]-e[1])
    return np.array(g),S
def case(arg):
    d,eps=arg; beta=np.load('reviews/repro/scratch/ptmp/T_beta_%g.npy'%d)+dbeta(eps); g=parab(eps); V={}
    for (i,j),(n0,n1) in (((0,1),('M',"I'")),((0,2),('S1','S2')),((1,2),('I',"M'"))):
        r=np.sort(np.roots([g[i][k]-g[j][k] for k in (2,1,0)]).real)
        for n,x in zip((n0,n1),r): V[n]=(x,g[i][0]+g[i][1]*x+g[i][2]*x*x)
    hist=[];J=None
    for it in range(12):
        F,S=gaps(beta,d,V); hist.append(abs(F).max())
        if hist[-1]<3e-12: break
        if it in (0,2): h=1e-6*eps; J=np.array([(gaps(beta+h*e,d,V)[0]-gaps(beta-h*e,d,V)[0])/(2*h) for e in np.eye(15)]).T
        beta=beta+np.linalg.lstsq(J,-F,rcond=1e-12)[0]
    a={v:log(-S[v][4]/S[v][5]) for v in S}
    return d,eps,hist[0],hist[-1],{v:-S[v][4]/S[v][5] for v in S},(a['S1']+a['S2']+a['M'])/-(a['S1']+a['S2']+a["M'"])
if __name__=='__main__':
    t=time.time()
    with Pool(9) as p: R=p.map(case,[(d,e) for d in (0.1,0.05,0.02) for e in (0.04,0.02,0.01)],chunksize=1)
    for d,e,h0,h1,L,r in R: print('d=%.2f eps=%.2f  max gap %.0e->%.0e  %s  ratio %.4f'%(d,e,h0,h1,'  '.join('%s %.4f'%(v,L[v]) for v in ('M','S1','I',"I'",'S2',"M'")),r))
    print('time %.0f s'%(time.time()-t))
