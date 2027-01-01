"""figures of solution.md -> ../fig/*.png (needs matplotlib).  usage: figures.py [output directory]"""
import os
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import sys; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.append(os.path.join(HERE,'..','pylib'))
import json,math,numpy as np
from scipy.interpolate import PchipInterpolator
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from at7 import *
from table7 import load,budget,XI
import build_solution as bs
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(bs.OUT,'fig'); os.makedirs(OUT,exist_ok=True)
S1,S2,INK,INK2,GRID='#257de0','#f47230','#191919','#666666','#e4e4e4'
plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','axes.edgecolor':'#bdbdbd','axes.linewidth':.8,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2,'text.color':INK,'axes.grid':True,'grid.color':GRID,'grid.linewidth':.8,'axes.axisbelow':True,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':170,'figure.facecolor':'white'})
def ref(ax,y,txt,x=.99,ha='right',dy=3,va='bottom'): ax.axhline(y,color=INK2,lw=1.5,dashes=(4,2.7),zorder=1.5); ax.annotate(txt,(x,y),xycoords=('axes fraction','data'),xytext=(0,dy),textcoords='offset points',ha=ha,va=va,color=INK2,fontsize=8)
def curves(D,R,xi):
    """low-parameter fit of Section 5.2 (computed terms only, relations imposed, l>=14) evaluated at many sizes: x_sigma(l) and x_t(l)/4x_p(l) per geometry"""
    from checks7 import KEEP
    from record7 import from_result
    from predtools import dummy
    r=load(xi)['ref']; S=dict(START); S[xi]=from_result(r); D2={k:v for k,v in D.items() if k[0]==xi}; R2_={k:v for k,v in R.items() if k[0]==xi}; new=[]
    for g,X,s,l,ns in (('diag',D2,'N','lnq0',(9,11,13,15,17,19,21,24,28,34,42,52,66,86,115,160,240,400,800,2000,8000,10**5)),('row',R2_,'L','lnL0',(11,13,15,17,19,21,24,28,34,42,52,66,86,115,160,240,400,800,2000,8000,10**5))):
        for n in ns:
            if (xi,n) not in X: dummy(X,xi,n,s,l); new.append((g,n))
        for n in [n for n in sizes(X,xi) if (n*R2 if g=='diag' else n)<14 and (g,n) not in new and (n*R2 if g=='diag' else n)>=9.9]: new.append((g,n))      # small sizes: not fitted, but drawn
    q=fit(D2,R2_,xi,start=S,lmin=14.,mini=True,keep=KEEP,fix=('s','t','pl','c'),full=True,nit=80,ghost=lambda g,n:(g,n) in new); o={}
    for (g,n,k),rs,er in [(t,rs,er) for t,rs,er in q['ghost']]+[(t,rs,0.) for t,rs in q['res'] if t[:2] not in new]:
        if k in ('s','p','t'): X,O=(D2,DIA) if g=='diag' else (R2_,ROW); o.setdefault((g,n),{})[k]=float(val(X[(xi,n)],O[k],q['Tc'])[0])-rs
    return q,{g:(np.array([n*R2 if g=='diag' else n for (h,n) in sorted(o) if h==g],float),np.array([o[h,n]['s'] for (h,n) in sorted(o) if h==g]),np.array([o[h,n]['t']/4/o[h,n]['p'] for (h,n) in sorted(o) if h==g])) for g in ('diag','row')}
