"""Figures for solution.md (static PNG, light surface).
 fig1: compensated density [rho_a(K)-b_a]/(dim_a K^D_H), one panel per sector, common fitted curve (all sectors together, K > 300) in gray; all lists (up to K = 1.15e7, A2 at d/R = 8 and 10 to 1.15e8)
 fig_first: distance between every exact pole and its semiclassical zero before and after the correction of order 1/k (needs first_d{d}_*.npz from first_correction.py exact .. --save)
 fig_bands: density of the zeros in the plane (K, Im k), divided by K^D_H, all sectors together; strips of the rule and one half of the escape rate marked
 fig2: exponents against 1+D_H with the error of the rule and the quoted error (total error of the fits with a free constant), and the same fits without the sector correction
       (needs exponents{,_nocorr,_freeb}_d{d}.json; uses exponents_ext* where they exist)
usage: make_figures.py d1[,d2..] outdir"""
import sys, os, json, numpy as np
import matplotlib, matplotlib.ticker; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from analyze import *
import fit_all
from fit_all import gather, CHI, DIMS
fit_all.EXT=True          # figure 1 shows the extension lists too, where they exist
from final_exponents import RULE
SURF,INK,INK2,GRID,BLUE='#ffffff','#191919','#666666','#e6e6e6','#257de0'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.edgecolor':GRID,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2,'text.color':INK,'axes.linewidth':0.8,'figure.facecolor':SURF,'axes.facecolor':SURF,'savefig.facecolor':SURF})
def clean(ax):
    for s in ('top','right'): ax.spines[s].set_visible(False)
    ax.grid(True,color=GRID,lw=0.8); ax.set_axisbelow(True); ax.tick_params(length=0)
def fig1(d,out,secs=('A2','E','T1','T2')):
    C=RULE[d][2]; b0=(d-2)/(4*np.pi); P=np.log(3)/DH[d]; G={s:gather(d,s,C,100,1e12) for s in secs}; G={s:g for s,g in G.items() if len(g[0])>20}
    # common curve: least squares over all sectors, fixed slope D_H, 3 harmonics
    x=np.concatenate([np.log(g[0]) for g in G.values()]); y=np.concatenate([np.log((g[1]-CHI[s]*b0)/DIMS[s])-DH[d]*np.log(g[0]) for s,g in G.items()]); ok=x>np.log(300)
    H=lambda x:np.stack([np.ones_like(x)]+[f(2*np.pi*j*x/P) for j in (1,2,3) for f in (np.cos,np.sin)],1); c=np.linalg.lstsq(H(x[ok]),y[ok],rcond=None)[0]
    n=len(G); fig,ax=plt.subplots(1,n,figsize=(max(2.6*n+0.6,7.2),3.3),sharey=True,squeeze=False); ax=ax[0]; norm=np.exp(c[0])
    for a,(s,g) in zip(ax,G.items()):
        clean(a); xx=np.linspace(np.log(200),np.log(g[0][-1])+0.1,600); a.plot(np.exp(xx),np.exp(H(xx)@c)/norm,color='#b5b5b5',lw=2,solid_capstyle='round',zorder=2)
        a.plot(g[0],(g[1]-CHI[s]*b0)/DIMS[s]*g[0]**(-DH[d])/norm,'o',ms=4.2,color=BLUE,mec=SURF,mew=0.6,zorder=3); a.set_xscale('log'); a.set_xlim(90,g[0][-1]*1.5); a.set_title(s,loc='left',fontsize=10,color=INK); a.set_xlabel('K R')
        # what the data would do if the exponent were the printed 1+d_H of the posing paper
        k0=3e2; sl={6:.2354,8:.2063,10:.1888}[d]-DH[d]; kk=np.geomspace(k0,g[0][-1],200); a.plot(kk,1.0*(kk/k0)**sl,color=INK2,lw=1.5,dashes=(4,2.7),zorder=1)
        a.set_ylim(0,1.65)
    ax[0].set_ylabel('density / $K^{%.4f}$'%DH[d]); a=ax[0]; a.annotate('exponent %.4f'%(1+{6:.2354,8:.2063,10:.1888}[d])+'\nwould give this',xy=(2e4,(2e4/3e2)**({6:.2354,8:.2063,10:.1888}[d]-DH[d])),xytext=(130,0.12),fontsize=8,color=INK2,arrowprops=dict(arrowstyle='-',color=INK2,lw=0.8))
    fig.suptitle(f'Resonance density divided by the predicted power of K, d/R = {d}',x=0.012,ha='left',fontsize=10.5); fig.text(0.012,0.885,f'per dimension of the sector, sector correction removed, mean = 1, C = {C}. Gray: one common curve for all sectors.',fontsize=8,color=INK2,ha='left'); fig.tight_layout(rect=(0,0,1,0.9)); f=f'{out}/fig1_density_d{d}.png'; fig.savefig(f,dpi=170); print(f)
