"""Figure 1 of solution.md: (a) real zeros of M_I near t=-1/2, (b) f_0 of M_I continued through the upper half t-plane to branch points t_k^*, (c) f_0 of M_II continued around t=-1/2."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import numpy as np, mpmath as mp, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from multiprocessing import Pool
from scipy.special import rgamma
import mi_branch as mi
INK,INK2,GRID,BLUE,ORANGE="#191919","#666666","#e4e4e4","#257de0","#f47230"
plt.rcParams.update({"font.size":9.5,"axes.edgecolor":INK2,"axes.labelcolor":INK,"xtick.color":INK2,"ytick.color":INK2,"text.color":INK,"axes.linewidth":0.8,"figure.facecolor":"white"})
def F21(a,b,c):                      # 2F1(a,b;c;1/4)/Gamma(c), real arrays, double precision
    tot=np.zeros_like(c); x=np.ones_like(c)
    for n in range(90): tot+=x*rgamma(c+n); x=x*(a+n)*(b+n)/(4*(n+1))
    return tot
def NI(s,t): return ((s+0.5)*(t+0.5)+1)*F21(-s,-t,1-s-t)+0.75*F21(1-s,1-t,2-s-t)
def arc(k):
    s,t=mi.crit(k,1); r=abs(t+0.5); mp.mp.dps=40; h=mp.mpf(10)**(-14); z=mp.findroot(lambda z:mi.NI(z,mp.mpf(3)/4),(mp.mpf(-2.0),mp.mpf(-1.2))); L0=mp.log(mp.mpf(5)/4); L1=mp.log(r)
    z=mi.follow(z,lambda u:mp.exp(L0+(L1-L0)*u)-0.5,h); out=[complex(z)]; n=120; th=[mp.pi*(1-(1-mp.mpf(j)/n)**2) for j in range(n)]+[mp.pi*(1-mp.mpf(10)**(-8))]
    for a,b in zip(th,th[1:]): z=mi.follow(z,lambda u:r*mp.expj(a+(b-a)*u)-0.5,h,2); out.append(complex(z))
    return k,complex(s).real,complex(t).real,np.array(out)
def others(t,n=140):                 # zeros of N_I(.,t) from the (non-symmetrised) pencil
    A=1.25*np.eye(n)-0.5*(np.eye(n,k=1)+np.eye(n,k=-1)); A[-1,-1]=1; g=0.5**np.arange(n); K=np.zeros((n+1,n+1)); K[0,0]=-0.5-1/(t+0.5); K[0,1:]=-1.5/(t+0.5)*g; K[1:,0]=-0.5*g; K[1:,1:]=np.diag(np.arange(1,n+1)-t)
    C=np.eye(n+1); C[1:,1:]=A/0.75; return np.linalg.eigvals(C@K)
def turns(sg):
    from mii_log_branch import start,newton,mpf,exp,pi,sqrt
    rad=mpf('1e-3'); s=start(rad); n=48; out=[complex(s)]; z=sqrt(-s)
    for k in range(1,4*n+1): s=newton(-(z-sg*1j*pi/n)**2,rad*exp(sg*2j*pi*mpf(k)/n)); z=sqrt(-s); out.append(complex(s))
    return np.array(out),n
def bp(a): mp.mp.dps=60; c=mi.crit(*a); return None if c is None else (float(c[0]),float(c[1]))
def rows(a): t,s=a; T,S=np.meshgrid(t,s); Z=NI(S,T); return np.sign(Z)*np.abs(Z)**0.1
def grid(p,t,s): return np.vstack(p.map(rows,[(t,x) for x in np.array_split(s,24)],chunksize=1))
DATA=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","data","figure_data.npz")
def compute():
    from scipy.optimize import brentq
    with Pool(14) as p:
        C=p.map_async(turns,(1,-1)); A=p.map_async(arc,(6,8,12),chunksize=1); B=p.map_async(bp,[(k,sg) for k in range(6,14) for sg in (-1,1)],chunksize=1)
        t=np.linspace(-0.72,0.5,1500)+3e-5; s=np.linspace(-12.5,13.5,1700)+1.3e-4; Z=grid(p,t,s); t2=np.linspace(-0.6045,-0.5945,500); s2=np.linspace(6.85,8.25,500); Z2=grid(p,t2,s2); C,A,B=C.get(),A.get(),[b for b in B.get() if b]
    tt=-0.5+np.geomspace(0.0785,1,300); f=[brentq(lambda x:NI(np.array([x]),np.array([u]))[0],-0.5-1/(u+0.5)-1.2,-0.5-1/(u+0.5)) for u in tt]
    o=others(A[1][2]); o=o[(np.abs(o.imag)<1e-6)&(o.real>0)&(o.real<15)&(np.abs(o.real-A[1][1])>0.05)].real
    np.savez_compressed(DATA,t=t,s=s,Z=Z.astype("f4"),t2=t2,s2=s2,Z2=Z2.astype("f4"),tt=tt,f=f,B=np.array(B),K=[a[0] for a in A],S=[a[1] for a in A],arcs=np.array([a[3] for a in A]),o=o,C=np.array([c[0] for c in C]),m=C[0][1])
if __name__=="__main__":
    import sys
    if "--plot" not in sys.argv: compute()
    d=np.load(DATA); B=d["B"]; fig,ax=plt.subplots(1,3,figsize=(15.2,4.7),gridspec_kw={"wspace":0.24,"width_ratios":[1.1,1,1]})
    # (a)
    a=ax[0]; a.contour(d["t"],d["s"],d["Z"],levels=[0],colors=[INK2],linewidths=1.3); a.plot(d["tt"],d["f"],color="white",lw=4,zorder=2.5); a.plot(d["tt"],d["f"],color=BLUE,lw=2.2,zorder=3); a.axvline(-0.5,color=INK,lw=1,dashes=(5,4),zorder=1)
    a.scatter(B[:,1],B[:,0],s=26,color=ORANGE,edgecolor="white",linewidth=0.6,zorder=4); a.text(-0.36,-10.6,"f$_0$",color=INK,fontsize=12); a.text(-0.515,-11.9,"t = −1/2",color=INK2,fontsize=8.5,ha="right")
    a.set_xlim(-0.72,0.5); a.set_ylim(-12.5,13.5); a.set_xlabel("real t"); a.set_ylabel("real zeros s"); a.set_title("(a) M$_\\mathrm{I}$, real zeros: f$_0$ → −∞ at t = −1/2;\nto the left, branch points (orange) accumulate",fontsize=10,loc="left")
    q=a.inset_axes([0.58,0.075,0.40,0.245]); q.contour(d["t2"],d["s2"],d["Z2"],levels=[0],colors=[INK2],linewidths=1.3); q.scatter(B[:,1],B[:,0],s=30,color=ORANGE,edgecolor="white",linewidth=0.6,zorder=4,clip_on=True)
    q.set_xlim(-0.6045,-0.5945); q.set_ylim(6.85,8.25); q.set_xticks([-0.603,-0.599,-0.595]); q.set_yticks([7,7.5,8]); q.tick_params(labelsize=7.5,length=2); q.text(0.03,0.9,"zoom, k = 7",fontsize=8,color=INK,transform=q.transAxes,va="top")
    # (b)
    b=ax[1]; b.axhline(0,color=INK2,lw=0.8,zorder=1)
    for k,s0,z in zip(d["K"],d["S"],d["arcs"]):
        i=z.imag.argmax(); b.plot(z.real,z.imag,color=BLUE,lw=2,zorder=2,solid_capstyle="round"); b.scatter([z[0].real],[0],s=34,facecolor="white",edgecolor=BLUE,linewidth=1.6,zorder=4); b.scatter([s0],[0],s=44,color=ORANGE,edgecolor="white",linewidth=1,zorder=5)
        b.annotate("k = %d"%k,(z[i].real,z[i].imag),xytext=(0,5 if k!=6 else -13),textcoords="offset points",fontsize=9,ha="center")
    b.scatter(d["o"],0*d["o"],marker="x",s=26,color=INK2,linewidth=1.2,zorder=3); b.set_xlim(-18,16); b.set_ylim(-1.6,17); b.set_xlabel("Re s"); b.set_ylabel("Im s"); b.grid(color=GRID,lw=0.8); b.set_axisbelow(True)
    b.set_title("(b) M$_\\mathrm{I}$: f$_0$ while t runs from −1/2+r (circles) to\nt$_k^*$ = −1/2−r (orange) on a half circle, Im t > 0",fontsize=10,loc="left")
    # (c)
    c=ax[2]; m=int(d["m"])
    for z,sg in zip(d["C"],(1,-1)):
        c.plot(z.real,z.imag,color=BLUE,lw=2,solid_capstyle="round",zorder=2); c.scatter(z[::m].real,z[::m].imag,s=46,color=ORANGE,edgecolor="white",linewidth=1.2,zorder=3)
        for k in range(0 if sg>0 else 1,5): c.annotate("start" if k==0 else f"{'+' if sg>0 else '−'}{k} turn{'s' if k>1 else ''}",(z[k*m].real,z[k*m].imag),xytext=(8,6 if k==0 else -4 if sg>0 else 2),textcoords="offset points",fontsize=8.5,color=INK)
    c.set_xlim(-20,205); c.set_ylim(-88,88); c.grid(color=GRID,lw=0.8); c.set_axisbelow(True); c.set_xlabel("Re s"); c.set_ylabel("Im s")
    c.set_title("(c) M$_\\mathrm{II}$: f$_0$ never returns when t turns around\n−1/2 (radius 0.001): logarithmic branch point",fontsize=10,loc="left")
    for x in ax:
        for sp in ("top","right"): x.spines[sp].set_visible(False)
    fig.savefig(os.path.join(os.path.dirname(DATA),"..","figure1.png"),dpi=170,bbox_inches="tight"); print("figure1.png written")
