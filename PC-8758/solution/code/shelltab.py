#!/usr/bin/env python3
"""tables and figure of ln P_a/P_b against k without a fit (evaporation, models without evaporation). Writes solution/main/m4_shell.txt (main text), solution/tables/shell_all.txt (appendix), solution/fig_slow.png.
 usage: shelltab.py [nofig]"""
import sys,numpy as np; sys.path.insert(0,'./src'); import gls
from gls import Data
S='./solution/'; E=[.09,.12,.17,.24,.33,.42,.52,.65,.8,1.0]; ALL=[16,24,32,48,64,96,128,192,256]; R0='./data/red'; NAME={'0':'m = 0','1':'m = 1'}
SETS=[(2,'0e5','0','1/32'),(2,'1e5','1','1/32'),(3,'0e5','0','1/32'),(3,'1e5','1','1/32'),(4,'0e5','0','1/32'),(4,'1e5','1','1/32'),(4,'0e6','0','1/64'),(4,'1e6','1','1/64'),(5,'0e6','0','1/64'),(5,'1e6','1','1/64')]
PURE=[(2,'1','0'),(3,'1','0'),(4,'1','0'),(5,'1','0'),(3,'0f2q8','0'),(3,'0f3q16','0'),(3,'1f2q8','1'),(3,'1f3q16','1')]
C={}
def data(D,a,b):
    gls.RED=R0+('_d2s' if D==2 else ''); return Data(D,[a,b],ALL)
def shell(D,a,b,ed=E):
    """list of (k, value, error) per shell (None if empty), averaged with inverse variances over all orbits and sizes"""
    X=data(D,a,b); k=[];v=[];e=[]
    for L in ALL:
        if (a,L) not in X.sets or (b,L) not in X.sets: continue
        ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}
        for i in set(ia)&set(ib): k.append(2*np.pi*np.sqrt(X.n2[i])/L); v.append(X.y[(a,L)][ia[i]]-X.y[(b,L)][ib[i]]); e.append(np.hypot(X.e[(a,L)][ia[i]],X.e[(b,L)][ib[i]]))
    k,v,e=map(np.array,(k,v,e)); o=[]
    for p,q in zip(ed[:-1],ed[1:]):
        m=(k>=p)&(k<q) if len(k) else np.zeros(0,bool)
        if m.any(): w=1/e[m]**2; o.append(((k[m]*w).sum()/w.sum(),(v[m]*w).sum()/w.sum(),w.sum()**-.5))
        else: o.append(None)
    return o
def num(v,e): n=4 if e<.00995 else 3; return f'{v:+.{n}f}({max(1,round(e*10**n))})'
if __name__=='__main__':
    H=['0.90','0.73','0.59','0.48','0.38','0.29','0.21','0.14','0.10']; ap=['| d | models | p- | '+' | '.join(('k = ' if i==0 else '')+h for i,h in enumerate(H))+' |','|'+'---|'*(3+len(H))]; mt=['| d | model, p- | k = 0.90 | 0.59 | 0.48 | 0.38 | 0.29 | 0.21 | 0.14 | 0.10 |','|'+'---|'*10]
    for D,a,b,p in SETS:
        s=shell(D,a,b)[::-1]
        if all(x is None for x in s): continue
        C[(D,a)]=s; g=[i for i,x in enumerate(s) if x and x[2]<.02]; m=min(g,key=lambda i:s[i][1]); turn=any(s[i][1]-s[m][1]>3*np.hypot(s[i][2],s[m][2]) for i in g if i>m)
        c=['-' if (x is None or x[2]>.03) else ('**'+num(x[1],x[2])+'**' if (i==m and turn) else num(x[1],x[2])) for i,x in enumerate(s)]; ap.append(f'| {D} | {a} / {b} | {p} | '+' | '.join(c)+' |')
        if (D,p)!=(4,'1/64') or (4,'0e5') not in C: mt.append(f'| {D} | {NAME[b]}, {p} | '+' | '.join(c[i] for i in (0,2,3,4,5,6,7,8))+' |')
    for D,a,b in PURE:
        s=shell(D,a,b)[::-1]; C[(D,a+'/'+b)]=s; ap.append(f'| {D} | {a} / {b} | 0 | '+' | '.join('-' if (x is None or x[2]>.03) else num(x[1],x[2]) for x in s)+' |')
    open(S+'tables/shell_all.txt','w').write('\n'.join(ap)+'\n'); open(S+'main/m4_shell.txt','w').write('\n'.join(mt)+'\n'); print('\n'.join(ap)); print(); print('\n'.join(mt))
    if 'nofig' in sys.argv: sys.exit()
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    INK,INK2,GRID='#191919','#666666','#e3e3e3'; COL={'0':'#257de0','1':'#f47230'}; ED=[.085,.105,.13,.16,.2,.25,.31,.385,.48,.6,.75,.95]
    PAN=[(2,'5','1/32'),(3,'5','1/32'),(4,'5' if (4,'0e5') in C and (4,'1e5') in C else '6','1/32' if (4,'0e5') in C and (4,'1e5') in C else '1/64'),(5,'6','1/64')]
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2}); fig,ax=plt.subplots(1,4,figsize=(13.2,4.1),facecolor='white'); out=[]
    for a,(D,k_,p) in zip(ax,PAN):
        lo=[];hi=[]
        for m in ('0','1'):
            if (D,f'{m}e{k_}') not in C: continue
            s=[x for x in shell(D,f'{m}e{k_}',m,ED) if x and x[2]<.0125]; k,v,e=np.array(s).T; a.plot(k,v,color=COL[m],lw=1.6,zorder=4); a.errorbar(k,v,e,fmt='o',ms=7,color=COL[m],mec='white',mew=1.2,elinewidth=1.6,zorder=5); lo.append((v-e).min()); hi.append((v+e).max()); out+=[f'| {D} | m = {m} | {p} | {x:.3f} | {y:.4f} | {z:.4f} |' for x,y,z in s]
        c=(min(lo)+max(hi))/2; h=max(max(hi)-min(lo),.1)*.57; a.set_ylim(c-h,c+h); a.set_xscale('log'); a.set_xlim(.085,1.0); a.set_xticks([.1,.2,.5,1.]); a.set_xticklabels(['0.1','0.2','0.5','1']); a.minorticks_off(); a.tick_params(length=0); a.grid(True,axis='y',color=GRID,lw=1); a.set_axisbelow(True)
        for s_ in a.spines.values(): s_.set_visible(False)
        a.set_title(f'd = {D}, p₋ = {p}',loc='left',fontsize=11,fontweight='bold',color=INK,pad=8); a.set_xlabel('wave number k')
    ax[0].set_ylabel('ln [P(evaporation) / P(none)]')
    fig.legend([plt.Line2D([],[],marker='o',color=COL[m],lw=1.6,ms=7,mec='white') for m in ('0','1')],['single step, m = 0','RSOS, m = 1'],loc='lower center',ncol=2,frameon=False,fontsize=9.5); fig.tight_layout(rect=(0,.07,1,1)); fig.savefig(S+'fig_slow.png',dpi=160)
    open(S+'tables/fig_slow.txt','w').write('| d | model | p- | k | ln P(ev)/P(pure) | error |\n|---|---|---|---|---|---|\n'+'\n'.join(out)+'\n'); print('figure written',len(out),'points')