def fss():
    D=load_diag(); R=load_row(); fig,A=plt.subplots(2,3,figsize=(9.4,5.6),sharex=True)
    for c,xi in enumerate((.2,1.0,2.2)):
        q,C=curves(D,R,xi); T=q['Tc']
        for g,X,O,col,mk in (('diag',D,DIA,S1,'o'),('row',R,ROW,S2,'s')):
            L,xs,rt=C[g]; ns=[n for n in sizes(X,xi) if (n*R2 if g=='diag' else n)>=9.9]; l=np.array([n*R2 if g=='diag' else n for n in ns]); v=lambda k:np.array([val(X[(xi,n)],O[k],T)[0] for n in ns]); cs=lambda y:PchipInterpolator(np.log(L),y); u=np.r_[np.geomspace(1/L[-1],1e-3,60),np.linspace(1e-3,1/L[0],300)[1:]]
            for ax,y,d in ((A[0,c],xs,v('s')),(A[1,c],rt,v('t')/(4*v('p')))): ax.plot(u,cs(y)(-np.log(u)),color=col,lw=2,solid_capstyle='round',zorder=2); ax.plot(1/l,d,mk,ms=6.5,color=col,mec='white',mew=1.2,zorder=3,label={'diag':'diagonal geometry','row':'row geometry'}[g])
        A[0,c].set_title(f'ξ = {xi:g}   (x$_p$ = {q["xp"][0]:.3f})',fontsize=9.5,loc='left'); A[1,c].set_xlabel('1/ℓ')
        ref(A[0,c],.125,'1/8'); ref(A[1,c],1.,'1',x=(.99,.99,.62)[c],dy=(-3,3,-3)[c],va=('top','bottom','top')[c])
    A[0,0].set_ylabel('x$_σ$(ℓ)'); A[1,0].set_ylabel('x$_t$(ℓ) / 4x$_p$(ℓ)'); A[0,0].set_xlim(0,.104); A[0,0].set_xticks([0,.05,.1]); h,l=A[0,0].get_legend_handles_labels(); fig.legend(h,l,loc='upper right',ncol=2,frameon=False,fontsize=9,bbox_to_anchor=(.99,.945)); fig.suptitle('Transfer-matrix levels at T$_c$ (symbols); computed corrections with the Ashkin–Teller relations imposed, fitted for ℓ ≥ 14 (lines)',x=.01,ha='left',fontsize=10.5); fig.tight_layout(rect=(0,0,1,.93)); fig.savefig(os.path.join(OUT,'finite_size.png')); plt.close(fig)
def test():
    TS=bs.endnum()[2]
    LI=bs.J('check_light'); MF=bs.J('check_minfree'); T=np.array([bs.tot(x,'Tc')[0] for x in XI]); fig,A=plt.subplots(2,3,figsize=(9.4,5.2),sharex=True)
    nn=(float('nan'),)*2; lev=(('1  exponents only',[nn if r.get('atmin') else r['s'] for r in LI],[nn if r.get('atmin') else r['rt'] for r in LI]),('2  computed corrections',[bs.lowval(m,'xs') for m in MF],[bs.lowval(m,'rt') for m in MF]),('3  reference fits',[bs.tot(x,'xs') for x in XI],[bs.tot(x,'rt') for x in XI])); FL=[([False]*len(XI),)*2,([False]*len(XI),[bool((m.get('16+') or {}).get('run')) for m in MF]),([False]*len(XI),[bool(bs.REC[x]['ref'].get('run')) for x in XI])]; Y=((.108,.142),(.88,1.12)),((.121,.129),(.992,1.008)),((.121,.129),(.992,1.008))
    for c,(t,a,b) in enumerate(lev):
        for i,(v,rf,tx) in enumerate(((a,.125,'1/8'),(b,1.,'1'))):
            ax=A[i,c]; v=np.array(v); ax.errorbar(T,v[:,0],v[:,1],fmt='o',ms=6,color=S1,mec='white',mew=1.,elinewidth=1.5,capsize=0,zorder=3); fl=np.array(FL[c][i]); ax.plot(T[fl],v[fl,0],'o',ms=5.2,mfc='white',mec=S1,mew=1.5,zorder=4); ax.set_ylim(*Y[c][i]); ref(ax,rf,tx,x=.43,ha='center')
            for z,nm in ((.6599,'KT'),(TS,'Potts')): ax.axvline(z,color='#bdbdbd',lw=1,zorder=1)
            out_=[(z,y_,e_) for z,x_,y_,e_ in zip(XI,T,*v.T) if y_==y_ and not Y[c][i][0]<y_<Y[c][i][1]]; d_=3 if i==0 else 2
            if out_: ax.annotate('not shown (ξ = '+', '.join(f'{z:g}' for z,_,_ in out_)+'):\n'+', '.join(f'{y_:.{d_}f}({e_*10**d_:.0f})' for _,y_,e_ in out_),(.3,.03),xycoords='axes fraction',ha='left',va='bottom',fontsize=7.5,color=INK2)
        A[0,c].set_title(t,fontsize=9.5,loc='left'); A[1,c].set_xlabel('T$_c$(ξ)')
    A[0,2].annotate('close\npacking',(.6599,Y[2][0][1]*.9992),xytext=(-3,0),textcoords='offset points',ha='right',va='top',fontsize=7.5,color=INK2); A[0,2].annotate('end point\n(Potts)',(TS,Y[2][0][1]*.9992),xytext=(3,0),textcoords='offset points',ha='left',va='top',fontsize=7.5,color=INK2)
    A[0,0].set_ylabel('x$_σ$'); A[1,0].set_ylabel('x$_t$ / 4x$_p$'); A[0,0].set_xlim(.302,.671); fig.suptitle(f'Extrapolated values at {len(XI)} fugacities for three levels of theoretical input (level 1: larger vertical scale)',x=.01,ha='left',fontsize=10.5); fig.tight_layout(rect=(0,0,1,.98)); fig.savefig(os.path.join(OUT,'test.png')); plt.close(fig)
