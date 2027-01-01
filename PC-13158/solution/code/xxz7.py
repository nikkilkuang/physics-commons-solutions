"""Test of the theory of the corrections to scaling (KT side: V=(0,2), flow, T Tbar coupling, spin-4 currents, tables of the g^2 and g^4 coefficients) on exact levels of a lattice model on the same critical line (Section 4.4).
Periodic XXZ chain H=sum S^x S^x+S^y S^y+cos(gamma) S^z S^z, gamma=pi w/(2+w):  lowest levels with S^z=0,1,2 from the Bethe ansatz;  e_j=N(E-N e_inf)/(2 pi v) -> -1/12, x_p-1/12, 4x_p-1/12 with x_p=(1-gamma/pi)/2=1/(2+w);  x_t=4x_p is exact here.
The amplitudes g_a of V, u_a of T Tbar and lambda_- of the spin-4 currents are known exactly (S. Lukyanov, cond-mat/9712314), so there is NO free parameter:  g(N), x_p(N) from the flow integrated from N=infinity, u=u_a/N^2+particular solution.
(a) Bethe ansatz against exact diagonalisation, N=10.   (b) exact level minus theory.
(c) exact level minus theory = h g^6+h8 g^8+c g^2/N^2+a/N^4, N=48...1024, for r6=0 and for the exact r6: if r6 is right, h has no pole at w=1/3.   (d) the same (h, h8, c) at small w, N=64...2048: natural size of the g^6 terms.
(e) x_p at small w with k5, or k6 together with k7=3/16+4k6, as a free constant besides other omitted terms: a test of these constants that does not use the evenness in gamma.  The result depends on the set of these terms (SETE: h g^6, h8 g^8, c g^2/N^2, c4 g^4/N^2), and this spread is the uncertainty.
 (c g^2/N^2: the Hamiltonian of the chain is not isotropic, operators of spin 2 are allowed; on the square lattice they are not.)
usage: xxz7.py nproc   -> ../data/record7/xxz.json, xxz.txt (standard output)"""
import sys,os,json,math,itertools; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, mpmath as mp, at7
from multiprocessing import Pool
mp.mp.dps=40; M=mp.mpf
# ---------- Bethe ansatz (real roots)
def th_(l,a): return 2*np.arctan(np.tanh(l)/math.tan(a))
def dth(l,a): return 2*math.sin(2*a)/(np.cosh(2*l)-math.cos(2*a))
def roots(N,m,gm):
    I=np.arange(m)-(m-1)/2; l=gm/math.pi*np.arcsinh(np.tan(np.pi*I/N*(N/2)/max(m,1)*(1-1/(2*N)))) if m>1 else np.zeros(1); dg=np.diag_indices(m)
    for it in range(200):
        d=l[:,None]-l[None,:]; F=N*th_(l,gm/2)-th_(d,gm).sum(1)-2*np.pi*I; K=dth(d,gm); J=K.copy(); J[dg]=N*dth(l,gm/2)-K.sum(1)+K.diagonal(); s=np.linalg.solve(J,-F); t=np.max(np.abs(s)); l=l+s*min(1.,.5*gm/t if t>0 else 1.)
        if t<1e-14*max(1.,np.max(np.abs(l))) or (it>60 and t<1e-12): break
    return (l-l[::-1])/2
