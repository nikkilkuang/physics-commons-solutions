"""solve at xi=1 from a stored state; optionally scan the stretching parameters.  usage at1.py start.npz lev l1,l3,l4 out [scan]"""
import sys; from stretch import *
d=np.load(sys.argv[1]); A=SL(int(d['lev']),d['Lam']); zA=d['z']; lev=int(sys.argv[2]); l=[float(x) for x in sys.argv[3].split(',')]; Lam=(l[0],l[0],l[1],l[2]); t0=time.time()
if len(sys.argv)>5:
    def tail(B,z): return np.sqrt(sum(((abs(b[2][0])+abs(b[2][1])+2*np.arange(b[4]-b[3])>=B.lev-6)*z[b[3]:b[4]]**2).sum() for b in B.blk))
    B=SL(lev,A.Lam)
    for r1 in (.35,.4,.45,.5,.55,.62):
        o=[]
        for r4 in (.14,.18,.22,.26,.3): B.Lam=np.array([r1,r1,1,r4]); z=transfer(B,A,zA); o.append('%.3f'%tail(B,z))
        print('l1/l3 %.2f  l4/l3=.14,.18,.22,.26,.3: tail'%r1,o,flush=True)
    sys.exit()
B=SL(lev,Lam); z=B.embed(A,zA) if np.allclose(A.Lam,B.Lam) else transfer(B,A,zA); xi=float(d['xi']); print('n',B.n,'P',B.P,'start xi',xi,fmt(B.info(z,xi)),flush=True)
z,xi,nb,k,LU=newton(B,z,1.0,verbose=True,it=14,maxstep=1.0,fac=.05); print('xi=1 res %.1e it %d'%(nb,k),fmt(B.info(z,1.0)),'t=%.0f'%(time.time()-t0),flush=True); np.savez(sys.argv[4],z=z,xi=1.0,lev=lev,Lam=B.Lam)