def fig2(ds,out):
    """zoom around 1+d_H, the same scale in every panel; band: interval 1+s_2 .. 1+s_1"""
    D=f'{out}/../data/'; S2={6:0.469892,8:0.411850,10:0.376943}; old={6:1.2354,8:1.2063,10:1.1888}; secs=['A2','E','T1','T2']; fig,ax=plt.subplots(1,len(ds),figsize=(max(3.5*len(ds)+0.5,5.6),3.35),squeeze=False,sharey=True); ax=ax[0]
    for a,d in zip(ax,ds):
        J,N,F=[json.load(open(D+f'exponents{t}_d{d}.json')) for t in ('','_nocorr','_freeb')]
        X=[json.load(open(D+f'exponents_ext{t}_d{d}.json')) if os.path.exists(D+f'exponents_ext{t}_d{d}.json') else {} for t in ('','_nocorr','_freeb')]          # larger range of K where it exists, as in the table of section 0
        Y=[json.load(open(D+f'exponents_far{t}_d{d}.json')) if os.path.exists(D+f'exponents_far{t}_d{d}.json') else {} for t in ('','_nocorr','_freeb')]          # one more decade (A2 at d/R = 8 and 10)
        for s in secs:
            for x in (X,Y):
                if all(s in q for q in x): J[s],N[s],F[s]=[q[s] for q in x]
        clean(a); a.grid(axis='y',visible=False); a.axvspan(1+S2[d],1+DH[d],color='#e9e9e6',lw=0,zorder=0); a.axvline(1+DH[d],color=INK2,lw=1.5,dashes=(4,2.7),zorder=1)
        for i,s in enumerate(secs):
            if s in N: a.plot(1+N[s]['s'],i,'o',ms=7,mfc=SURF,mec=INK2,mew=1.5,zorder=2)
            if s in J: o=J[s]; q=np.ceil(F[s]['err']*1e3-1e-9)/1e3; a.errorbar(1+o['s'],i,xerr=q,fmt='none',ecolor=BLUE,elinewidth=1.2,capsize=3,capthick=1.2,zorder=3); a.errorbar(1+o['s'],i,xerr=o['err'],fmt='o',ms=7,color=BLUE,mec=SURF,mew=1,elinewidth=3.2,capsize=0,zorder=4); a.text(1+DH[d]+0.0405,i-0.27,f"{1+o['s']:.3f} ± {q:.3f}",ha='right',va='center',fontsize=8,color=INK)
        a.set_yticks(range(4),secs); a.set_ylim(3.5,-0.75); a.set_xlim(1+DH[d]-0.0215,1+DH[d]+0.0410); a.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(0.01)); a.set_title(f'd/R = {d}:  1 + d_H = {1+DH[d]:.4f}',loc='left',fontsize=9.5,color=INK); a.set_xlabel(f'growth exponent of N(K)   (posing paper: {old[d]:.4f})')
    h=[plt.Line2D([],[],marker='o',ls='-',lw=3.2,color=BLUE,mec=SURF,ms=7,label='exponent; thick bar: error of the rule, thin bar: quoted error (constant free)'),plt.Line2D([],[],marker='o',ls='',mfc=SURF,mec=INK2,mew=1.5,ms=7,label='same fits without the sector correction'),plt.Rectangle((0,0),1,1,color='#e9e9e6',label='interval for 1 + d_H')]
    fig.legend(handles=h,loc='upper left',bbox_to_anchor=(0.012,0.995),ncol={1:1,2:2,3:3}[len(ds)],frameon=False,fontsize=8,labelcolor=INK2,handletextpad=0.5,columnspacing=1.6); fig.tight_layout(rect=(0,0,1,{1:0.80,2:0.86,3:0.93}[len(ds)])); f=f'{out}/fig2_exponents.png'; fig.savefig(f,dpi=170); print(f)
