"""branch with broken K leaving H_n at a crossing of the charge-j sector.  usage: br3.py n K0 K j index_of_crossing Sm ds nsteps"""
import pickle
from b3 import *
from nullv import solve_bg,remap
n,K0,K,j,ic,Sm=map(int,sys.argv[1:7]); ds=float(sys.argv[7]); ns=int(sys.argv[8]); t0=time.time()
D=pickle.load(open('kb_n%d_K%d.pkl'%(n,K0),'rb')); Rr=D['rec']; S0=Sector(n,1,K0); cr=[i for i in range(1,len(Rr)) if Rr[i][2][j][0]!=Rr[i-1][2][j][0]]; i=cr[ic]
B=B3(n,K,j,Sm,D['a']); S=B.S; print('n=%d K=%d j=%d Sm=%d unknowns %d points %d x %d  t=%.0f'%(n,K,j,Sm,B.N,S.N,B.Np,time.time()-t0)); sys.stdout.flush()
lo,hi=Rr[i-1],Rr[i]; xl,xh=lo[0],hi[0]; ulo,_=solve_bg(S,remap(S0,lo[1],S),B.ref,xl); uhi,_=solve_bg(S,remap(S0,hi[1],S),B.ref,xh)
def Lj(u,xi): L,_=Lmat(S,pointwise(S,S.jet(u),B.ref,xi),B.T[1]); return L.real
sl_=np.linalg.slogdet(Lj(ulo,xl))[0]
for it in range(14):
    xm=(xl+xh)/2; um,rm=solve_bg(S,(ulo+uhi)/2,B.ref,xm); L=Lj(um,xm)
    if np.linalg.slogdet(L)[0]==sl_: xl,ulo=xm,um
    else: xh,uhi=xm,um
U,s,Vt=np.linalg.svd(L); v=Vt[-1]; print('xi*=%.7f sv %s bg residual %.1e t=%.0f'%(xm,s[-2:],rm,time.time()-t0)); sys.stdout.flush()
# background slightly away from xi* for the preconditioner
xp=xm+(1e-3 if K>0 else 0); up,_=solve_bg(S,um,B.ref,xp); B.precond(up,xp); print('preconditioner t=%.0f'%(time.time()-t0)); sys.stdout.flush()
row=np.zeros(B.N); row[B.st[1]:B.st[1]+B.sz[1]]=v; z=np.zeros(B.N); z[:S.n]=um; xi=xm; zp=None; out=[]
for k in range(1,ns+1):
    a=k*ds; g=(z+ds*row) if zp is None else 2*z-zp; xg=xi if zp is None else xi+(xi-xip)
    zn,xn,nb,it=B.newton(g,xg,row,a); I=B.info(zn,xn); zp,xip=z,xi; z,xi=zn,xn; out.append((a,xi,z.copy(),I))
    print('amp %.4f xi %.7f (xi-xi*)/a^2 %.5f |r| %.1e it %d'%(a,xi,(xi-xm)/a**2,nb,it),'maxres %.1e DeT %.1e Gam [%.4f,%.4f] Vol %.6f <G> %.6f'%(I['maxres'],I['DeT'],I['Gmin'],I['Gmax'],I['Vol'],I['meanG']),'amps',' '.join('%.1e'%x for x in I['amps']),'t=%.0f'%(time.time()-t0)); sys.stdout.flush()
    if nb>1e-6: break
pickle.dump(dict(n=n,K=K,j=j,Sm=Sm,a=D['a'],xs=xm,out=out,v=v,um=um),open('br_n%d_K%d_j%d_%d.pkl'%(n,K,j,ic),'wb'))
