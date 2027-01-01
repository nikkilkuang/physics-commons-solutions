# All zeros of N_II(.,t) with -1.3T-4<=Re s<=0.31, |Im s|<=0.75T+4, for t in D' : cell winding on a fixed grid,
# boundary winding as an independent count, Newton polishing, speeds, Newton for the nearest branch point.
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings, time
warnings.filterwarnings('ignore')
from fast import *
from grid_pre import xs,ys,h
g=np.load('reviews/scripts2_thm2/grid.npz')
Fg=np.concatenate((np.conj(g['F'][:,::-1]),g['F']),axis=1); Bg=np.concatenate((np.conj(g['B'][:,::-1]),g['B']),axis=1)
yy=np.concatenate((-ys[::-1],ys))
def grid_phi(td,i0,j0,j1):
    X,Y=np.meshgrid(xs[i0:],yy[j0:j1],indexing='ij'); S=X+1j*Y
    r0=td.sn/np.pi*(Bg[i0:,j0:j1]-td.b1mt)
    p=(td.sn*(Fg[i0:,j0:j1]-FMH)+td.sf)/(25*np.pi*(S+0.5)*(td.t+0.5))
    return S,4*td.G(S)+1+r0+p
def newton(F,s,n=40):
    ds=1
    for _ in range(n):
        e=1e-5
        f0,fp,fm=F(np.array([s,s+e,s-e])); d=(fp-fm)/(2*e); ds=f0/d
        if abs(ds)>0.05: ds*=0.05/abs(ds)
        s=s-ds
        if abs(ds)<1e-12: break
    return s,abs(ds)
class TD:
    # (s+1/2)*Phi : holomorphic in Re s<=1/2
    def __init__(self,T0,tp): self.td=Tdata(T0,tp)
    def Phi(self,s): s=np.asarray(s,dtype=complex); return (s+0.5)*self.td.Phi(s)
def zeros_left(T0,tp):
    td=TD(T0,tp); T=T0+complex(tp).real
    i0=int(np.searchsorted(xs,-1.3*T-4)); yM=0.75*T+4
    j0=int(np.searchsorted(yy,-yM)); j1=int(np.searchsorted(yy,yM))
    S,Z=grid_phi(td.td,i0,j0,j1); Z=Z*(S+0.5)
    # choose the right edge away from zeros
    lz=np.log(np.abs(Z)); cut=max(range(-6,0),key=lambda c: np.min(np.abs(Z[c,:]))); S=S[:cut+1 if cut<-1 else None]; Z=Z[:cut+1 if cut<-1 else None]
    ph=np.angle(Z); d=lambda a,b:(b-a+np.pi)%(2*np.pi)-np.pi
    dx=d(ph[:-1,:],ph[1:,:]); dy=d(ph[:,:-1],ph[:,1:])
    w=np.rint((dx[:,:-1]+dy[1:,:]-dx[:,1:]-dy[:-1,:])/(2*np.pi)).astype(int)
    # independent count on a finer boundary
    x0,x1=S[0,0].real,S[-1,0].real; y0,y1=S[0,0].imag,S[0,-1].imag
    m=lambda a,b,st: np.linspace(a,b,int(abs(b-a)/st)+2)
    st=0.02
    B=np.concatenate((m(x0,x1,st)+1j*y0, x1+1j*m(y0,y1,st)[1:], m(x1,x0,st)[1:]+1j*y1, x0+1j*m(y1,y0,st)[1:]))
    zb=td.Phi(B); db=np.angle(zb[1:]/zb[:-1]); cnt=db.sum()/(2*np.pi); mx=np.abs(db).max()
    zs=[];poles=0
    for i,j in zip(*np.nonzero(w)):
        c=(S[i,j]+S[i+1,j+1])/2
        if w[i,j]<0: poles+=1; continue
        for k in range(w[i,j]):
            z,e=newton(td.Phi,c+0.3*h*k); zs.append((z,e))
    return td,zs,int(w.sum()),cnt,mx,poles
def speeds(ss,T0,tp,td,e=1e-5):
    ss=np.asarray(ss)
    ps=(td.Phi(ss+e)-td.Phi(ss-e))/(2*e)
    pt=(TD(T0,tp+e).Phi(ss)-TD(T0,tp-e).Phi(ss))/(2*e)
    return -pt/ps
def branch_near(s,T0,tp,it=40):
    s=complex(s);tp=complex(tp);h=1e-4
    for k in range(it):
        def row(tpp):
            v=TD(T0,tpp).Phi(np.array([s-h,s,s+h])); return v[1],(v[2]-v[0])/(2*h),(v[2]-2*v[1]+v[0])/h**2
        f0,fs1,fss=row(tp); fp=row(tp+h); fm=row(tp-h)
        ft=(fp[0]-fm[0])/(2*h); fst=(fp[1]-fm[1])/(2*h)
        J=np.array([[fs1,ft],[fss,fst]])
        try: d=np.linalg.solve(J,np.array([f0,fs1]))
        except Exception: return s,tp,False
        m=max(abs(d))
        if m>0.1: d=d*(0.1/m)
        s-=d[0];tp-=d[1]
        if m<1e-8: return s,tp,True
        if abs(tp.imag)>3 or abs(tp.real)>3: break
    return s,tp,False
if __name__=="__main__":
    seed=int(sys.argv[1]); nt=int(sys.argv[2]); Tmax=int(sys.argv[3]); budget=float(sys.argv[4]) if len(sys.argv)>4 else 55
    rng=np.random.default_rng(seed); t0=time.time()
    worst=0; tot=0; maxsp=0; bad=0; n=0
    for k in range(nt):
        T0=2*int(rng.integers(0,Tmax//2+1)); lo=7/16 if T0==0 else -1
        tp=complex(rng.uniform(lo,1), rng.choice([0,1,1])*rng.uniform(-5/16,5/16))
        td,zs,ws,bt,mx,poles=zeros_left(T0,tp)
        ss=np.array([z for z,_ in zs]); ok=abs(ws-bt)<1e-6 and all(e<1e-9 for _,e in zs) and mx<1.5
        mind=np.min(np.abs(ss[:,None]-ss[None,:])+10*np.eye(len(ss))) if len(ss)>1 else 9
        sp=np.abs(speeds(ss,T0,tp,td)); tot+=len(ss); n+=1; line=""
        for i in np.argsort(-sp)[:3]:
            if sp[i]>1.3:
                b=branch_near(ss[i],T0,tp); d=abs(b[1]-tp) if b[2] else np.nan; val=sp[i]*min(1,d)**.5
                if b[2]: worst=max(worst,val)
                line+=" [s=%.3f%+.3fi v=%.2f d_bp=%.3g v*sqrt(d)=%.3f]"%(ss[i].real,ss[i].imag,sp[i],d,val)
        maxsp=max(maxsp,sp.max()); bad+=(not ok)
        print("t=%.4f%+.4fi zeros=%d (cells %d, boundary %.2f, bdry phase step %.2f) mindist=%.3f max|f'|=%.3f%s%s"%(T0+tp.real,tp.imag,len(ss),ws,bt,mx,mind,sp.max(),line,"" if ok else "  <-- CHECK"),flush=True)
        if time.time()-t0>budget: break
    print("SUMMARY seed",seed,"t-values",n,"zeros",tot,"max|f'| %.3f"%maxsp,"max |f'| sqrt(min(1,d_bp)) %.3f"%worst,"flagged",bad)