def lit():
    J_=json.load(open(os.path.join(DATA,'lit/chatelain_figs.json')))['Fig17']['symbols']; fig,ax=plt.subplots(figsize=(6.2,4.4)); r=np.linspace(0,1.,200); ax.plot(r,6/(4-r),color=INK2,lw=1.5,dashes=(4,2.7),zorder=1.5)
    P=[(x,y) for c,t,x,y in J_]; ax.plot(*zip(*P),'s',ms=5.5,color=S2,mec='white',mew=.9,zorder=2.5,label='corner transfer matrix (arXiv:2401.14830)')
    v=[]; first=XI[0]
    for x in XI:
        q=load(x)['ref']; xp=q['xp'][0]; xt=q['x_t'][0]
        if q['xp'][1]<.003: v.append(((2-xt)/(2-xp),2-xp)); last=x      # xi=3.5: the asymptotic x_p is not determined
    ax.plot(*zip(*v),'o',ms=7,color=S1,mec='white',mew=1.2,zorder=3,label=f'this work, ξ = {first:g} … {last:g}'); ax.set_xlabel('y$_t$ / y$_h$'); ax.set_ylabel('y$_h$ = 2 − x$_p$'); ax.annotate('Ashkin–Teller line\ny$_t$ = 4y$_h$ − 6',(.42,6/(4-.42)),xytext=(14,-34),textcoords='offset points',color=INK2,fontsize=8.5,arrowprops=dict(arrowstyle='-',color='#bdbdbd',lw=.8)); ax.legend(frameon=False,loc='lower right',fontsize=8.5); ax.set_title('Polarization and thermal exponents along the line',fontsize=10.5,loc='left'); fig.tight_layout(); fig.savefig(os.path.join(OUT,'literature.png')); plt.close(fig)
