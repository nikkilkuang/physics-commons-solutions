#!/usr/bin/env python3
"""figure of the final document: roughness exponents with standard errors, published values and this work, one panel per dimension; reads solution/tables/headline_d{D}.json. writes solution/fig_alpha.png"""
import json,os,matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.ticker
S='./solution/'; INK,INK2,GRID,BLUE,GRAY='#191919','#666666','#e3e3e3','#257de0','#8c8c8c'
PUB={4:[('RSOS, L ≤ 128, 1210.2512',.2537,.0008),('RSOS, L ≤ 28, cond-mat/0005105',.255,.003),('RSOS, from β = 0.158(6), quoted in 1603.08457',.273,.009),('growth exponents, 2212.03847',.264,.009),('ballistic deposition, 1603.08457',.251,.005),('d-mer, from β = 0.15(1), 0907.3297',.261,.015),('d-mer, 0907.3297',.245,.005),('RSOS 1993, quoted in 0907.3297',.245,.001)],5:[('polymer, L ≤ 32 (Kim 2019)',.232,.007),('growth exponents, 2212.03847',.225,.008),('d-mer, 0907.3297',.22,.01),('d-mer, from β = 0.115(5), 0907.3297',.206,.008),('RSOS, L ≤ 15, cond-mat/0105158',.205,.015),('RSOS 1993, from β = 0.11(1)',.198,.016)],6:[('polymer, L ≤ 32 (Kim 2019)',.197,.008),('growth exponents, 2212.03847',.197,.008)]}
SL=json.load(open(S+'tables/headline_slow.json')) if os.path.exists(S+'tables/headline_slow.json') else {}
Ds=[d for d in (4,5,6) if os.path.exists(S+f'tables/headline_d{d}.json')]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK})
rows={d:[(n,v,e,GRAY) for n,v,e in PUB[d]]+[(lab,h[k]['alpha'],h[k]['err'],BLUE) for lab,k in (('(b2) with slow term ∝ k^0.5','k05_03'),('slow term measured (skewness)','slow'),('(b) with slow term ∝ k','k1_03'),('(a) without slow term','protocol')) if k in h] for d in Ds for h in [dict(json.load(open(S+f'tables/headline_d{d}.json')),**({'slow':SL[f'd{d}']} if f'd{d}' in SL else {}))]}
fig,ax=plt.subplots(len(Ds),1,figsize=(8.8,.55+sum(.36*len(rows[d])+.85 for d in Ds)),gridspec_kw=dict(height_ratios=[len(rows[d])+.6 for d in Ds]),squeeze=False,facecolor='white')
for a,d in zip(ax[:,0],Ds):
    r=rows[d]; n=len(r); lo=min(v-e for _,v,e,_ in r); hi=max(v+e for _,v,e,_ in r); pad=.06*(hi-lo); a.set_xlim(lo-pad,hi+pad); a.set_ylim(n-.4,-.85); a.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(.005 if hi-lo<.03 else .01 if hi-lo<.08 else .02))
    a.axvline(1/d,color=INK2,lw=1.5,dashes=(5,3),zorder=2); a.text(1/d,-.62,f' 1/d = {1/d:.4f}',color=INK2,ha='left',va='center',fontsize=9)
    for i,(nm,v,e,c) in enumerate(r):
        a.plot([v-e,v+e],[i,i],color=c,lw=2,solid_capstyle='round',zorder=3); a.plot([v],[i],'o',ms=8,color=c,mec='white',mew=1.6,zorder=4); a.text(1.03,i,f'{v:.4f} ± {e:.4f}' if c==BLUE or e<.001 else f'{v:.3f} ± {e:.3f}',transform=a.get_yaxis_transform(),ha='left',va='center',fontsize=9,color=INK)
    a.set_yticks(range(n)); a.set_yticklabels([q[0] for q in r]); a.tick_params(length=0); a.xaxis.grid(True,color=GRID,lw=1); a.set_axisbelow(True)
    for s in a.spines.values(): s.set_visible(False)
    a.set_title(f'd = {d}'+(' (preliminary: L ≤ 64)' if d==4 and max(json.load(open(S+f"tables/headline_d{d}.json"))['L']['0'])<=64 else ''),loc='left',fontsize=11,fontweight='bold',color=INK,x=0,pad=6)
ax[-1,0].set_xlabel('roughness exponent α (bars: one standard error)')
h=[plt.Line2D([],[],marker='o',color=c,lw=2,ms=7,mec='white') for c in (BLUE,GRAY)]; fig.legend(h,['this work','published'],loc='upper right',ncol=2,frameon=False,fontsize=9,bbox_to_anchor=(.99,1.0))
fig.tight_layout(rect=(0,0,1,.985)); fig.savefig(S+'fig_alpha.png',dpi=160); print('written',Ds)
