#!/usr/bin/env python3
"""alpha of form (a) as a function of a given slow amplitude b (same in both models), one panel per dimension; published value as grey band, 1/d dashed, measured amplitude as a dark marker.
 reads tables/headline_bs.json (src/bslopetab.py) and tables/headline_slow.json. writes solution/fig_bslope.png"""
import json,os,numpy as np,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker
S='./solution/'; INK,INK2,GRID,BLUE,GRAY='#191919','#666666','#e3e3e3','#257de0','#8c8c8c'
PUB={3:(.3135,.0015),4:(.2537,.0008),5:(.232,.007),6:(.197,.008)}; B=json.load(open(S+'tables/headline_bs.json')); M=json.load(open(S+'tables/headline_slow.json')); Ds=[d for d in (3,4,5,6) if f'd{d}' in B]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2}); fig,ax=plt.subplots(1,len(Ds),figsize=(3.75*len(Ds)+.3,4.3),facecolor='white',squeeze=False); x=np.array([-.05,.42])
for a,d in zip(ax[0],Ds):
    q=B[f'd{d}']; y=q['a0']+q['slope']*x; e=q['e0']; p,ep=PUB[d]; lo=min(y[0]-e,p-ep,1/d if d>3 else 9); hi=max(y[1]+e,p+ep); a.set_ylim(lo-.10*(hi-lo),hi+.06*(hi-lo)); a.set_xlim(*x)
    a.axhspan(p-ep,p+ep,color=GRAY,alpha=.28,lw=0,zorder=1); a.axhline(p,color=GRAY,lw=1.6,zorder=2); a.text(.41,p+max(ep,.012*(hi-lo))+.012*(hi-lo),f'published {p}({round(ep*10**len(str(p).split(".")[1])):.0f})',ha='right',va='bottom',fontsize=9,color=INK2) if d==4 else a.text(-.04,p+ep+.012*(hi-lo),f'published {p}({round(ep*10**len(str(p).split(".")[1])):.0f})',ha='left',va='bottom',fontsize=9,color=INK2)
    if d>3: a.axhline(1/d,color=INK2,lw=1.5,dashes=(5,3),zorder=2); a.text(.41,1/d-.018*(hi-lo),f'1/d = {1/d:.4f}',ha='right',va='top',fontsize=9,color=INK2)
    a.fill_between(x,y-e,y+e,color=BLUE,alpha=.22,lw=0,zorder=3); a.plot(x,y,color=BLUE,lw=2,zorder=4)
    m=M.get(f'd{d}')
    if m: b,eb=m['b'],m['eb']; v=q['a0']+q['slope']*b; a.plot([b-eb,b+eb],[v,v],color=INK,lw=2,solid_capstyle='round',zorder=5); a.plot([b],[v],'o',ms=8.5,color=INK,mec='white',mew=1.6,zorder=6)
    a.set_title(f'd = {d}'+('' if m else '  (amplitude not measured)'),loc='left',fontsize=11,fontweight='bold',color=INK,pad=8); a.set_xlabel('slow amplitude b'); a.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(.1)); a.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(6)); a.yaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter('%.3f')); a.grid(True,axis='y',color=GRID,lw=1); a.set_axisbelow(True); a.tick_params(length=0); [s.set_visible(False) for s in a.spines.values()]
ax[0,0].set_ylabel('α fitted with a slow term of amplitude b')
h=[plt.Line2D([],[],color=BLUE,lw=2),plt.Line2D([],[],marker='o',color=INK,lw=2,ms=8,mec='white'),plt.Line2D([],[],color=GRAY,lw=6,alpha=.5)]; fig.legend(h,['this work, ± 1 standard error','measured amplitude b (skewness and powers)','published value'],loc='lower center',ncol=3,frameon=False,fontsize=9); fig.tight_layout(rect=(0,.07,1,1)); fig.savefig(S+'fig_bslope.png',dpi=160); print('written',Ds)
