"""multi-start Newton at fixed beta in the class U(1)xD_n: search.py n beta nstart seed [Nr Na]"""
import sys; from auto import *
n,b,ns,seed=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); Nr,Na=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (24,22); TL=float(os.environ.get('TLIM','3000')); 
if n==1:
    if len(sys.argv)<=6: Nr,Na=20,30
    B=U2(1,Nr,Na,1.,True); F=U2(1,30,54,1.,True); B.setgauge(); F.setgauge()
else: B=U2(n,Nr,Na,.6); F=U2(n,36,34,.35)
M=U2(n,24,22,.6) if n>1 else U2(1,20,34,1.,True)
if n==1: M.setgauge()
rng=np.random.default_rng(seed); R,A=B.R,B.A; w=R*np.exp(1j*A); U0=B.round(); sols=[]; t0=time.time(); cnt=dict(round=0,div=0,radial=0,new=0,bad=0)
def rand():
    U=U0.copy(); N=B.N; ph=0*R; m=rng.integers(1,4) if n>1 else rng.integers(1,5)
    for i in range(m):
        ty=rng.integers(0,4) if n>1 else rng.choice([0,1,2,2,2,3]); a=[np.pi/n,0.,np.pi/n*rng.uniform(),0.][ty]; r=[1.,1.,rng.uniform(.3,1.) if rng.uniform()<.5 else 1.,0.][ty]; e=np.exp(rng.uniform(np.log(.03),np.log(.6))); s=rng.choice([1.,1.,-.5]); im=[r*np.exp(1j*(q*a+2*np.pi*j/n)) for j in range(n) for q in ((1,-1) if ty==2 else (1,))]
        if ty==3: im=[0.]
        for p in im: d2=abs(w-p)**2; ph=ph+s*rng.uniform(.4,1.2)/b*np.log((d2+e*e)/(d2+1))
    ph=ph-np.average(ph,weights=B.W*B.rho*U0[:N]*np.exp(2*U0[2*N:3*N]))+rng.uniform(-.05,.1); z=np.real(w**n); q=R**2; c=rng.standard_normal((2,3,3))*.08; du,dv=[sum(c[l,i,j]*q**i*z**j for i in range(3) for j in range(3)) for l in range(2)]
    U[N:2*N]=ph; U[2*N:3*N]+=du-.3*ph*rng.uniform(0,1.5); U[:N]*=np.exp(dv-.3*ph*rng.uniform(0,1.5)); return U
for i in range(ns):
    if time.time()-t0>TL: break
    U,_,nd,k,_,_=newton(B,rand(),b,it=30,tol=1e-9,maxstep=.6) if True else 0
    if not nd<1e-6 or not np.isfinite(U).all() or (U[:B.N]<=0).any(): cnt['div']+=1; continue
    I=B.info(U); rt=I['Gmax']/I['Gmin']
    if rt<1+1e-5: cnt['round']+=1; continue
    if np.ptp(U[:B.N].reshape(B.Nr,B.Na),1).max()<1e-6: cnt['radial']+=1; print('   depends on |w| only (start %d): coarse grid'%i,fmt(I),flush=True); save('rad%d_%g_%d'%(n,b,seed),cnt['radial'],B,U,b); continue
    key=(I['V'],I['Gmin'],I['Gmax'])
    if any(abs(key[0]-q[0])<1e-3 and abs(key[1]-q[1])<5e-3 for q in sols): cnt['new']+=1; continue
    # refinement
    if Nr<20:
        U1,_,nd1,_,_,_=newton(M,transfer(B,M,U),b,it=15,tol=1e-9,maxstep=.5); I1=M.info(U1) if nd1<1e-6 else None
        if I1 is None or I1['Gmax']/I1['Gmin']<1+1e-5 or np.ptp(U1[:M.N].reshape(M.Nr,M.Na),1).max()<1e-6: cnt['bad']+=1; print('   not confirmed (start %d): coarse grid'%i,fmt(I),'-> finer grid',fmt(I1) if I1 else 'no convergence (%.0e)'%nd1,flush=True); save('bad%d_%g_%d'%(n,b,seed),cnt['bad'],B,U,b); continue
        if any(abs(I1['V']-q[0])<1e-3 and abs(I1['Gmin']-q[1])<5e-3 for q in sols): cnt['new']+=1; continue
        I=I1; V=transfer(M,F,U1)
    else: V=transfer(B,F,U)
    V,_,nd2,k2,_,_=newton(F,V,b,it=12,tol=1e-9,maxstep=.5); J=F.info(V) if nd2<1e-7 else None
    if J is None or abs(J['V']-I['V'])>2e-2 or J['hol']>1: cnt['bad']+=1; print('   not confirmed (start %d): coarse grid'%i,fmt(I),'-> fine grid',fmt(J) if J else 'no convergence (%.0e)'%nd2,flush=True); save('bad%d_%g_%d'%(n,b,seed),cnt['bad'],B if Nr>=20 else M,U if Nr>=20 else U1,b); continue
    ta=tails(F,V)
    if any(abs(J['V']-q[0])<1e-3 and abs(J['Gmin']-q[1])<5e-3 for q in sols): cnt['new']+=1; continue
    sols.append((J['V'],J['Gmin'],J['Gmax'])); cnt['new']+=1; print('n=%d beta %.3f start %d t %.0f: '%(n,b,i,time.time()-t0)+fmt(J)+' tails %.0e %.0e'%ta,'' if max(ta)<1e-4 and J['hol']<1e-2 else '(not resolved)',flush=True); save('s%d_%g_%d'%(n,b,seed),len(sols)-1,F,V,b)
print('n=%d beta %.3f seed %d: %d starts, t %.0f s;'%(n,b,seed,i+1,time.time()-t0),cnt,'distinct candidates %d'%len(sols))
