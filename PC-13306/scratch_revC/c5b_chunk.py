"""c5_fronts.py with checkpoints, so that a long run (delta=1e-5) is split into runs of about one minute.
usage: c5b_chunk.py checkpoint.npz wall_seconds  al th1 th2 delta b tau_max threads dt res A midframe"""
import sys,os,time
ck=sys.argv[1]; wall=float(sys.argv[2]); sys.argv=[sys.argv[0]]+sys.argv[3:]
src=open('scratch_revC/c5_fronts.py').read()
head,loop=src.split("for n in range(ns+1):\n",1)
if os.path.exists(ck): head=head.replace('print(f"al=','0 and print(f"al=').replace('print(" tau |','0 and print(" tau |')
exec(head)
n0_=0
if os.path.exists(ck):
    q=np.load(ck); Fb,F0,n0_=q['Fb'],q['F0'],int(q['n']); assert Fb.shape[1]==N
every=max(1,int(round(1/dt)))
def report(n):
    dd=[D(D(g)) for g in (Fb[0]-F0[0],Fb[1]-F0[1])]; r=[np.sqrt(np.sum(q*q*yx)*h)/b for q in dd]; l=lin(n*dt)
    g=Fb[1]-Fb[0]; sl=(D(Fb[1])-D(Fb[0]))[p0]; nn=[np.sqrt(np.sum(D(D(F[1]))**2*yx)*h) for F in (F0,Fb)]
    print(f" {n*dt:4.1f} | {r[0]:8.4f} {r[1]:8.4f} | {l[0]:8.4f} {l[1]:8.4f} | dev {100*(r[0]/l[0]-1) if l[0]>1e-9 else 0:+.1f}% {100*(r[1]/l[1]-1):+.1f}% | {g[p0]/d:.4f} {sl/d**(1/3):+.4f} | {nn[0]:.4f} {nn[1]:.4f}",flush=True)
n=n0_; Tl=time.time()
if n==0: report(0)
while n<ns and time.time()-Tl<wall:
    Fb=step(Fb);F0=step(F0);n+=1
    if n%every==0: report(n)
np.savez(ck,Fb=Fb,F0=F0,n=n); print(f"  [checkpoint n={n}/{ns} tau={n*dt:.2f}, this run {time.time()-T0:.0f} s]",flush=True)
