"""Referee's check, global version of mi_cut_form.py.
Claim: with ALL zeros z_0(t),z_1(t),... of N_I(.,t) (numbered so that z_k=k-t+o(1)),
   Phi(s,t) := N_I(s,t) / [ tau * prod_{k>=0}(s-z_k(t)) * prod_{k>=1} (-1/k) e^{(s+t)/k} ]      (tau=t+1/2)
is an entire zero-free function of (s,t), Phi=exp(a(t)+b(t)s).   If so,
   N_I = (t+1/2)(s-f_0) Phi * prod_{k>=1} (s-f_k) * (-1/k)e^{(s+t)/k}
is the canonical form (6.7) of [GJ] as printed, on all of C x C, with A_0=t+1/2, A_n=1 (n>=1), whatever cuts are used for the branches f_n."""
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, mpmath as mp
mp.mp.dps=25; G=float(mp.euler)
def zeros(t,n=300):
    A=1.25*np.eye(n)-0.5*(np.eye(n,k=1)+np.eye(n,k=-1)); A[-1,-1]=1; g=0.5**np.arange(n); tau=t+0.5
    K=np.zeros((n+1,n+1),complex); K[0,0]=-0.5-1/tau; K[0,1:]=-1.5/tau*g; K[1:,0]=-0.5*g; K[1:,1:]=np.diag(np.arange(1,n+1)-t)
    Ci=np.eye(n+1); Ci[1:,1:]=A/0.75
    e=np.linalg.eigvals(Ci@K); return e[np.argsort(e.real)]
def NIG(s,t):
    q=mp.mpf(1)/4; w=s+t
    return ((s+.5)*(t+.5)+1)*mp.hyp2f1(-s,-t,1-w,q)+3*q*mp.hyp2f1(1-s,1-t,2-w,q)/(1-w)
def Phi(S,t,KK=(45,90)):
    e=zeros(t); tau=t+0.5; out=[]
    if abs(tau)<0.05: i0=np.argmin(np.abs(e+1/tau+1.5)); e=np.concatenate([[e[i0]],np.delete(e,i0)])      # the zero near -1/tau-3/2 first
    for K in KK: 
        z=e[:K+1]; assert abs(z[-1]-(K-t))<0.3 and abs(e[K+1]-(K+1-t))<0.3,(t,z[-1],K-t)
    for s in S:
        v=[]
        for K in KK:
            k=np.arange(1,K+1); z=e[:K+1]; v.append(np.prod((s-z[1:])/(s-k+t))*(s-z[0]))
        p=2*v[1]-v[0]; w=s+t; out.append(complex(NIG(mp.mpc(s),mp.mpc(t)))*np.exp(-G*w)/(tau*p))
    return np.array(out)
S=np.array([-0.7+0.3j,0.3+0.3j,1.3+0.3j,-3.1-0.4j])
print("Phi=exp(a+bs)?  Phi(s)Phi(s+2)/Phi(s+1)^2-1 at some t:", ["%.1e"%abs(p[0]*p[2]/p[1]**2-1) for p in (Phi(S,t) for t in (-0.5+0.01j,-0.52+0.001j,-1.7+0.6j,0.8+1.1j,-3.3+0.2j))])
for r,M in ((0.0995,24),(0.9,32),(2.3,40),(4.4,64)):
    th=2*np.pi*(np.arange(M)+0.5)/M; V=np.array([Phi(S,-0.5+r*np.exp(1j*a)) for a in th])
    for i,s in enumerate(S[[0,3]]):
        v=V[:,[0,3][i]]; c=np.array([np.mean(v*np.exp(-1j*m*th)) for m in range(-6,3)])
        t1=-0.5+0.6*r*np.exp(2.2j); z=t1+0.5; cau=np.mean(v*r*np.exp(1j*th)/(r*np.exp(1j*th)-z)); d=Phi([s],t1)[0]
        w=np.sum(np.angle(np.roll(v,-1)/v))/(2*np.pi)
        print("circle |t+1/2|=%.4f s=%s: |Laurent c_m| r^m, m=-6..-1: %s; m=0: %.3f; winding number of Phi on the circle %.3f; Cauchy value/direct-1 at t=%s: %.1e"%(r,s," ".join("%.0e"%abs(x) for x in c[:6]),abs(c[6]),w,np.round(t1,3),abs(cau/d-1)))
# partial products of (6.7) with the branches chosen by continuity from t>-1/2 : |P_K/N-1| for t close to -1/2, also ON the cut J_7=[-0.60169,-0.59737]
print("max over s of |P_K/N_I-1| (P_K = product of the first K+1 factors of (6.7), one-sided values on the cut):")
for t in (-0.5+1e-3j,-0.5+0.02*np.exp(3.1j),-0.5995+1e-12j,-0.5995-1e-12j,-0.55+1e-12j):
    e=zeros(t); tau=t+0.5; row=[]
    ph=Phi(S,t)
    for K in (12,25,50,100):
        # f_0 = zero of largest imaginary part in modulus / nearest to -1/tau-3/2 ; the other ones = lattice zeros k=1..K
        i0=np.argmin(np.abs(e+1/tau+1.5)); f0=e[i0]; r=np.delete(e,i0)[:K]; k=np.arange(1,K+1); m=0
        for s,p in zip(S,ph):
            P=tau*(s-f0)*p*np.prod((s-r)*(-1/k)*np.exp((s+t)/k)); w=s+t; N=complex(NIG(mp.mpc(s),mp.mpc(t))*mp.rgamma(1-w)); m=max(m,abs(P/N-1))
        row.append("%.3f"%m)
    print("  t=%s f_0=%s: K=12,25,50,100: %s"%(np.round(t,6),np.round(f0,4),", ".join(row)))
