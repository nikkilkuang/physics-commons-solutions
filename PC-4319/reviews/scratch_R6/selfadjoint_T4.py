"""Reviewer R6: test of Lemma 3.3 / P = L - Z/2 formally self-adjoint for ARBITRARY symmetric 2-tensors (no staticity) in dimension 4.
Generic metric and generic tensors on T^4 (trigonometric polynomials), FFT derivatives, trapezoidal rule (spectrally accurate).
L k = DEin(k)+3k-1/2 Lie_{div k} g with the formulas printed in Section 3; E = Ein+3g; Z k = -1/2 tr k E + 1/2 <E,k> g."""
import numpy as np, sys
n=int(sys.argv[1]) if len(sys.argv)>1 else 12
amp=float(sys.argv[2]) if len(sys.argv)>2 else 0.03
rng=np.random.default_rng(1); dim=4
x=2*np.pi*np.arange(n)/n; G=np.meshgrid(*[x]*dim,indexing='ij')
kfreq=np.fft.fftfreq(n,1/n); kfreq[n//2]=0 if n%2==0 else kfreq[n//2]
def der(F,i):   # derivative of array F[..., grid] in direction i
    ax=F.ndim-dim+i; sh=[1]*F.ndim; sh[ax]=n
    return np.real(np.fft.ifft(1j*kfreq.reshape(sh)*np.fft.fft(F,axis=ax),axis=ax))
def D(F): return np.stack([der(F,i) for i in range(dim)])     # new first index = derivative index
def rnd(nm=3,kmax=1):
    F=np.zeros([n]*dim)
    for _ in range(nm):
        k=rng.integers(-kmax,kmax+1,dim); F+=rng.normal()*np.cos(sum(k[i]*G[i] for i in range(dim))+rng.uniform(0,6.28))
    return F
def symt(a):
    T=np.zeros([dim,dim]+[n]*dim)
    for i in range(dim):
        for j in range(i,dim): T[i,j]=a*rnd(); T[j,i]=T[i,j]
    return T
g=symt(amp); 
for i in range(dim): g[i,i]+=1.0+0.1*i
gi=np.moveaxis(np.linalg.inv(np.moveaxis(g,(0,1),(-2,-1))),(-2,-1),(0,1)); sq=np.sqrt(np.linalg.det(np.moveaxis(g,(0,1),(-2,-1))))
dg=D(g)                                                       # dg[c,a,b]
low=0.5*(np.einsum('bac...->abc...',dg)+np.einsum('cab...->abc...',dg)-dg)      # low[a,b,c] = Gamma_{a bc}
# careful: Gamma_{a,bc} = 1/2 (d_b g_ac + d_c g_ab - d_a g_bc)
low=0.5*(np.einsum('bac...->abc...',dg)+np.einsum('cab...->abc...',dg)-np.einsum('abc...->abc...',dg))
Gam=np.einsum('ae...,ebc...->abc...',gi,low)
dGam=D(Gam)                                                   # dGam[d,a,b,c]
# Riem^a_{b cd} = d_c Gam^a_db - d_d Gam^a_cb + Gam^a_ce Gam^e_db - Gam^a_de Gam^e_cb ; Ric_bd = Riem^a_{b ad}
Ric=np.einsum('aadb...->bd...',dGam)-np.einsum('daab...->bd...',dGam)+np.einsum('aae...,edb...->bd...',Gam,Gam)-np.einsum('ade...,eab...->bd...',Gam,Gam)
Ric=0.5*(Ric+np.swapaxes(Ric,0,1)); R=np.einsum('ab...,ab...->...',gi,Ric); Ein=Ric-0.5*R*g; E=Ein+3*g
def cov(T):    # covariant derivative of a covariant tensor, derivative index first
    r=T.ndim-dim; out=D(T); let='abcdefgh'[:r]
    for s in range(r):
        idx=let[:s]+'z'+let[s+1:]
        out=out-np.einsum('zy'+let[s]+'...,'+idx+'...->y'+let+'...',Gam,T)
    return out
def tr(k): return np.einsum('ab...,ab...->...',gi,k)
def ip(k,l): return np.einsum('ac...,bd...,ab...,cd...->...',gi,gi,k,l)
def integ(F): return np.mean(F*sq)*(2*np.pi)**dim
def L(k):
    dk=cov(k); ddk=cov(dk)           # ddk[m,l,i,j] = nabla_m nabla_l k_ij
    Lap=np.einsum('ml...,mlij...->ij...',gi,ddk)
    t=tr(k); Ht=cov(cov(t)) ; Ht=0.5*(Ht+np.swapaxes(Ht,0,1))
    A=np.einsum('lm...,mijl...->ij...',gi,ddk)         # nabla^l nabla_i k_jl
    DRic=0.5*(-Lap-Ht+A+np.swapaxes(A,0,1))
    dv=np.einsum('il...,lij...->j...',gi,dk); cdv=cov(dv)
    divdiv=np.einsum('ij...,ij...->...',gi,cdv); Lt=np.einsum('ij...,ij...->...',gi,Ht)
    DR=-Lt+divdiv-ip(Ric,k)
    return DRic-0.5*DR*g-0.5*R*k+3*k-0.5*(cdv+np.swapaxes(cdv,0,1))
def Z(k): return -0.5*tr(k)*E+0.5*ip(E,k)*g
k1,k2=symt(1.0),symt(1.0)
L1,L2,Z1,Z2=L(k1),L(k2),Z(k1),Z(k2)
a=integ(ip(L1,k2)); b=integ(ip(k1,L2)); z=integ(ip(Z1,k2)); z2=integ(ip(Z2,k1))
nrm=np.sqrt(integ(ip(k1,k1))*integ(ip(k2,k2)))
print(f'n={n} amp={amp}: <Lk1,k2>={a:.10f}  <k1,Lk2>={b:.10f}  difference={a-b:.10f}  <Zk1,k2>={z:.10f}  defect of Lemma 3.3={(a-b-z)/nrm:.2e} (relative to |k1||k2|={nrm:.1f})')
print(f'   antisymmetry of Z: <Zk1,k2>+<k1,Zk2>={(z+z2)/nrm:.2e};  P self-adjoint: {( (a-0.5*z)-(b-0.5*z2) )/nrm:.2e};  size of asymmetry of L: {(a-b)/nrm:.3e}')
print('   sup|Ein|=%.2f, dependence on the first coordinate (non-static): sup|d_0 k1|=%.2f'%(np.abs(Ein).max(),np.abs(der(k1,0)).max()))
