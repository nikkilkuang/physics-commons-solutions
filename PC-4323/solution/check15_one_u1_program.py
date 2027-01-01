"""Independent test of the program one_u1/proof_one_u1.py (Theorem 3), in double precision.  Not a proof: it tests that the program evaluates the quantities that are defined in Section 10.
The equations (10.3) are coded again from the text.  The linearisation is NOT coded: its coefficients are the derivatives of (10.3) with respect to the 12 numbers f, 2sqrt(xy)f_x, (L/sqrt(xy))f_th, D_h f  (f = t,s,r),
obtained with a complex step.  The adjoint is not used either: z_FT is computed as the norm of K A_F (projection on F) L (restriction to the tail), which contains only the levels N < k <= N+K.
Computed and compared with the bounds stored by the program (data/part1_n<n>.json, part2_n<n>.json) :
   |G(0)|, max of the coefficient norms Theta_1, Theta_0, I, J, |K A_F|, z_FF (only: small), z_FT, z_TF, and the vector of the projections <e_a, G(0)>, a in F.
   (The program bounds the largest eigenvalue of a matrix S by |S^32|_F^(1/32); this is larger than the eigenvalue, by less than 1 per cent, if the first eigenvalues are close to each other.)
usage: check15_one_u1_program.py [n ...]      default 16 9 5 3 (about 1 minute); n = 2 needs about 3 minutes.     Last line ALL OK, exit status 0 only if all comparisons succeed."""
import os
for v_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(v_,'1')
import sys,json,os,time,numpy as np
from scipy.special import gammaln
from scipy.sparse.linalg import LinearOperator,svds
HERE=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(HERE,'one_u1','data')
up=lambda v:float(int(v[1][0]))*2.0**int(v[1][1]) if abs(int(v[1][0]))<2**1000 else float(int(v[1][0])>>900)*2.0**(int(v[1][1])+900)      # upper end point of a stored ball
def table(n,j,lmax,x):
    """d_jl(x) and 2 sqrt(xy) d_jl'(x), 0<=l<=lmax: d_jl = sqrt(C) x^(jn/2) y^(j/2) P_l^(j,jn)(2x-1), C=(l+a+b)! l!/((l+a)!(l+b)!); three-term recursion for the functions with int d^2 dx = 1/(k+1), k=a+b+2l"""
    a,b=j,j*n; t=2*x-1; y=1-x; L=np.arange(lmax+2); f=np.zeros((len(x),lmax+2)); lg=lambda v:gammaln(v+1.)
    f[:,0]=np.exp(.5*(lg(a+b)-lg(a)-lg(b))+.5*b*np.log(x)+.5*a*np.log(y)); nc=lambda l:np.exp(.5*(lg(l+a+b)+lg(l)-lg(l+a)-lg(l+b)))
    if lmax>=0: f[:,1]=np.exp(.5*(lg(1+a+b)-lg(1+a)-lg(1+b))+.5*b*np.log(x)+.5*a*np.log(y))*((a+1)+(a+b+2)*(t-1)/2)
    for l in range(2,lmax+2):
        s=2*l+a+b; r1,r2=nc(l)/nc(l-1),nc(l)/nc(l-2); f[:,l]=(((s-1)*(s*(s-2)*t+a*a-b*b))*r1*f[:,l-1]-2*(l+a-1)*(l+b-1)*s*r2*f[:,l-2])/(2*l*(l+a+b)*(s-2))
    d=np.zeros((len(x),lmax+1)); w=np.sqrt(x*y)
    for l in range(lmax+1):       # (1-t^2)P_l' = [l(a-b-(2l+a+b)t)P_l + 2(l+a)(l+b)P_(l-1)]/(2l+a+b), and the derivative of the prefactor
        d[:,l]=(b*y-a*x)/w*f[:,l]+((l*(a-b-(2*l+a+b)*t)*f[:,l]+2*(l+a)*(l+b)*(nc(l)/nc(l-1) if l else 0)*(f[:,l-1] if l else 0))/(2*l+a+b)/w if l else 0)
    return f[:,:lmax+1],d