def fig_first(ds,out):
    import glob; D=f'{out}/../data/'; c1={6:.18,8:.12,10:.09}; c2={6:.55,8:.36,10:.26}; fig,ax=plt.subplots(1,len(ds),figsize=(max(3.0*len(ds)+0.4,5.6),3.4),squeeze=False,sharey=True); ax=ax[0]; tot=0
    for a,d in zip(ax,ds):
        F=sorted(glob.glob(D+f'first_d{d}_*.npz')+glob.glob(D+f'k1000/first_d{d}_*.npz')); q=[np.load(f) for f in F]; ks=np.concatenate([x['semiclassical'] for x in q]); ke=np.concatenate([x['exact'] for x in q]); dk=np.concatenate([x['predicted'] for x in q]); k=ks.real; tot+=len(k); clean(a)
        x=np.array([2.,k.max()*1.15]); a.plot(x,c1[d]/x,color=INK2,lw=1.2,dashes=(4,2.7),zorder=1); a.plot(x,c2[d]/x**2,color=INK2,lw=1.2,dashes=(4,2.7),zorder=1)
        a.plot(k,abs(ke-ks),'o',ms=2.2,color='#a3a3a3',mew=0,zorder=2,rasterized=True); a.plot(k,abs(ke-ks-dk),'o',ms=2.2,color=BLUE,mew=0,zorder=3,rasterized=True)
        a.set_xscale('log'); a.set_yscale('log'); a.set_xlim(1.8,1300); a.set_ylim(5e-8,0.4); a.set_xlabel('k R'); a.set_title(f'd/R = {d}: {len(k)} poles',loc='left',fontsize=9.5,color=INK)
        a.text(250,c1[d]/250*2.0,f'{c1[d]:g} / k',fontsize=8,color=INK2); a.text(2.2,c2[d]/5.5**2*0.16,f'{c2[d]:g} / k²',fontsize=8,color=INK2)
    ax[0].set_ylabel('distance from the exact pole'); h=[plt.Line2D([],[],marker='o',ls='',ms=5,color='#a3a3a3',label='semiclassical zero'),plt.Line2D([],[],marker='o',ls='',ms=5,color=BLUE,label='the same zero with the predicted first correction')]
    fig.legend(handles=h,loc='upper left',bbox_to_anchor=(0.012,0.995),ncol=2,frameon=False,fontsize=8.5,labelcolor=INK2,handletextpad=0.3); fig.tight_layout(rect=(0,0,1,0.93)); f=f'{out}/fig_first_correction.png'; fig.savefig(f,dpi=170); print(f,tot,'poles')
