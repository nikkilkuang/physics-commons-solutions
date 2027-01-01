from drvg import *
import sys, fcntl
# args: tag L T e a1 a2 c M evs seed amp
def job(tag,L,T,e,a1,a2,c,M,evs,seed,amp=0.15,quad=None,burn=25.,**kw):
    r=run(L,T,a1=a1,a2=a2,c1=c,c2=c,e=e,M=M,evs=evs,seed=seed,amp=amp,quad=quad,**kw)
    lam,err,ks=summary(r,burn=burn,lags=(0,2,5,10,15,20,25)); dg=r['dg'][int(burn):]
    fn=f'res/{tag}g_L{L}_T{T}_e{e:g}_a{a1:g}_{a2:g}_c{c:g}_M{M}_ev{evs:g}_s{seed}.npz'
    np.savez(fn,lr=r['lr'],anc=r['anc'],dg=r['dg'],par=json.dumps(dict(tag=tag,L=L,T=str(T),e=e,a1=a1,a2=a2,c=c,M=M,evs=evs,seed=seed,amp=amp,quad=quad,bl=r['bl'],t=r['t'],**kw)))
    line=f"{tag}g L={L} T={T} e={e:g} a1={a1:.3f} a2={a2:.3f} c={c:g} M={M} ev={evs:g} s={seed} amp={amp:g} lam={lam:.5f}+-{err:.5f} Tk/r0:"+" ".join(f"{a}:{b:.4f}" for a,b in ks.items())+f" ess={dg[:,0].mean():.2f} nres={dg[:,1].mean():.1f} X/N={dg[:,3].mean():.4f} Phi/N={dg[:,4].mean():.4f} t={r['t']:.0f}s"
    with open('res/log.txt','a') as f: fcntl.flock(f,fcntl.LOCK_EX); f.write(line+'\n')
if __name__=='__main__':
    # worker: takes lines from a queue file under a lock
    q=sys.argv[1]
    while True:
        with open(q,'r+') as f:
            fcntl.flock(f,fcntl.LOCK_EX); ls=f.read().splitlines()
            while ls and not ls[0].strip(): ls=ls[1:]
            if not ls: break
            f.seek(0); f.truncate(); f.write('\n'.join(ls[1:])+'\n')
        d=eval(ls[0],dict(inf=np.inf,dict=dict))
        try: job(**d)
        except Exception as ex:
            with open('res/log.txt','a') as f: f.write('ERR '+ls[0]+' '+repr(ex)+'\n')
