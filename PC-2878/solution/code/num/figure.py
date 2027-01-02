"""Figure of the numerical evidence (not part of the proof) from data/margins.txt and data/actionmap_all.txt.     usage: figure.py OUT.png"""
import os,re,sys,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','data'); BLUE,INK,INK2,GRID='#257de0','#191919','#666666','#e4e4e4'
rng={}; second={}
for l in open(os.path.join(D,'margins.txt')):
    f=l.split()
    if f[0]!='mu': rng.setdefault(float(f[0]),[]).append((float(f[1]),float(f[3]),float(f[4])))
key=None
for l in open(os.path.join(D,'actionmap_all.txt')):
    m=re.match(r'mu=(\S+) k/k_c=(\S+)',l)
    if m: key=(float(m[1]),float(m[2])); continue
    f=l.split()
    if key and float(f[0])>1.000001 and key not in second: second[key]=float(f[0])          # orbits are listed by increasing action; the first one is B with ratio 1
cols=[(0.0,'μ → 0  (Hill)'),(0.1,'μ = 0.1'),(0.5,'μ = 0.5'),(0.9999,'μ = 0.9999  (almost Kepler)')]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':INK,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2})
fig,ax=plt.subplots(2,4,figsize=(11,5.9),sharex=True,sharey='row')
for j,(mu,t) in enumerate(cols):
    a,b=ax[0,j],ax[1,j]; x,lo,hi=zip(*sorted(rng[mu])); a.fill_between(x,lo,hi,color=BLUE,alpha=.10,lw=0); a.plot(x,hi,color=BLUE,lw=2,solid_capstyle='round'); a.plot(x,lo,color=BLUE,lw=2,solid_capstyle='round')
    xs,ys=zip(*sorted((f,v) for (m,f),v in second.items() if m==mu)); b.plot(xs,ys,color=BLUE,lw=2,marker='o',ms=6,mec='white',mew=1.5,solid_capstyle='round')
    a.axhline(1,color=INK2,lw=1.5,ls=(0,(4,2.7)),zorder=1); b.axhline(1,color=INK2,lw=1.5,ls=(0,(4,2.7)),zorder=1); a.set_title(t,fontsize=9.5,color=INK,loc='left')
    b.set_xlabel('k / k$_c$'); a.set_ylim(0,1.12); b.set_ylim(.88,1.68); a.set_xlim(.93,2.57); a.set_xticks([1,1.5,2,2.5])
    for q in (a,b): q.grid(True,color=GRID,lw=1); q.set_axisbelow(True); [q.spines[s].set_visible(False) for s in ('top','right','left')]; q.spines['bottom'].set_color(GRID); q.tick_params(length=0)
box=dict(fc='white',ec='none',pad=1.5); ax[0,0].text(2.55,1.035,'limit 1',ha='right',fontsize=8.5,color=INK2,bbox=box); ax[1,0].text(2.55,.915,'B = 1',ha='right',fontsize=8.5,color=INK2,bbox=box)
ax[0,0].text(1.55,.64,'range over all\nsampled points',fontsize=8.5,color=INK2,bbox=box)
fig.text(.012,.965,'Speed of the angle φ relative to ω λ(X): the proof needs values strictly between 0 and 1',fontsize=10.5,color=INK,weight='bold'); fig.text(.012,.490,'Smallest action found among closed orbits other than B, in units of the action of B',fontsize=10.5,color=INK,weight='bold')
fig.text(.012,.014,'k/k$_c$ = 1 is the critical energy E = L$_1$(μ); the energy decreases to the right.\nFloating-point numerics (77,184 phase points per parameter; symmetric and non-symmetric orbit searches), not part of the proof.',fontsize=8.2,color=INK2)
fig.subplots_adjust(left=.045,right=.99,top=.90,bottom=.145,hspace=.42,wspace=.10); fig.savefig(sys.argv[1],dpi=150,facecolor='white')