def pairs():
    """differences between a level (even N, interpolated) and its partner (odd N) at T_c against the circumference, and pure powers with the exponents 16x_p-2, 1/x_p-2 through the last point"""
    P={r['xi']:r for r in bs.J('check_pairs')}; C=('#9cc4f5','#5f9fec','#257de0','#123f7d'); fig,A=plt.subplots(1,2,figsize=(9.4,3.9))
    for ax,k,w,X,t in ((A[0],'t',0,(1.0,1.8,2.6,3.4),'x$_t$ − partner'),(A[1],'pl',1,(.6,.4,.2,.05),'x$_{plaq}$ − partner')):
        for c,x in zip(C,X):
            v=P[x][k]['val']; l=np.array([a[0]*R2 for a in v]); y=np.array([a[1]-a[2] for a in v]); u=np.geomspace(l[0]*.93,46,50); ax.plot(u,y[-1]*(u/l[-1])**-P[x]['w'][w],color=c,lw=1.5,dashes=(4,2.7),zorder=2); ax.plot(l,y,'o',ms=6.5,color=c,mec='white',mew=1.2,zorder=3)
            ax.annotate(f'ξ = {x:g}',(46,y[-1]*(46/l[-1])**-P[x]['w'][w]),xytext=(4,0),textcoords='offset points',va='center',fontsize=8.5,color=INK)
        ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(11,68); ax.set_xticks([12,16,20,30,40]); ax.set_xticklabels(['12','16','20','30','40']); ax.minorticks_off(); ax.set_xlabel('circumference ℓ'); ax.set_title(t,fontsize=9.5,loc='left')
        lo,hi=ax.get_ylim(); tk=[a*10**b for b in range(-5,1) for a in (1,2,5) if lo<=a*10**b<=hi]; ax.set_yticks(tk); ax.set_yticklabels([f'{a:g}' for a in tk])
    fig.suptitle('Difference between a level and its partner at T$_c$ (symbols) and powers with exponents 16x$_p$ − 2 (left), 1/x$_p$ − 2 (right)',x=.01,ha='left',fontsize=10.5); fig.tight_layout(rect=(0,0,1,.97)); fig.savefig(os.path.join(OUT,'pairs.png')); plt.close(fig)
def twist():
    """levels of dimension 5/8 (not used in the fits): measured and calculated without a free parameter, the size that exists at all fugacities"""
    o=bs.twdata(); n=min(max(v) for v in o.values()); X=sorted(o); fig,A=plt.subplots(1,2,figsize=(9.4,3.7))
    for ax,m,c,t in ((A[0],'x','xth','x from the modulus of the eigenvalue'),(A[1],'im','im2','I from its phase')):
        ax.plot(X,[o[x][n][c] for x in X],color=S2,lw=2,solid_capstyle='round',zorder=2,label='calculated, no free parameter'); ax.plot(X,[o[x][n][m] for x in X],'o',ms=6.5,color=S1,mec='white',mew=1.2,zorder=3,label='transfer matrix'); ax.set_xlabel('ξ'); ax.set_title(t,fontsize=9.5,loc='left')
    ref(A[0],.625,'5/8'); A[0].set_ylim(.495,.64); ref(A[1],0.,'0'); A[1].legend(frameon=False,loc='upper left',fontsize=9)
    fig.suptitle(f'Levels of dimension 5/8 in the sector with odd N, N = {n}',x=.01,ha='left',fontsize=10.5); fig.tight_layout(rect=(0,0,1,.97)); fig.savefig(os.path.join(OUT,'twist58.png')); plt.close(fig)
