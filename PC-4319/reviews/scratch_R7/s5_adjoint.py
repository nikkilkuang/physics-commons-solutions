# Own spectral check on the flat torus T^3 x R_tau (static, periodic, no boundary) for a GENERAL background metric:
#  (i) F(g)=Ein(g)+3g-1/2 Lie_{W(g)}g has linearisation (3.2) at g~;  (ii) Lemma 3.3 with Z k=-1/2 tr k E+1/2<E,k>g~ ;
#  (iii) scaling statement used in Lemma 7.1 and Case C;  (iv) first variation D S(k)=-int<Ein+3g,k>;  (v) div(Ein)=0 as code test.
import numpy as np
n=20; rng=np.random.default_rng(3)
x1=2*np.pi*np.arange(n)/n; XX=np.array(np.meshgrid(x1,x1,x1,indexing='ij'))
K=np.fft.fftfreq(n,1/n); KK=np.array(np.meshgrid(K,K,K,indexing='ij')); KK[np.abs(KK)==n/2]=0
def d(f):  # returns array with new FIRST axis of length 4 (d_tau=0)
    F=np.fft.fftn(f,axes=(-3,-2,-1)); out=np.zeros((4,)+f.shape)
    for i in range(3): out[i+1]=np.real(np.fft.ifftn(1j*KK[i]*F,axes=(-3,-2,-1)))
    return out
def trig(amp,kmax=1):
    f=np.zeros((n,n,n))
    for _ in range(4):
        k=rng.integers(-kmax,kmax+1,3); f+=amp*rng.normal()*np.cos(np.tensordot(k,XX,1)+rng.uniform(0,6.28))
    return f
def static_sym(amp,base=None):
    T=np.zeros((4,4,n,n,n))
    T[0,0]=trig(amp)
    for i in range(1,4):
        for j in range(i,4): T[i,j]=trig(amp); T[j,i]=T[i,j]
    if base is not None: T+=base[:,:,None,None,None]
    return T
def inv(g): return np.moveaxis(np.linalg.inv(np.moveaxis(g,(0,1),(-2,-1))),(-2,-1),(0,1))
def det(g): return np.linalg.det(np.moveaxis(g,(0,1),(-2,-1)))
E=lambda s,*a: np.einsum(s,*a,optimize=True)
def chris(g):
    gi=inv(g); dg=d(g) # dg[c,a,b]
    Gl=0.5*(E('cab...->abc...',dg)+E('bac...->abc...',dg)-E('abc...->abc...',dg))
    # Gl[a,b,c]=1/2(d_c g_ab + d_b g_ac - d_a g_bc)
    return E('ad...,dbc...->abc...',gi,Gl),gi
def ricci(g):
    G,gi=chris(g); dG=d(G)
    R=E('aabc...->bc...',dG)-E('caba...->bc...',dG)+E('aad...,dbc...->bc...',G,G)-E('acd...,dba...->bc...',G,G)
    return R,gi,G
def ein(g):
    R,gi,G=ricci(g); s=E('ab...,ab...->...',gi,R); return R-0.5*s*g,R,s,gi,G
def cov1(w,G): return d(w)-E('dab...,d...->ba...',G,w)          # [b,a]=nabla_b w_a
def cov2(T,G):                                                    # [c,a,b]=nabla_c T_ab
    return d(T)-E('dac...,db...->cab...',G,T)-E('dbc...,ad...->cab...',G,T)
def lie(w,G): D=cov1(w,G); return D+E('ba...->ab...',D)
def F(g,gt,Gt,gti):
    e,_,_,_,G=ein(g); W=E('ik...,ikj...->j...',gti,cov2(g,Gt)); return e+3*g-0.5*lie(W,G)
def cov3(T,G):
    return d(T)-E('eac...,ebk...->cabk...',G,T)-E('ebc...,aek...->cabk...',G,T)-E('ekc...,abe...->cabk...',G,T)
gt=static_sym(0.04,np.diag([1.3,1.0,0.9,1.1])); Et,Rt,st,gti,Gt=ein(gt); vol=np.sqrt(det(gt))
print('min eigenvalue of background:',np.linalg.eigvalsh(np.moveaxis(gt,(0,1),(-2,-1))).min())
divE=E('ca...,cab...->b...',gti,cov2(Et,Gt)); print('code test |div Ein|:',abs(divE).max(),' |Ein+3g| max:',abs(Et+3*gt).max())
def Lop(k):
    # (3.2) with the printed DRic, DR
    D1=cov2(k,Gt); D2=cov3(D1,Gt)       # D2[e,c,a,b]=nabla_e nabla_c k_ab
    tr=E('ab...,ab...->...',gti,k); Htr=cov1(d(tr),Gt)
    DR=0.5*(-E('ec...,ecab...->ab...',gti,D2)-Htr+E('le...,eajl...->aj...',gti,E('eabc...->eabc...',D2))+E('le...,ebal...->ab...',gti,D2))
    # term nabla^l nabla_i k_jl : gti^{le} D2[e,i,j,l]
    Ri=E('ab...,cd...,bd...->ac...',gti,gti,Rt)
    lap=E('ec...,ec...->...',gti,Htr); dv=E('ca...,cab...->b...',gti,D1); dd=E('ab...,ab...->...',gti,cov1(dv,Gt))
    ric_k=E('ac...,bd...,ab...,cd...->...',gti,gti,Rt,k)
    DS=-lap+dd-ric_k
    return DR-0.5*DS*gt-0.5*st*k+3*k-0.5*lie(dv,Gt),DR,DS
k1,k2=static_sym(0.3),static_sym(0.3)
L1,DR1,DS1=Lop(k1); L2,_,_=Lop(k2)
for eps in (1e-3,5e-4):
    num=(F(gt+eps*k1,gt,Gt,gti)-F(gt-eps*k1,gt,Gt,gti))/(2*eps); print('eps',eps,'|dF-L k|/|Lk| =',abs(num-L1).max()/abs(L1).max())
ip=lambda S,T:(E('ac...,bd...,ab...,cd...->...',gti,gti,S,T)*vol).sum()/n**3
Ef=Et+3*gt
Z=lambda k:-0.5*E('ab...,ab...->...',gti,k)*Ef+0.5*E('ac...,bd...,ab...,cd...->...',gti,gti,Ef,k)*gt
print('<Lk1,k2>-<k1,Lk2> =',ip(L1,k2)-ip(k1,L2),'  <Zk1,k2> =',ip(Z(k1),k2),'  (size <Lk1,k2>:',ip(L1,k2),')')
S=lambda g:(ein(g)[2]-6)*np.sqrt(det(g))
eps=1e-4; print('DS(k1):',((S(gt+eps*k1)-S(gt-eps*k1))/(2*eps)).sum()/n**3,'  -<Ein+3g,k1>:',-ip(Ef,k1))
lam=1.7; g=gt+0.05*k1
gs=lam**2*gt; Gs,gsi=chris(gs)
a=F(g,gt,Gt,gti)-3*g; b=F(lam**2*g,gs,Gs,gsi)-3*lam**2*g; print('scaling: |difference| =',abs(a-b).max(),' size',abs(a).max())
