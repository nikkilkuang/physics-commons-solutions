"""All zeros s of N_II for given t: argument principle on a grid + Newton; speeds f'=-N_t/N_s.
Region scanned: -1.3 Re t-3 <= Re s <= 8 (two rectangles, F_left and F_right), |Im s| <= 0.75 Re t+3  (for real t only Im s>=-0.3, by reality).
The number of zeros is checked for every t by an independent count (argument principle on the boundary of the rectangle, sampled 12 times finer).
usage: pie_scan.py IMT T1 T2 NT NPROC OUT.npy     columns: Re t, Im t, Re s, Im s, Re f', Im f', winding, converged"""
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, sys
from multiprocessing import Pool
from amp2 import F_left,F_right,sinf,f_grid
wr=lambda d:(d+np.pi)%(2*np.pi)-np.pi
def scan(F,re,im,t,sf,h):
    sft,sftp,sftm=sf; S=re[None,:]+1j*im[:,None]; V=F(S,t,sft,f_grid(re,im)); ph=np.angle(V); dx=wr(np.diff(ph,axis=1)); dy=wr(np.diff(ph,axis=0))
    W=np.rint((dx[:-1,:]+dy[:,1:]-dx[1:,:]-dy[:,:-1])/(2*np.pi)).astype(int)
    m=12; fx=np.linspace(re[0],re[-1],m*(len(re)-1)+1); fy=np.linspace(im[0],im[-1],m*(len(im)-1)+1); tot=0.; mb=0.
    for X,Y,sgn in ((fx,im[:1],1),(re[-1:],fy,1),(fx,im[-1:],-1),(re[:1],fy,-1)):
        d=wr(np.diff(np.angle(F(X[None,:]+1j*Y[:,None],t,sft,f_grid(X,Y)).ravel()))); tot+=sgn*d.sum(); mb=max(mb,np.abs(d).max())
    out=[]
    for i,j in zip(*np.nonzero(W)):
        c=re[j]+h/2+1j*(im[i]+h/2); s=np.array([c]); ok=False
        for it in range(40):
            e=1e-6; d=(F(s+e,t,sft)-F(s-e,t,sft))/(2*e); ds=-F(s,t,sft)/d; ds=np.where(np.abs(ds)>0.05,ds*0.05/np.abs(ds),ds); s=s+ds
            if abs(ds[0])<1e-10: ok=True;break
        e=1e-5; Fs=(F(s+e,t,sft)-F(s-e,t,sft))/(2*e); Ft=(F(s,t+e,sftp)-F(s,t-e,sftm))/(2*e); v=(-Ft/Fs)[0]
        out.append((t.real,t.imag,s[0].real,s[0].imag,v.real,v.imag,W[i,j],float(ok and abs(s[0]-c)<0.3)))
    return tot/(2*np.pi),int(W.sum()),mb,out
def job(t):
    """shift the grid until the zeros found agree with the boundary count in both rectangles"""
    for k,o in enumerate((0.0137,0.0291,0.0463,0.0611)):
        r=job1(t,o)
        if r[1]: break
    return r+(k,)
def job1(t,o):
    t=complex(t); sft=(sinf(t),sinf(t+1e-5),sinf(t-1e-5)); T=t.real; h=0.08 if T<25 else 0.1; H=0.75*T+3
    im=np.arange((-0.3 if t.imag==0 else -H)+o,H,h); n1=int(np.ceil((0.5+1.3*T+3)/h)); left=0.5+h*np.arange(-n1,1)+o; right=left[-1]+h*np.arange(0,int(7.5/h)+1)
    a1=scan(F_left,left,im,t,sft,h); a2=scan(F_right,right,im,t,sft,h)
    return t,abs(a1[0]-a1[1])<1e-6 and abs(a2[0]-a2[1])<1e-6 and len(a1[3])==a1[1] and len(a2[3])==a2[1],max(a1[2],a2[2]),a1[3]+a2[3]
if __name__=="__main__":
    imt,T1,T2=map(float,sys.argv[1:4]); n,npr=int(sys.argv[4]),int(sys.argv[5]); of=sys.argv[6]
    ts=[complex(x,imt) for x in np.linspace(T1,T2,n)]; rows=[]; bad=0; mxph=0; retry=0
    with Pool(npr) as p:
        for t,ok,big,o,k in p.imap_unordered(job,ts[::-1]): rows+=o; bad+=not ok; mxph=max(mxph,big); retry+=k>0
    R=np.array(sorted(rows)); np.save(of,R); v=np.hypot(R[:,4],R[:,5]); reg=[]
    for k in range(len(R)):          # regularised speed |f'| min(1, distance to the nearest other zero at the same t)
        same=(R[:,0]==R[k,0])&(R[:,1]==R[k,1]); z=R[same,2]+1j*R[same,3]
        if imt==0: z=np.concatenate([z,np.conj(z)])
        d=np.abs(z-(R[k,2]+1j*R[k,3])); d=d[d>1e-7]; reg.append(v[k]*min(1,d.min() if len(d) else 1))
    reg=np.array(reg); r5=R[:,2]>0.5
    print(f"M_II Im t={imt} t in [{T1},{T2}] ({n} values): {len(R)} zeros ({int(r5.sum())} with Re s>1/2), not converged {int((R[:,7]==0).sum())}, cells with |winding|>1: {int((np.abs(R[:,6])!=1).sum())}, t-values where the boundary count differs from the number of zeros found: {bad} (grid shifted for {retry} values), max phase step on the boundary {mxph:.2f}, max|f'|={v.max():.3f}, max regularised speed={reg.max():.3f}, for Re s>1/2: max|f'|={v[r5].max():.3f}; min Re s+Re t={(R[:,2]+R[:,0]).min():.2f}",flush=True)
