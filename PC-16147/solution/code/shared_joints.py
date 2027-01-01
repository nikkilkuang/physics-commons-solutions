"""The two determinations of a list use windows of different widths, but some joints of the windows coincide (widths 1.5 and 2.2: every 33 units of k). A zero lost at such a joint could be missing in both lists.
Here the zeros around every common joint are computed a third time, in a window of half width 0.25 CENTRED on the joint, and compared one to one with both lists (compare_lists.compare, |Re k - joint| < 0.2).
usage: shared_joints.py [--np n] [--only text] [--kmax K]     (pairs of lists: data/NAME.npz and data/second/NAME.npz)
       shared_joints.py --all NAME [--below y] [--np n]         ALL joints of the one list data/NAME.npz, compared with this list; also printed: the zeros with Im k < -y"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import sys, glob, time, argparse, numpy as np, multiprocessing as mp
import zeros, tetra
from semiop import SemiOp
from compare_lists import compare
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data',''); H=0.25; W=0.2; OPS={}
def params(d,k):          # the parameters of the lists (section 3.2)
    b=(300,1.2e4,1.2e5,1.2e6) if d==6 else (300,1.2e5,1.2e6,1.2e7); return ((3,1,6),(3,1,4),(4,1,4),(5,1,4),(6,1,4))[int(np.searchsorted(b,k))]
def joints(q):
    h=float(q['half']); J=[]
    for a,b in q['runs']: n=int(round((b-a)/(2*h))); J.append(a+(b-a)/n*np.arange(1,n))
    return np.sort(np.concatenate(J))
def job(x):
    d,irr,C,k=x; t=time.time(); p=(d,)+params(d,k)
    if p not in OPS: OPS.clear(); OPS[p]=SemiOp(*p)
    S=OPS[p]; f=zeros.window if S.Np*len(S.W)*tetra.DIM[irr]<=450 else zeros.window_block
    try: return k,f(S,irr,k-0.5j*C,H,C),time.time()-t
    except Exception as e: return k,repr(e),time.time()-t
if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--np',type=int,default=1); ap.add_argument('--only',default=''); ap.add_argument('--kmax',type=float,default=1e12); ap.add_argument('--all',default=''); ap.add_argument('--below',type=float,default=0.7); a=ap.parse_args(); tot=np.zeros(8,int); largest=0.
    if a.all:
        A=np.load(D+a.all+'.npz'); d=int(float(A['d'])); irr=str(A['irr']); C=float(A['C']); Q=joints(A); Q=Q[Q<a.kmax]
        with mp.Pool(a.np) as pool: r=list(pool.imap_unordered(job,[(d,irr,C,k) for k in Q[::-1]],chunksize=1))
        bad=[x for x in r if isinstance(x[1],str)]; r=[x for x in r if not isinstance(x[1],str)]; z=np.concatenate([x[1] for x in r]); R=sorted((x[0]-W,x[0]+W) for x in r); u=compare(A['z'],z,R,C); c=np.array([x[0] for x in r])
        near=lambda w,y:int(((np.abs(w.real[:,None]-c[None]).min(1)<2e-3)&(w.imag>-C)&(w.imag<-y)).sum()); deep=lambda w,y:int(sum(((w.real>p-W)&(w.real<p+W)&(w.imag>-C)&(w.imag<-y)).sum() for p in c)); y=a.below; za=A['z']
        print(f"{a.all}: {len(Q)} joints, {len(bad)} failed windows; {u[0]} zeros of the list and {u[1]} of the new computation compared within {W:g} of a joint, {len(u[3])} unequal clusters, largest distance of two positions {u[2].max():.1e}\nwith Im k < {-y:g}: {deep(za,y)} zeros of the list and {deep(z,y)} of the new computation; within 2e-3 of a joint {sum(near(za[i:i+20000],y) for i in range(0,len(za),20000))} and {near(z,y)} ({deep(za,y)*2e-3/W:.1f} expected from the density)")
        for x,v in u[3]: print('   unequal: list',', '.join(f'{s:.7f}' for s in x),'| new computation',', '.join(f'{s:.7f}' for s in v))
        for x in bad[:5]: print('   failed',x[0],x[1][:100])
        sys.exit()
    print("| list | joints of the first list | common joints | zeros compared with the first list | unequal clusters | zeros compared with the second list | unequal clusters | zeros within 2e-3 of a common joint: third computation / first list / second list | expected from the density | failed windows |\n"+"|---"*10+"|")
    with mp.Pool(a.np) as pool:
        for g in sorted(glob.glob(D+'second/*.npz'),key=lambda f:(int(os.path.basename(f).split('_')[0][1:]),f)):
            n=os.path.basename(g)
            if a.only not in n: continue
            A,B=np.load(D+n),np.load(g); d=int(float(A['d'])); irr=str(A['irr']); C=min(float(A['C']),float(B['C'])); J,K=joints(A),joints(B); i=np.clip(np.searchsorted(K,J-1e-6),0,len(K)-1); Q=J[(np.abs(K[i]-J)<1e-6)&(J<a.kmax)]
            if not len(Q): print(f"| {n} | {len(J)} | 0 | . | . | . | . | . | . | . |",flush=True); continue
            r=pool.map(job,[(d,irr,C,k) for k in Q],chunksize=max(1,min(8,len(Q)//(4*a.np)))); bad=[x for x in r if isinstance(x[1],str)]; z=np.concatenate([x[1] for x in r if not isinstance(x[1],str)]); R=[(x[0]-W,x[0]+W) for x in r if not isinstance(x[1],str)]; za,zb=A['z'],B['z']
            u=compare(za,z,R,C); v=compare(zb,z,R,C); c=np.array([x[0] for x in r]); near=lambda w:int(((np.abs(w.real[:,None]-c[None]).min(1)<2e-3)&(w.imag>-C)).sum()) if len(w) else 0
            m=[near(z)]+[sum(near(w[i:i+20000]) for i in range(0,len(w),20000)) for w in (za,zb)]; ex=sum(((za.real>p-W)&(za.real<p+W)&(za.imag>-C)).sum() for p in c)*2e-3/W
            print(f"| {n} | {len(J)} | {len(Q)} | {u[0]} | {len(u[3])} | {v[0]} | {len(v[3])} | {m[0]} / {m[1]} / {m[2]} | {ex:.1f} | {len(bad)} |"+(f" {[(x[0],x[1][:80]) for x in bad[:3]]}" if bad else ''),flush=True); tot+=np.array([len(J),len(Q),u[0],len(u[3]),v[0],len(v[3]),m[0],len(bad)])
            for w,name in ((u,'first'),(v,'second')):
                for x,y in w[3][:10]: print(f"   unequal: {name} list",', '.join(f'{s:.7f}' for s in x),'| third computation',', '.join(f'{s:.7f}' for s in y),flush=True)
            largest=max([largest]+[w[2].max() for w in (u,v) if len(w[2])])
    print(f"all: {tot[1]} common joints of {tot[0]}; compared {tot[2]} zeros of the first lists ({tot[3]} unequal clusters) and {tot[4]} of the second ones ({tot[5]}); {tot[6]} zeros within 2e-3 of a common joint; largest distance of two positions {largest:.1e}; failed windows {tot[7]}")
