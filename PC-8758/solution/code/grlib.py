"""reader for the growth runs (rsos_gr.c): file -> (header dict, times, array[run, time, column])"""
import numpy as np,glob,sys
def read(fn):
    b=open(fn,'rb').read(); i=b.index(b'\n'); hd=b[:i].decode(); f=dict(x.split('=',1) for x in hd.split() if '=' in x); nc=int(f['ncol']); R=int(f['R'])
    a=np.frombuffer(b[i+1:],float); a=a[:len(a)//(nc*R)*(nc*R)].reshape(-1,R,nc); t=a[:,0,0]; nt=1
    while nt<len(t) and t[nt]>t[nt-1]: nt+=1
    n=len(a)//nt; a=a[:n*nt].reshape(n,nt,R,nc).transpose(0,2,1,3).reshape(n*R,nt,nc); assert (a[:,:,0]==a[0,:,0]).all(); return f,a[0,:,0],a
def load(pat):
    fs=sorted(glob.glob(pat)); A=[]; T=None; H=None
    for fn in fs:
        h,t,a=read(fn)
        if T is None: T=t; H=h
        assert len(t)==len(T) and (t==T).all(),fn
        A.append(a)
    return H,T,np.concatenate(A)
if __name__=='__main__':
    for p in sys.argv[1:]:
        h,t,a=load(p); n=len(a); L=int(h['L']); D=int(h['D']); print(f"{p}: D={D} m={h['MM']} L={L}, {n} runs"); w2=a[:,:,2]; w3=a[:,:,3]; H=a[:,:,1]
        for i,x in enumerate(t):
            m=w2[:,i].mean(); s=w2[:,i].std(ddof=1); vh=H[:,i].var(ddof=1); k3=w3[:,i].mean(); s3=w3[:,i].std(ddof=1)
            print(f"  t={x:7.0f} w2={m:.5f} rel.sd/run {s/m:.2e} ({s/m*np.sqrt(L**D):7.2f}/sqrt(V))  var(hbar)/w2 {vh/m:.2e} ({vh/m*L**D:.0f}/V)  skew {k3/m**1.5:.4f}  rel.sd k3/run {s3/k3:.2e}  v={H[:,i].mean()/x:.5f}")
