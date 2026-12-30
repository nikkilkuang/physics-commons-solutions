"""Direct test of the representation formula (7.2) (Prop. 7.3, and with it (I2)): the time evolution against the inverse Fourier transform of R(w)f, with absolute normalisation.
Data (Psi, d_tau Psi) = (Psi_0, 0) at tau = 0, Psi_0 = exp(-((X-1/2)/0.07)^2) times the lowest harmonic. With the sharp cut-off tau > 0 the source is
f = -i w (tt+sin^2) Psi_0 + tX d_X Psi_0 + (t1-2is cos) Psi_0 (coefficients: evolve.py). To avoid the slow decay in w both sides are averaged in time with the Gaussian of
standard deviation 1, that is exp(-w^2/2) on the frequency side; the averages at tau >= 10 do not see tau = 0.
Frequency side: the radial columns of radial.py for the levels of the same truncated angular matrix, so both sides solve the same equation; Gauss-Legendre in w on panels that
shrink geometrically (down to 1e-10) towards w = 0 and w = m/2. Observers: X = 0.05 and X = 0.95 (outside the support of the data), and H+ itself for s = +1.
Printed: |time side|, |frequency side - time side| / |time side| (Nl components together).   usage: test_representation.py s m [N Nl nodes]"""
import sys
from evolve import *
from radial import column
s,m=int(sys.argv[1]),int(sys.argv[2]); N=int(sys.argv[3]) if len(sys.argv)>3 else 160; Nl=int(sys.argv[4]) if len(sys.argv)>4 else 3; ng=int(sys.argv[5]) if len(sys.argv)>5 else 14
taus=[10.,20.,40.,80.]; prof=lambda X: np.exp(-((X-.5)/.07)**2); Xo=[0.05,0.95]
# time side
P=build(s,m,N,Nl); n=P['n']; X=P['X']; U=np.zeros((2,n,Nl),complex); U[0,:,0]=prof(X); U=U.reshape(-1); dt=.2; E=powers(P['L'],dt,0)[0]
bw=np.ones(n); bw[0]=bw[-1]=.5; bw=bw*(-1.0)**np.arange(n)                       # barycentric interpolation to the observers
def at(v,x0):
    if x0==0: return v[0]
    q=bw/(x0-X); return q@v/q.sum()
obs=([0.0] if s==1 else [])+Xo; nt=int(round((taus[-1]+9)/dt)); hist=np.zeros((nt+1,len(obs),Nl),complex)
for i in range(nt+1):
    V=U.reshape(2,n,Nl)[0]; hist[i]=[at(V,x0) for x0 in obs]; U=E@U
t=dt*np.arange(nt+1); g=lambda T: dt*np.exp(-(t-T)**2/2)/np.sqrt(2*np.pi); left=[np.tensordot(g(T),hist,(0,0)) for T in taus]
# frequency side
Nq=360; Xq,Dq=cheb(Nq); wt=clencurt(Nq); fs,_=coefficients(s,m); L,C=cosmatrix(s,m,Nl); _,C2=cosmatrix(s,m,Nl+1); S2=np.eye(Nl)-(C2@C2)[:Nl,:Nl]
U0=np.zeros((Nq+1,Nl),complex); U0[:,0]=prof(Xq); J=np.where(prof(Xq)>1e-17)[0]; J=J[(J>0)&(J<Nq)]
tt,tX,_,t1,_,_=[h(Xq) for h in fs]; dU=Dq@U0; xj=Xq[J]/(1-Xq[J]); xo=np.array([q/(1-q) for q in Xo]); ys=np.log(np.concatenate([xo[:1],xj,xo[1:]]))
hh=lambda x: 2*np.log(x)-2/x-x-4*np.log(1+x); gauge=lambda x,w: x**(.5-s)/(1+x)*np.exp(-1j*m/x-1j*w*hh(x)); qw=wt[J]/(Xq[J]*(1-Xq[J]))
F0=(tX[:,None]*dU+t1[:,None]*U0-2j*s*(U0@C))[J]; F1=(tt[:,None]*U0+U0@S2)[J]
def hat(w):
    A=np.diag((L+.5)**2)+w*w*S2+2*s*w*C-2*m*w*np.eye(Nl); e,V=np.linalg.eigh(A); out=np.zeros((len(obs),Nl),complex); src=(F0-1j*w*F1)@V*(qw*gauge(xj,w))[:,None]
    for k in range(Nl):
        NN=1+L[k]+abs(w); uL,dL,_=column('H',s,m,w,e[k],ys,NN); uR,dR,_=column('I',s,m,w,e[k],ys,NN); i=len(ys)//2; W=uL[i]*dR[i]-dL[i]*uR[i]
        a=(uR[1:-1]*src[:,k]).sum()/W; b=(uL[1:-1]*src[:,k]).sum()/W
        val=([a] if s==1 else [])+[a*uL[0]/gauge(xo[0],w),b*uR[-1]/gauge(xo[1],w)]; out+=np.outer(val,V[:,k])
    return out
crit=sorted({0.0,m/2}); W0=6.5; edges=set()
for c in crit:
    for sg in (1,-1): edges|={c+sg*.25*2.0**-j for j in range(0,32)}
base=np.arange(-W0,W0+.01,.25); edges|={b for b in base if min(abs(b-c) for c in crit)>.2}; edges=np.array(sorted(edges)); edges=edges[np.concatenate([[True],np.diff(edges)>1e-13])]
gx,gw=np.polynomial.legendre.leggauss(ng); right=[np.zeros((len(obs),Nl),complex) for _ in taus]; cnt=0
for a,b in zip(edges[:-1],edges[1:]):
    if any(abs((a+b)/2-c)<1e-10 for c in crit): continue                            # the panel of length about 2e-10 around a threshold
    for x,w_ in zip(gx,gw):
        w=(a+b)/2+(b-a)/2*x; h=hat(w)*np.exp(-w*w/2)*w_*(b-a)/2/(2*np.pi); cnt+=1
        for j,T in enumerate(taus): right[j]+=np.exp(-1j*w*T)*h
worst=0.
print('s=%+d m=%d N=%d Nl=%d, %d frequencies, %d nodes per panel'%(s,m,N,Nl,cnt,ng))
for j,T in enumerate(taus):
    r=[]
    for o,x0 in enumerate(obs):
        nm=np.linalg.norm(left[j][o]); df=np.linalg.norm(right[j][o]-left[j][o])/nm; worst=max(worst,df); r.append('X=%.2f: %.6e  %.1e'%(x0,nm,df))
    print('tau=%3d   '%T+'   '.join(r),flush=True)
print('largest relative difference %.1e'%worst)
