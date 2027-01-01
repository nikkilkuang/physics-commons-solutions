"""branch that leaves the 2009 family at a zero mode (state c{n}_p_j.npz of dcross.py): dbr.py n file tag amp nsteps [sign] ; amplitude of phi (largest value at a grid point; see smallamp.py for the exact normalisation) given for the first two points, then arclength continuation with automatic grids (auto.follow)"""
import sys; from auto import *
n=int(sys.argv[1]); d=np.load('st/'+sys.argv[2]); tag=sys.argv[3]; amp=float(sys.argv[4]); ns=int(sys.argv[5]); sg=float(sys.argv[6]) if len(sys.argv)>6 else 1.; A=U2(n,int(d['Nr']),int(d['Na']),1.,kap=float(d['kap']) or None); lev=0; KB=float(os.environ.get('KB','0')) or None; B=mk(n,*SIZE[lev],1.,KB); U0=transfer(A,B,d['U']); v=np.concatenate([A.interp(f,B.R,B.A) for f in A.split(d['v'][:3*A.N])]); v/=np.abs(v[B.N:2*B.N]).max()
i=B.N+np.argmax(np.abs(v[B.N:2*B.N])); v*=sg*np.sign(v[B.N:2*B.N].reshape(B.Nr,B.Na)[0,0]); row=np.append(v,0.); L=lambda s: print(s,flush=True); P=[]
for a in (amp,1.5*amp):
    U,b,nd,k,_,_=newton(B,U0+a*v,4.,row,row@np.append(U0+a*v,4.),it=25,tol=1e-10); L('amplitude %.3f: beta-4 = %+.3e (/a^2 = %+.4f) it %d %.0e '%(a,b-4,(b-4)/a**2,k,nd)+fmt(B.info(U))); P.append((U,b))
t=np.append(P[1][0]-P[0][0],P[1][1]-P[0][1]); m=np.append(np.full(B.unk,1/(3*B.N)),.05**2); t/=np.sqrt(m@t**2); U,b=P[1]; print(follow(n,U,b,B,t,lev,tag,float(os.environ.get("BMIN","2.2")),ns,ds=.01,dsmax=.04,log=L,nturn=6))
