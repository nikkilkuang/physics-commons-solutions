# Large Re t: zeros with -0.45<=Re s<=0.3, |Im s|<=3.2 ; T=10^3..10^12 ; complex t in D'
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings, time
warnings.filterwarnings('ignore')
from fast import *
import t4_scan as z4
from t4_scan import TD,newton,speeds
import t6_bp_core as c6
def branch_near(s,T0,tp):
    r=c6.bp(s,T0,tp); return r[0],r[1],r[2]
h=0.016
xs=np.arange(-0.4503,0.3,h); ys=np.arange(-3.2071,3.2,h)
X,Y=np.meshgrid(xs,ys,indexing='ij'); S=X+1j*Y
Fg=fs(S); Bg=beta_np(S)
def grid(td):
    r0=td.sn/np.pi*(Bg-td.b1mt); p=(td.sn*(Fg-FMH)+td.sf)/(25*np.pi*(S+0.5)*(td.t+0.5))
    return (4*td.G(S)+1+r0+p)*(S+0.5)
def zeros_strip(T0,tp):
    td=TD(T0,tp); Z=grid(td.td)
    cut=max(range(-6,0),key=lambda q: np.min(np.abs(Z[q,:]))); n=len(xs)+cut+1; Z=Z[:n]; xs_=xs[:n]
    ph=np.angle(Z); d=lambda a,b:(b-a+np.pi)%(2*np.pi)-np.pi
    dx=d(ph[:-1,:],ph[1:,:]); dy=d(ph[:,:-1],ph[:,1:])
    w=np.rint((dx[:,:-1]+dy[1:,:]-dx[:,1:]-dy[:-1,:])/(2*np.pi)).astype(int)
    m=lambda a,b,st: np.linspace(a,b,int(abs(b-a)/st)+2)
    x0,x1,y0,y1=xs_[0],xs_[-1],ys[0],ys[-1]; st=0.004
    B=np.concatenate((m(x0,x1,st)+1j*y0, x1+1j*m(y0,y1,st)[1:], m(x1,x0,st)[1:]+1j*y1, x0+1j*m(y1,y0,st)[1:]))
    zb=td.Phi(B); db=np.angle(zb[1:]/zb[:-1]); cnt=db.sum()/(2*np.pi)
    zs=[]
    for i,j in zip(*np.nonzero(w)):
        c=(S[i,j]+S[i+1,j+1])/2
        for k in range(max(0,w[i,j])):
            zs.append(newton(td.Phi,c+0.3*h*k))
    return td,zs,int(w.sum()),cnt,np.abs(db).max()
if __name__=="__main__":
    seed=int(sys.argv[1]); lT=[float(x) for x in sys.argv[2].split(',')]; n=int(sys.argv[3])
    rng=np.random.default_rng(seed); t0=time.time()
    for L in lT:
        worst=0;tot=0;mxsp=0;bad=0;badl=[]; nb=0; nd=0
        for k in range(n):
            T0=2*int(10**L*rng.uniform(0.5,1)); tp=complex(rng.uniform(-1,1),rng.uniform(-5/16,5/16))
            if k%3==0: tp=complex(tp.real,0)
            td,zs,ws,cnt,mx=zeros_strip(T0,tp)
            ss=np.array([z for z,_ in zs])
            if abs(ws-cnt)>1e-3 or mx>2.5 or any(e>1e-6 for _,e in zs): bad+=1; print("   flagged: cells",ws,"boundary %.3f"%cnt,"max phase step %.2f"%mx,"max newton err %.1e"%max(e for _,e in zs))
            if len(ss)==0: continue
            dup=np.min(np.abs(ss[:,None]-ss[None,:])+10*np.eye(len(ss))) if len(ss)>1 else 9
            if dup<1e-6: nd+=1
            sp=np.abs(speeds(ss,T0,tp,td)); tot+=len(ss)
            for i in range(len(ss)):
                if sp[i]>1.25:
                    b=branch_near(ss[i],T0,tp)
                    if b[2]:
                        d=abs(b[1]-tp); v=sp[i]*min(1,d)**.5; nb+=1
                        if v>worst: worst=v; badl=(T0,tp,ss[i],sp[i],b[1],b[0])
                    else: print("   no bp found for",T0,tp,ss[i],sp[i])
            mxsp=max(mxsp,sp.max())
        print("T~10^%.1f: %d zeros, max|f'|=%.3f, max |f'| sqrt(min(1,d_bp))=%.4f (%d zeros with |f'|>1.25), inconsistent counts %d, duplicates %d, time %.0fs"%(L,tot,mxsp,worst,nb,bad,nd,time.time()-t0),flush=True)
        if badl: print("      worst: T0=%d tp=%s s=%s v=%.3f  t*-T0=%s s*=%s"%badl[:1] if False else "      worst: T0=%d tp=%s s=%s v=%.3f tp*=%s s*=%s"%(badl[0],np.round(badl[1],5),np.round(badl[2],5),badl[3],np.round(badl[4],5),np.round(badl[5],5)))