def nofit():
    """Section 3: ratio of the pair means at the temperature where x_p equals its partner level (crossing7.py); right: limits for all xi"""
    C={c['xi']:c for c in bs.J('check_crossing')}; fig,(a,b)=plt.subplots(1,2,figsize=(9.4,3.7),gridspec_kw=dict(width_ratios=(1,1.15)))
    for x in (.3,.4,.6,1.0,3.4):
        r=C[x]['rows']; u=np.array([1/q['N']**2 for q in r]); y=np.array([q['rm'] for q in r]); h=sorted((1/int(n)**2,v) for n,v in C[x]['th']['R'].items()); a.plot([q for q,_ in h],[v for _,v in h],'-',color=S1,lw=1.6,zorder=2,solid_capstyle='round'); a.plot(u,y,'o',ms=6.5,color=S1,mec='white',mew=1.2,zorder=3)
        a.annotate(f'ξ = {x:g}',(u[0],y[0]),xytext=(8,0),textcoords='offset points',va='center',fontsize=8.5,color=INK)
    a.set_xlim(0,.0147); a.set_ylim(.981,1.0165); a.set_xlabel('1/N²   (N = 9 … 21)'); a.set_title('R: transfer matrix (points), calculated (lines)',fontsize=9.5,loc='left'); ref(a,1.,'1',x=.99,dy=-3,va='top'); a.xaxis.grid(False)
    X=[x for x in C if x>.1]
    for k,col,mk,lb,dx in (('two',S1,'o','power N$^{−2}$, N = 19, 21',-.055),('three',S2,'s','free power, N = 17, 19, 21',.055)): b.plot([x+dx for x in X],[C[x]['rm'][k] for x in X],mk,ms=5.5,color=col,mec='white',mew=1.2,zorder=3,label=lb)
    for i,x in enumerate(x for x in X if bs.NOFIT[0]<=x<=bs.NOFIT[1]): v=[t[1] for t in C[x]['slow'][:3]]; b.plot([x,x],[min(v)-.0001,max(v)+.0001],'-',color='#8a8a86',lw=3.5,solid_capstyle='butt',zorder=2,label='N$^{−2}$ and N$^{−2x_p}$ (range for N ≥ 11, 13, 15)' if i==0 else None)
    b.set_xlim(0,3.65); b.set_ylim(.991,1.0125); b.set_yticks([.992,.996,1.,1.004,1.008,1.012]); b.set_xlabel('ξ'); b.set_title('Limit N → ∞ of R from simple extrapolations',fontsize=9.5,loc='left'); ref(b,1.,'x$_t$ = 4x$_p$',x=.99,dy=-3,va='top'); b.xaxis.grid(False); b.legend(frameon=False,fontsize=8.5,loc='upper right',handletextpad=.3)
    fig.suptitle('Test without a fit: R = (x$_t$ + x̃$_t$) / 4(x$_p$ + x̃$_p$) from the raw levels',x=.01,ha='left',fontsize=10.5); fig.tight_layout(rect=(0,0,1,.95)); fig.savefig(f'{OUT}/nofit.png'); plt.close(fig)
def crossing():
    """the two lowest levels of the sector of the energy level at xi=.001 (measured) relative to their mean, and the energy level and marginal-operator level of the two-level model (twolevel7.py)"""
    L=bs.twolev()['levels']; fig,A=plt.subplots(1,2,figsize=(9.4,3.7),sharex=True)
    for ax,g,t in ((A[0],'d','diagonal geometry'),(A[1],'r','row geometry')):
        q=sorted((int(k.split()[2])*(R2 if g=='d' else 1),v) for k,v in L.items() if k.startswith('0.001 '+g)); q=[(l,v) for l,v in q if l>=11.5]; l=np.array([a for a,_ in q]); G=500*np.array([v['gap'] for _,v in q]); d=500*np.array([v['delta'] for _,v in q])
        ax.plot(l,-d,color=S1,lw=2,solid_capstyle='round',zorder=2,label='energy level (model)'); ax.plot(l,d,color=S2,lw=2,solid_capstyle='round',zorder=2,label='marginal-operator level (model)'); ax.plot(l,G,'o',ms=6.5,color='#444444',mec='white',mew=1.2,zorder=3,label='transfer matrix, two lowest levels'); ax.plot(l,-G,'o',ms=6.5,color='#444444',mec='white',mew=1.2,zorder=3); ax.set_xlabel('circumference ℓ'); ax.set_title(t,fontsize=9.5,loc='left'); ax.set_xticks([12,16,20,24,28,32])
    A[0].set_ylabel('10$^3$ × (level − mean of the two)'); A[0].legend(frameon=False,fontsize=8.5,loc='upper right'); fig.suptitle('ξ = 0.001: the energy level crosses the level of the marginal operator (x$_j$ at T$_c$)',x=.01,ha='left',fontsize=10.5); fig.tight_layout(rect=(0,0,1,.97)); fig.savefig(os.path.join(OUT,'crossing.png')); plt.close(fig)
if __name__=='__main__': fss(); test(); lit(); pairs(); twist(); nofit(); crossing()