def energy(N,Sz,gm): l=roots(N,N//2-Sz,gm); return N*math.cos(gm)/4-float(np.sum(np.sort(math.sin(gm)**2/(np.cosh(2*l)-math.cos(gm)))))
def einf(gm):
    g=M(gm); f=lambda x:2*mp.exp(-2*g*x)*(1-mp.exp(-2*(mp.pi-g)*x))/((1-mp.exp(-2*mp.pi*x))*(1+mp.exp(-2*g*x))) if x>0 else (mp.pi-g)/mp.pi; c=1/g
    return float(mp.cos(g)/4-mp.sin(g)*mp.quad(f,[0,1,2,4,8]+[8+k*c for k in (1,2,4,8,16,40)]))
def levels(gm,Ns): ei=einf(gm); v=math.pi/2*math.sin(gm)/gm; return np.array([[N*(energy(N,m,gm)-N*ei)/(2*math.pi*v) for m in (0,1,2)] for N in Ns])
def diag(N,D):
    o=[]
    for m in range(3):
        S=[c for c in itertools.combinations(range(N),N//2-m)]; ix={c:i for i,c in enumerate(S)}; H=np.zeros((len(S),)*2)
        for c,i in ix.items():
            s=set(c)
            for a in range(N):
                b=(a+1)%N; x,y=a in s,b in s; H[i,i]+=D*(.25 if x==y else -.25)
                if x!=y: H[ix[tuple(sorted((s-{a,b})|({b} if x else {a})))],i]+=.5
        o.append(np.linalg.eigvalsh(H)[0])
    return o
# ---------- theory without free parameters
def amp(w):
    ib=1+w/2; b=1/ib; G=mp.gamma; lam=4*G(ib)/G(1-ib)*(G(1+b/(2-2*b))/(2*mp.sqrt(mp.pi)*G(1+1/(2-2*b))))**(2*ib-2); lm=b/(12*mp.pi)*G(3/(2-2*b))*G(b/(2-2*b))**3/(G(3*b/(2-2*b))*G(1/(2-2*b))**3)
    return abs(lam)/mp.sqrt(2)*(2*mp.pi)**w,2*mp.pi*mp.cot(mp.pi/w),lm
def series(w,C,n):
    """G=g^2, W=16y-2 and the powers of G as series in z=g_a^2 e^(-2wt)"""
    k5,k6,k7,_,_=C; Z=[M(0)]*(n+1); g=Z[:]; W=Z[:]; g[1]=M(1); W[0]=w; G2,G3,G4=Z[:],Z[:],Z[:]
    for m in range(1,n+1):
        G2[m]=sum((g[i]*g[m-i] for i in range(1,m)),M(0)); G3[m]=sum((G2[i]*g[m-i] for i in range(2,m)),M(0)); G4[m]=sum((G3[i]*g[m-i] for i in range(3,m)),M(0))
        if m>1: g[m]=(2*sum(W[i]*g[m-i] for i in range(1,m))+3*G2[m]-2*k5*G3[m]-2*k7*G4[m])/(2*w*(m-1))
        W[m]=(-2*g[m]+2*G2[m]+16*k6*G3[m])/(-2*w*m)
    return g,W,G2,G3,G4
def couplings(w,Ns,C):
    """(y,g,u) at every N;  C: the constants (k5,k6,k7,r6,r8)"""
    w=M(w); k5,k6,k7,r6,r8=C; r4=M(at7.th.R4); ga,ua,lm=amp(w); n=60; g,W,G2,G3,G4=series(w,C,n); S=[M(-4.5)*g[i]+r4*G2[i]+r6*G3[i]+r8*G4[i] for i in range(n+1)]; L=M(math.log(max(Ns)))
    while True:      # start where the series converges
        z=ga**2*mp.exp(-2*w*L)
        if abs(g[n]*z**(n-1))<M(10)**-30: break
        L+=1
    v0=[(2+sum(W[i]*z**i for i in range(n+1)))/16,mp.sqrt(sum(g[i]*z**i for i in range(1,n+1))),sum(S[i]*z**i/(2-2*i*w) for i in range(1,n+1))]
    def f(s,v): y,x,U=v; x2=x*x; x4=x2*x2; return [x2/8-x4/8-k6*x4*x2,(16*y-2)*x+M(3)/2*x*x2-(k5+k7*x2)*x*x4,2*U+M(9)/2*x2-(r4+r6*x2+r8*x4)*x4]      # backwards in ln N
    F=mp.odefun(f,-L,v0,tol=M(10)**-28); o={}
    for N in sorted(Ns,reverse=True): a=F(-M(math.log(N))); o[N]=(float(a[0]),float(a[1]),float(a[2]+ua/M(N)**2))
    return o,lm
def spin4(w,lm):
    """N^2 b_T, N^2 b_W from -4pi^2 lambda_-(I_3(p)+I_3(pbar)), p=pbar=s beta/2, I_3(p)=p^4-p^2/4-(4b^2-17b+4)/(960b), b=beta^2: three levels, two unknowns"""
    b=1/(1+w/2); I3=lambda s:(s*s*b/4)**2-(s*s*b/4)/4-(4*b*b-17*b+4)/(960*b); A=np.array([at7.Bj(j,b/2) for j in ('0','p','t')]); r=np.array([-8*math.pi**2*float(lm)*I3(s) for s in (0,1,2)]); q=np.linalg.lstsq(A,r,rcond=None)[0]; assert abs(A@q-r).max()<1e-9; return q
CACHE={}
def compare(w,Ns,C):
    """g(N), exact levels, exact minus theory"""
    V,lm=couplings(w,Ns,C); k=(w,tuple(Ns))
    if k not in CACHE: CACHE[k]=levels(math.pi*w/(2+w),Ns)
    T=[]; bT,bW=spin4(w,lm)
    for N in Ns: y,g,u=V[N]; v=[y,g,0.,u,bT/N**2,bW/N**2,0.]; o=dict(at7.OPT,g20=g,p12=False); T.append([at7.dress('m',lambda z,j=j:at7.E0('m',j,z,'row',o),v)[0] for j in ('0','p','t')])
    return np.array([V[N][1] for N in Ns]),CACHE[k],CACHE[k]-np.array(T)
F0=at7.FLOW; FNO6=(*F0[:3],0.,F0[4])
def jb(w): g,E,R=compare(w,NB,F0); return dict(w=w,N=list(NB),g=g.tolist(),d=R.tolist())
def jc(w):
    N=np.array(NC,float); o=dict(w=w)
    for lab,C in (('0',FNO6),('exact',F0)):
        g,E,R=compare(w,NC,C); A=np.array([g**6,g**8,g**2/N**2,N**-4.]).T; o[lab]=[]
        for j in range(3): r=R[:,j]-(R[:,0] if j else 0); s=np.maximum(1e-11,abs(r)*1e-3); q=np.linalg.lstsq(A/s[:,None],r/s,rcond=None)[0]; o[lab].append(q.tolist())
    return o
def jd(w):
    N=np.array(ND,float); g,E,R=compare(w,ND,F0); A=np.array([g**6,g**8,g**2/N**2]).T; o=dict(w=w,g=[float(g[0]),float(g[-1])],h=[])
    for j in range(3): r=R[:,j]-(R[:,0] if j else 0); s=np.maximum(3e-12*np.sqrt(N/64),abs(r)*1e-4); q=np.linalg.lstsq(A/s[:,None],r/s,rcond=None)[0]; o['h'].append(q.tolist()+[float(np.max(abs(A@q-r)))])
    return o
def je(w):
    N=np.array(NE,float); d=1e-3; g,E,R=compare(w,NE,F0); f=lambda R:R[:,1]-R[:,0]; y=f(R); s=np.maximum(3e-12*np.sqrt(N/64),abs(y)*1e-4); B=dict(h=g**6,h8=g**8,c=g**2/N**2,c4=g**4/N**2); o=dict(w=w,g=[float(g[0]),float(g[-1])],k5=[],k6=[])
    for k,C in (('k5',(F0[0]+d,*F0[1:])),('k6',(F0[0],F0[1]+d,F0[2]+4*d,*F0[3:]))):
        D=(y-f(compare(w,NE,C)[2]))/d
        for S,lo in SETE: m=N>=lo; A=np.array([B[t] for t in S]+[D]).T[m]/s[m,None]; q=np.linalg.lstsq(A,y[m]/s[m],rcond=None)[0]; o[k].append([float(q[-1]),float(np.max(abs(A@q*s[m]-y[m])))])
    return o
SETE=((('h','c'),256),(('h','h8','c'),128),(('h','h8','c','c4'),64))
NE=(64,96,128,192,256,384,512,768,1024,1536,2048)
NB=(16,32,64,128,256,512,1024,2048); NC=(48,64,96,128,192,256,384,512,768,1024); ND=(64,128,256,512,1024,2048)
WB=(.09,.16,.22,.28,.42,.6); WC=(.21,.225,.24,.26,.28,.3,.315,.35,.36,.37,.38); WD=(.03,.07,.09,.12,.16,.22); WE=(.03,.07,.09,.12)      # not near w=1/n, n>=4 (poles of higher orders)
if __name__=='__main__':
    O=dict(ed=[])
    for gm in (.15,.5236,1.,math.pi/2): O['ed'].append([gm]+[float(a-energy(10,m,gm)) for m,a in enumerate(diag(10,math.cos(gm)))])
    assert max(abs(x) for r in O['ed'] for x in r[1:])<2e-13; O['ed']=2e-13; print('(a) exact diagonalisation minus Bethe ansatz, N=10, S^z=0,1,2: all differences below 2e-13')
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as P: b=P.map_async(jb,WB,chunksize=1); c=P.map_async(jc,WC,chunksize=1); d=P.map_async(jd,WD,chunksize=1); e=P.map_async(je,WE,chunksize=1); O.update(b=b.get(),c=c.get(),d=d.get(),e=e.get())
    print('(b) exact level minus theory (no free parameter):')
    for r in O['b']:
        for j,n in enumerate(('e_0','x_p-c/12','x_t-c/12')): print(f"    w={r['w']:<4} {n:9s} "+' '.join(f'N={N}: {x[j]:+.1e}' for N,x in zip(r['N'],r['d']))+(f"    g={r['g'][0]:.3f}...{r['g'][-1]:.3f}" if j==0 else ''))
    print('(c) coefficient h of g^6 for r6=0 | r6=%.2f'%F0[3])
    for r in O['c']: print(f"    w={r['w']:<5} x_t: {r['0'][2][0]:+8.2f} | {r['exact'][2][0]:+7.2f}    x_p: {r['0'][1][0]:+7.3f} | {r['exact'][1][0]:+7.3f}    e_0: {r['0'][0][0]:+7.3f} | {r['exact'][0][0]:+7.3f}")
    print('(d) h(g^6) h8(g^8) c(g^2/N^2), largest residual:')
    for r in O['d']: print(f"    w={r['w']:<5} g={r['g'][0]:.3f}...{r['g'][1]:.3f}   "+'   '.join(f"{n} {q[0]:+.3f} {q[1]:+.3g} {q[2]:+.3g} ({q[3]:.0e})" for n,q in zip(('x_t','x_p','e_0'),(r['h'][2],r['h'][1],r['h'][0]))))
    print('(e) one constant of the flow free, from x_p: difference to the value used (largest residual of x_p), for three sets of additional terms:')
    for r in O['e']:
        for n,(S,lo) in enumerate(SETE): print(f"    w={r['w']:<5} g={r['g'][0]:.3f}...{r['g'][1]:.3f}   {'+'.join(S):10s} N>={lo:<4}  k5-3/8 = {r['k5'][n][0]:+.4f} ({r['k5'][n][1]:.0e})   k6-({F0[1]:.4f}) = {r['k6'][n][0]:+.4f} ({r['k6'][n][1]:.0e}) with k7=3/16+4k6")
    json.dump(O,open(os.path.join(at7.DATA,'record7/xxz.json'),'w'))