def G(n,X,j):          # (10.3) with mu = 0; j[f][q], f=t,s,r, q = value, 2sqrt(xy)f_x, (L/sqrt(xy))f_th, D_h f ; order of the equations G1, G3, G2
    y=1-X; L=n*y+X; lx=2*np.sqrt(X*y)*(1-n)/L; R=16*n/L**2-4*(n+1)/L; t,s,r=j; dot=lambda u,v:u[1]*v[1]+u[2]*v[2]; Lap=lambda f:f[3]-lx*f[1]; e1,e2=np.exp(s[0]-t[0]),np.exp(s[0]-2*t[0]); c,h=np.cosh(3*r[0]),np.sinh(3*r[0])
    return [Lap(t)+dot(t,t)+2*e1-2*e2*c, Lap(s)-R-.5*dot(t,t)+1.5*dot(r,r)-2*e1+4*e2*c, Lap(r)+dot(t,r)+2*e2*h]
def run(n):
    T0=time.time(); d=json.load(open(D+'/ubar_n%d.json'%n)); p1,p2=[json.load(open(D+'/part%d_n%d.json'%(i,n))) for i in (1,2)]; AF=np.load(D+'/part2_n%d.npy'%n); K,N=d['K'],p2['N']; P=n+1
    cf=[{int(j):np.array([float.fromhex(h) for h in v]) for j,v in d[k].items()} for k in 'tsr']; M=N+K; Nx=M//2+1; z,w=np.polynomial.legendre.leggauss(Nx); x=(1+z)/2; w=w/2; Nt=2*(M//P)+3; th=2*np.pi*(np.arange(Nt)+.5)/Nt
    jm=M//P; lm=lambda j,k:(k-j*P)//2; tab=[table(n,j,lm(j,M),x) for j in range(jm+1)]; C=np.cos(np.outer(np.arange(jm+1),th)); S=np.sin(np.outer(np.arange(jm+1),th)); X=x[:,None]*np.ones(Nt); L=n*(1-x)+x; sq=np.sqrt(x*(1-x)); W=w[:,None]/Nt*np.ones(Nt)
    mu=lambda j,l:(j*P+2*l)*(j*P+2*l+2.)-j*j*(n-1.)**2; nrm=lambda j,l:np.sqrt((2 if j else 1)*(j*P+2*l+1.)); par=(0,0,1)
    def synth(c):      # coefficients {j: array over l} w.r.t. d_jl cos(j th) -> value, X-, Y-derivative, D_h
        a0,a1,a3=[np.zeros((jm+1,Nx)) for _ in range(3)]
        for j,v in c.items():
            if len(v): l=np.arange(len(v)); a0[j]=tab[j][0][:,l]@v; a1[j]=tab[j][1][:,l]@v; a3[j]=tab[j][0][:,l]@(-mu(j,l)*v)
        return [a0.T@C,a1.T@C,((-np.arange(jm+1)[:,None]*a0).T@S)*(L/sq)[:,None],a3.T@C]
    U=[synth(c) for c in cf]; g0=G(n,X,U); ok=[]; res=np.sqrt(sum((W*g*g).sum() for g in g0))
    dG=[[[None]*4 for _ in range(3)] for _ in range(3)]       # dG[o][c][q]
    for c in range(3):
        for q in range(4):
            V=[[v.astype(complex) for v in f] for f in U]; V[c][q]=V[c][q]+1e-30j; g=G(n,X,V)
            for o in range(3): dG[o][c][q]=g[o].imag/1e-30
    lap=max(abs(dG[o][c][3]-(o==c)).max() for o in range(3) for c in range(3)); Th1=np.sqrt(sum(dG[o][c][q]**2 for o in range(3) for c in range(3) for q in (1,2)).max()); Th0=np.sqrt(sum(dG[o][c][0]**2 for o in range(3) for c in range(3)).max())
    modes=lambda lo,hi:[(c,j,l) for c in range(3) for j in range(par[c],hi//P+1,2) for l in range(max(0,(lo-j*P)//2+1),lm(j,hi)+1)]; F=[(c,j,l) for c in range(3) for j in range(par[c],N//P+1,2) for l in range(lm(j,N)+1)]; T=[m for m in modes(N,M) if m[1]*P+2*m[2]>N]; assert all(m[1]*P+2*m[2]>N for m in T)
    ntail=sum(1 for c in range(3) for j in range(par[c],jm+1,2) for l in range(lm(j,M)+1) if j*P+2*l>N); assert ntail==len(T)
    def group(ms):      # positions of the modes, by (c,j)
        o={}; 
        for i,(c,j,l) in enumerate(ms): o.setdefault((c,j),([],[])); o[c,j][0].append(i); o[c,j][1].append(l)
        return {k:(np.array(a),np.array(b)) for k,(a,b) in o.items()}
    gF,gT=group(F),group(T)
    def L_apply(gr,v):      # L (sum v_i e_i), without D_h
        J=[]
        for c in range(3): J.append(synth({j:(lambda a:(a.__setitem__(l,v[i]*nrm(j,l)),a)[1])(np.zeros(l.max()+1)) for (cc,j),(i,l) in gr.items() if cc==c}))
        return [sum(dG[o][c][q]*J[c][q] for c in range(3) for q in range(3)) for o in range(3)]
    def anal(gr,m,h):      # vector of < h , jets of e_i > : h[c] = [value, X, Y] parts
        out=np.zeros(m)
        for c in range(3):
            H=[(W*h[c][0])@C.T,(W*h[c][1])@C.T if h[c][1] is not None else None,((W*h[c][2])*(L/sq)[:,None])@S.T if h[c][2] is not None else None]
            for (cc,j),(i,l) in gr.items():
                if cc==c:
                    v=tab[j][0][:,l].T@H[0][:,j]
                    if H[1] is not None: v=v+tab[j][1][:,l].T@H[1][:,j]-j*(tab[j][0][:,l].T@H[2][:,j])
                    out[i]=v*nrm(j,l)
        return out
    projF=lambda f:anal(gF,len(F),[[f[c],None,None] for c in range(3)])      # component c of the equations (G1,G3,G2) has the parity of the unknown (t,s,r)
    LT=lambda gr,m,f:anal(gr,m,[[sum(dG[o][c][q]*f[o] for o in range(3)) for q in range(3)] for c in range(3)])      # < f , L e_i >
    nf=len(F); assert AF.shape==(nf,nf); i00,i01=F.index((1,0,0)),F.index((1,0,1)); muF=np.array([mu(j,l) for c,j,l in F]); kap=muF.copy(); kap[[i for i,m in enumerate(F) if m[1:]==(0,0)]]=16; kap[i01]=8; assert np.array_equal(kap[np.arange(nf)!=i01],np.array(p2['kap'],float)[np.arange(nf)!=i01])
    # columns L e_c on the grid in blocks: P = <e_a, L e_c>, Gram = <L e_a, L e_c>
    Pm=np.zeros((nf,nf)); Gr=np.zeros((nf,nf)); sw=np.sqrt(W); step=max(1,int(4e7//(3*Nt*nf)))
    for a in range(0,Nx,step):
        r=slice(a,min(a+step,Nx)); m=(r.stop-r.start)*Nt; LE=np.zeros((3*m,nf)); E=np.zeros((3*m,nf))
        for (c,j),(i,l) in gF.items():
            v0=np.einsum('xl,t->xtl',tab[j][0][r][:,l]*nrm(j,l),C[j]); v1=np.einsum('xl,t->xtl',tab[j][1][r][:,l]*nrm(j,l),C[j]); v2=np.einsum('xl,t->xtl',tab[j][0][r][:,l]*nrm(j,l)*(-j*(L/sq)[r])[:,None],S[j])
            for o in range(3): LE[np.ix_(np.arange(o*m,(o+1)*m),i)]=((dG[o][c][0][r][:,:,None]*v0+dG[o][c][1][r][:,:,None]*v1+dG[o][c][2][r][:,:,None]*v2)*sw[r][:,:,None]).reshape(m,-1)
            E[np.ix_(np.arange(c*m,(c+1)*m),i)]=(v0*sw[r][:,:,None]).reshape(m,-1)
        Pm+=E.T@LE; Gr+=LE.T@LE
    DFF=Pm-np.diag(muF); DFF[:,i01]=0; DFF[i00,i01]=1; zFF=np.linalg.norm(kap[:,None]*(np.eye(nf)-AF@DFF)/kap[None,:]); KA=kap[:,None]*AF; nA=np.linalg.norm(KA,2)
    S_=(Gr-Pm.T@Pm)/kap[:,None]/kap[None,:]; S_[i01]=0; S_[:,i01]=0; zTF=np.sqrt(np.linalg.eigvalsh((S_+S_.T)/2)[-1])
    B=LinearOperator((nf,len(T)),matvec=lambda v:KA@projF(L_apply(gT,v.ravel())),rmatvec=lambda v:LT(gT,len(T),synthF(KA.T@v.ravel())),dtype=float)
    def synthF(v): return [synth({j:(lambda a:(a.__setitem__(l,v[i]*nrm(j,l)),a)[1])(np.zeros(l.max()+1)) for (cc,j),(i,l) in gF.items() if cc==c})[0] for c in range(3)]
    rng=np.random.default_rng(1); u,v=rng.normal(size=len(T)),rng.normal(size=nf); adj=abs(v@B.matvec(u)-u@B.rmatvec(v))/np.linalg.norm(B.matvec(u))/np.linalg.norm(v); mumin=min(mu(j,l) for c,j,l in modes(N,N+4*P) if j*P+2*l>N); zFT=svds(B,k=1,tol=1e-8,return_singular_vectors=False,random_state=1)[0]/mumin
    bv=projF(g0); st=np.array([up(p1['bv'][c][str(j)][l]) for c,j,l in F]); dbv=np.linalg.norm(bv-st); e=lambda a:2*np.pi*(W*np.exp(U[1][0])/(2*L[:,None])).sum(); I=e(0); dw=(1-2*x)/L**2-2*x*(1-x)*(1-n)/L**3; J=(W*np.exp(U[0][0])*dw[:,None]).sum()
    def cmp(name,own,bound,rel):      # own value below the bound (up to rounding) and close to it
        good=own<=bound*(1+1e-7) and own>=bound*(1-rel); ok.append(good); print('   %-10s own %.8g   bound of the program %.8g   %s'%(name,own,bound,'ok' if good else 'DIFFERENT'))
    def small(name,own,lim): ok.append(own<lim); print('   %-10s %.2e < %.0e   %s'%(name,own,lim,'ok' if own<lim else 'DIFFERENT'))
    print('n=%d  K=%d N=%d  grid %d x %d, %d finite modes, %d modes in the tail up to level N+K'%(n,K,N,Nx,Nt,nf,len(T)))
    cmp('|G(0)|',res,up(p1['res']),.01); cmp('Theta_1',Th1,up(p1['Th1']),.1); cmp('Theta_0',Th0,up(p1['Th0']),.15); cmp('|K A_F|',nA,up(p2['Afin']),1e-6); cmp('z_FT',zFT,up(p2['zFT']),.01); cmp('z_TF',zTF,up(p2['zTF']),.01); small('z_FF',zFF,1e-4); small('mu_min',abs(mumin-p2['mumin']),.5)
    small('<e_a,G(0)>',dbv,1e-2*res); small('I',abs(I-up(p1['I'])),1e-9); small('J',abs(J-up(p1['J'])),1e-9); small('D_h part',lap,1e-14); small('adjoint',adj,1e-9); print('   [%.0fs]'%(time.time()-T0)); sys.stdout.flush(); return all(ok)
if __name__=='__main__':
    L_=[int(v) for v in sys.argv[1:]] or [16,9,5,3]; good=[run(n) for n in L_]; print('ALL OK' if all(good) else 'NOT ALL OK'); sys.exit(0 if all(good) else 1)
