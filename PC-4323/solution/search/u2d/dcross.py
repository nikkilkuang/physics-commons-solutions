"""zero modes on the 2009 family at b=4 in the class U(1)xD_n (disc solver): dcross.py n side Nr Na [ratio_max] : follows the rotationally symmetric solutions at b=4 (side +1: Gamma small at the centre w=0, -1: large there), sign of the determinant of the bordered matrix, bisection; stores states and null vectors"""
import sys; from auto import *
n,side,Nr,Na=[int(v) for v in sys.argv[1:5]]; rmax=float(sys.argv[5]) if len(sys.argv)>5 else 30.; KP=float(os.environ.get('KP','0')) or None; B=U2(n,Nr,Na,1.,kap=KP); U=B.round(); b=4.; N=B.N; m=np.append(np.full(B.unk,1/(3*N)),.05**2); x=side*(1-2*(2*B.R/(1+B.R**2))**2); J=B.jac(U,4.); s=np.abs(J).max(1); uu,ss,vt=sl.svd(J/s[:,None]); nk=int((ss<1e-9).sum()); K=vt[-nk:]; P=K[:,N:2*N]
c=np.linalg.lstsq(P.T,x,rcond=None)[0]; print('n=%d side %+d: kernel %d, fit %.1e'%(n,side,nk,np.abs(c@P-x).max()),flush=True); t=np.append(c@K,0.); t/=np.sqrt(m@t**2)
def bord(U,b,t): J=np.block([[B.jac(U,b),B.db(U,b)[:,None]],[(m*t)[None,:]]]); return J,np.abs(J).max(1)
def sgn(U,b,t): J,s=bord(U,b,t); lu,pv=sl.lu_factor(J/s[:,None]); return np.prod(np.sign(np.diag(lu)))*(-1)**int((pv!=np.arange(len(pv))).sum()),(lu,pv),s
ds=.03; S0=None; ncr=0
for i in range(300):
    Un,bn,nd,k,_,_=newton(B,U+ds*t[:-1],b+ds*t[-1],m*t,(m*t)@np.append(U+ds*t[:-1],b+ds*t[-1]),it=10,tol=1e-9)
    if not nd<1e-6:
        ds/=2
        if ds<1e-3: break
        continue
    sg,lu,s=sgn(Un,bn,t); e=np.zeros(B.unk+1); e[-1]=1/s[-1]; tn=sl.lu_solve(lu,e); tn/=np.sqrt(m@tn**2); sg,_,_=sgn(Un,bn,tn); I=B.info(Un)
    if S0 is not None and sg!=S0:
        lo,hi=0.,ds; Ua,ba,ta=U,b,t
        for j in range(22):
            h=(lo+hi)/2; Um,bm,nd,k,_,_=newton(B,Ua+h*ta[:-1],ba+h*ta[-1],m*ta,(m*ta)@np.append(Ua+h*ta[:-1],ba+h*ta[-1]),it=10,tol=1e-11); sm,_,_=sgn(Um,bm,ta)
            if sm==S0: lo=h
            else: hi=h
        J,s_=bord(Um,bm,tn); uu,ss,vt=sl.svd(J/s_[:,None]); v=vt[-1]; I=B.info(Um); f=v[N:2*N].reshape(B.Nr,B.Na)@B.Ci.T; h=np.abs(f).max(0); print('  crossing: b %.8f Gamma(centre)/Gamma(axis) = %.6f (ratio %.6f, sqrt %.6f); singular values %.1e %.1e ; angular content of the null vector (cos n j phi, j=0..) %s'%(bm,I['cen']/I['ax0'],I['Gmax']/I['Gmin'],(I['Gmax']/I['Gmin'])**.5,ss[-1],ss[-2],np.round(h[:4]/h.max(),3)),flush=True); np.savez('st/c%d_%s_%d.npz'%(n,'p' if side>0 else 'm',ncr),U=Um,b=bm,v=v,t=tn,n=n,Nr=Nr,Na=Na,lam=1.,mul=False,pk=np.array([]),kap=KP or 0.); ncr+=1
    U,b,t,S0=Un,bn,tn,sg
    if I['Gmax']/I['Gmin']>rmax or tails(B,U)[0]>1e-6: break
print('  last: b-4 %.1e ratio %.3f tail %.0e ; crossings %d'%(b-4,I['Gmax']/I['Gmin'],tails(B,U)[0],ncr),flush=True)