def plane(d,dy,secs=('A2','E','T1','T2')):
    """density of zeros per unit of K, of depth and of dimension on a grid: columns 24 per decade of K (bins of the complete lists up to 1e4, windows above), rows of height dy in -Im k; all sectors together (those that have a list at this K)"""
    import glob
    C=RULE[d][2]; Y=np.linspace(0,C,int(round(C/dy))+1); g=np.log10(1.15e4)+np.arange(-60,73)/24.; N=np.zeros((len(g),len(Y)-1)); W=np.zeros(len(g))
    for s in secs:
        y=lambda z:np.histogram(-z.imag,Y)[0]; z=np.load(f'{fit_all.DATA}d{d}_{s}_full_1e4.npz')['z']
        for i,x in enumerate(g):
            a,b=10**(x-1/48),min(10**(x+1/48),1e4)
            if b>a*1.02: N[i]+=y(z[(z.real>a)&(z.real<=b)]); W[i]+=(b-a)*DIMS[s]
        for f in glob.glob(f'{fit_all.DATA}d{d}_{s}_log_*.npz')+glob.glob(f'{fit_all.DATA}d{d}_{s}_ext_*.npz'):
            q=np.load(f)
            for j,(a,b) in enumerate(q['runs']): i=int(np.argmin(abs(g-np.log10((a+b)/2)))); N[i]+=y(q['z'][q['run']==j]); W[i]+=(b-a)*DIMS[s]
    return g,Y,N/np.maximum(W,1e-30)[:,None]/dy,W>0
def fig_bands(ds,out):
    """zeros in the plane (K, Im k), density divided by K^D_H"""
    from matplotlib.colors import LinearSegmentedColormap
    cm=LinearSegmentedColormap.from_list('b',[SURF,'#cce3fd','#9dc8f7','#6aabf1','#338ced','#2370cd','#1757ac','#0e3d7e']); cm.set_bad('#e0e0dd'); g0={6:0.849742,8:0.682295,10:0.576185}
    fig,ax=plt.subplots(len(ds),1,figsize=(7.4,1.75*len(ds)+0.75),squeeze=False,sharex=True); ax=ax[:,0]
    for a,d in zip(ax,ds):
        g,Y,R,ok=plane(d,0.01); R=np.where(ok[:,None],R/10**(g*DH[d])[:,None],np.nan); R/=np.nanmean(np.where(g[:,None]>np.log10(300),R,np.nan)); e=10**np.append(g-1/48,g[-1]+1/48)
        im=a.pcolormesh(e,-Y,R.T,cmap=cm,vmin=0,vmax=5,rasterized=True); a.set_xscale('log'); a.set_xlim(1e2,1.3e7); a.set_ylim(-Y[-1],-0.8*g0[d]/2)
        for s in ('top','right'): a.spines[s].set_visible(False)
        a.tick_params(length=0); P=3**(1/DH[d]); x=e[-1]/P
        while x>1.05e2: a.axvline(x,color=INK2,lw=0.9,dashes=(4,2.7)); x/=P
        a.axhline(-g0[d]/2,color=INK2,lw=0.9,dashes=(1,2)); a.text(1.34e7,-g0[d]/2,'$\\gamma_0/2$',fontsize=8,color=INK2,va='center'); [a.plot([1.3e7,1.42e7],[-c,-c],color=INK,lw=1.4,clip_on=False) for c in RULE[d]]
        a.text(1.62e7,-RULE[d][1],'C',fontsize=8,color=INK,va='center'); a.set_title(f'd/R = {d}   (dashed: one period, a factor {P:.1f} in K)',loc='left',fontsize=9.5,color=INK); a.set_ylabel('Im k R')
    ax[-1].set_xlabel('K R'); fig.tight_layout(rect=(0,0,0.93,1)); c=fig.add_axes([0.945,0.36,0.014,0.3]); b=fig.colorbar(im,cax=c,extend='max'); b.outline.set_visible(False); c.tick_params(length=0,labelsize=8); c.set_title('density',fontsize=8,color=INK2,loc='left'); f=f'{out}/fig_bands.png'; fig.savefig(f,dpi=170); print(f)
if __name__=='__main__':
    import glob
    ds=[int(x) for x in sys.argv[1].split(',')]; out=sys.argv[2]; os.makedirs(out,exist_ok=True)
    for d in ds: fig1(d,out)
    ok=[d for d in ds if os.path.exists(f'{out}/../data/exponents_nocorr_d{d}.json')]
    if ok: fig2(ok,out)
    ok=[d for d in ds if glob.glob(f'{out}/../data/first_d{d}_*.npz')]
    if ok: fig_first(ok,out)
    fig_bands(ds,out)
