#!/usr/bin/env python3
"""are the isotropic corrections the same function of k in all dimensions? Local exponents without any fit, minus alpha(d), against k; one panel per model.
 points: as in figure_local.py (neighbouring sizes, shells in |n|^2 with fixed weights for which the cubic terms K4 and K6 cancel, bins in k). d=2, 3: known alpha. d=4, 5, 6: alpha of the protocol fit; grey: the same points with the published alpha of the highest dimension given by PUBD.
 second output (tables/fig_collapse.txt): plotted numbers. third (tables/collapse.txt): alpha(D) as the constant that shifts the points of dimension D onto the curve of the reference dimension, for each model separately and for the mean of the two.
 usage: figure_collapse.py D:Lmin:alpha:err[:known] or D:Lmin:fit ...   'fit' = alpha of the protocol fit from tables/headline_d{D}.json; entries with 'known' are references. env PUBD: dimensions for which the points are also shown with the published alpha; KC: windows of the table"""
import sys,os,numpy as np,matplotlib
from math import factorial
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'./src'); from gls import Data
S='./solution/'; INK,INK2,GRID,GRAY='#191919','#666666','#e3e3e3','#8c8c8c'; RAMP={2:'#84b9f3',3:'#338ced',4:'#1b64be',5:'#0e3d7e',6:'#191919'}; MK={2:'o',3:'s',4:'^',5:'D',6:'v'}; PUB={4:(.2537,.0008),5:(.232,.007),6:(.197,.008)}; PUBD=[int(v) for v in os.environ.get('PUBD','4,5').split(',')]; KM=.8
ED=np.array([.06,.09,.12,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8]); SH=((2,4),(5,7),(8,10),(11,14),(15,19),(20,26),(27,35),(36,48),(49,64),(65,85),(86,110),(111,145),(146,190),(191,250),(251,330))
def ref(a):
    if a[2]=='fit': import json; h=json.load(open(S+f'tables/headline_d{a[0]}.json'))['protocol']; a[2:4]=[h['alpha'],h['err']]
    return a
P=[a.split(':') for a in sys.argv[1:]]; P=[ref(a+['0'] if a[2]=='fit' else a) for a in P if a[2]!='fit' or os.path.exists(S+f'tables/headline_d{a[0]}.json')]; P=[(int(a[0]),int(a[1]),float(a[2]),float(a[3]),a[4] if len(a)>4 else '') for a in P if os.path.exists(f'./data/red/d{a[0]}m0_L48.npz') or os.path.exists(f'./data/red/d{a[0]}m0_L24.npz')]
def mult(o,D):
    r=factorial(D)
    for v in set(o): r//=factorial(o.count(v))
    return r*2**sum(v>0 for v in o)
def local(X,D,m,Lm):
    """all local exponents of one model: list of (k, value, variance)"""
    K6=np.array([sum(v**6 for v in o)/float(sum(v*v for v in o))**3 for o in X.orbs])-15/((D+2)*(D+4)); Ls=sorted(L for (q,L) in X.sets if q==m and L>=Lm); out=[]
    for L1,L2 in zip(Ls[:-1],Ls[1:]):
        i1={i:j for j,i in enumerate(X.idx[(m,L1)])}; i2={i:j for j,i in enumerate(X.idx[(m,L2)])}; c=2*np.log(L2/L1)
        for s1,s2 in SH:
            I=[i for i in i1 if i in i2 and s1<=X.n2[i]<=s2 and 2*np.pi*np.sqrt(X.n2[i])/L1<=KM+.05]
            if len(I)<3: continue
            w=np.array([mult(X.orbs[i],D) for i in I],float); K=np.array([X.K4[I],K6[I]]) if D>2 else np.array([X.K4[I]]); G=(K*w)@K.T
            if np.linalg.cond(G)>1e5 or (D==2 and np.ptp(X.K4[I])<.3): continue
            w=w*(1-np.linalg.solve(G,K@w)@K); w/=w.sum(); e1=X.e[(m,L1)][[i1[i] for i in I]]; e2=X.e[(m,L2)][[i2[i] for i in I]]; R=X.rho[np.ix_(I,I)]; y=X.y[(m,L2)][[i2[i] for i in I]]-X.y[(m,L1)][[i1[i] for i in I]]
            v=w@(R*(np.outer(e1,e1)+np.outer(e2,e2)))@w/c**2; d_=np.log(L2/L1); k=np.exp(w@np.log(2*np.pi*np.sqrt(X.n2[I])))*np.sqrt(np.sinh(d_)/d_/(L1*L2))
            if v**.5<.012 and k<KM: out.append((k,w@y/c,v,L1))
    return out
def bins(q):
    B={}; r=[]
    for k,y,v,_ in q: B.setdefault(int(np.digitize(k,ED)),[]).append((k,y,v))
    for b in sorted(B): a=np.array(B[b]); g=1/a[:,2]; r.append(((a[:,0]*g).sum()/g.sum(),(a[:,1]*g).sum()/g.sum(),g.sum()**-.5))
    return np.array(r)
Q={}
for D,Lm,al,er,kn in P:
    X=Data(D,['1','0'],[8,12,16,24,32,48,64,96,128,192,256])
    for m in ('0','1'): Q[(D,m)]=bins(local(X,D,m,Lm))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2}); fig,ax=plt.subplots(1,2,figsize=(10.4,5.1),sharey=True,facecolor='white'); out=[]
for a,m in zip(ax,('0','1')):
    for D,Lm,al,er,kn in P:
        x,y,e=Q[(D,m)].T; ok=e<.0065; x,y,e=x[ok],y[ok],e[ok]; out+=[f'| {D} | m={m} | {u:.3f} | {v:.4f} | {s:.4f} | {v-al:+.4f} |' for u,v,s in zip(x,y,e)]
        if D in PUBD: a.errorbar(x,y-PUB[D][0],e,fmt=MK[D],ms=6.5,color=GRAY,mfc='white',mec=GRAY,mew=1.4,elinewidth=1.4,zorder=3)
        a.errorbar(x,y-al,e,fmt=MK[D],ms=7,color=RAMP[D],mec='white',mew=1.1,elinewidth=1.6,zorder=5+D)
    a.axhline(0,color=INK2,lw=1.4,dashes=(5,3),zorder=2); a.set_xlim(0,.81); a.grid(True,axis='y',color=GRID,lw=1); a.set_axisbelow(True); a.tick_params(length=0); [s.set_visible(False) for s in a.spines.values()]; a.set_title({'0':'single step, m = 0','1':'RSOS, m = 1'}[m],loc='left',fontsize=11,fontweight='bold',color=INK,pad=8); a.set_xlabel('wave number k')
ax[0].set_ylabel('local exponent minus α(d)'); nm={D:f'd = {D}, '+(kn+' ' if kn else '')+f'α = {al:.4f}' for D,_,al,_,kn in P}
h=[plt.Line2D([],[],marker=MK[D],color=RAMP[D],lw=0,ms=7,mec='white') for D,*_ in P]+[plt.Line2D([],[],marker=MK[D],color=GRAY,mfc='white',mec=GRAY,mew=1.4,lw=0,ms=6.5) for D in PUBD]
fig.legend(h,[nm[D] for D,*_ in P]+[f'd = {D}, published α = {PUB[D][0]}' for D in PUBD],loc='lower center',ncol=4,frameon=False,fontsize=9,columnspacing=1.4,handletextpad=.3); fig.tight_layout(rect=(0,.11,1,1)); fig.savefig(S+'fig_collapse.png',dpi=160)
open(S+'tables/fig_collapse.txt','w').write('| d | model | k | local exponent | error | minus alpha(d) |\n|---|---|---|---|---|---|\n'+'\n'.join(out)+'\n')
# shift onto the reference curve: smooth curve (polynomial in k) through the reference points; windows k <= KC
T=[]; KC=[float(v) for v in os.environ.get('KC','0.8,0.5').split(',')]; POW=(1.,2.,4.)
for D0,L0,a0,e0,_ in [q for q in P if q[4]]:
    for D,Lm,al,er,kn in P:
        if D<=D0: continue
        for kc in KC:
            r={}
            for m in ('0','1'):
                x,y,e=Q[(D0,m)].T; B=np.column_stack([np.ones(len(x))]+[x**p for p in POW]); W=1/np.maximum(e,3e-4)**2; C=np.linalg.inv((B*W[:,None]).T@B); p=C@((B*W[:,None]).T@y); c2r=((y-B@p)**2*W).sum(); C*=max(1,c2r/max(1,len(x)-4))
                u,v,s=Q[(D,m)].T; ok=(u>=x.min())&(u<=x.max())&(u<=kc); u,v,s=u[ok],v[ok],s[ok]
                if len(u)<2: continue
                G=np.column_stack([np.ones(len(u))]+[u**p for p in POW]); V=np.diag(s**2)+G@C@G.T; Vi=np.linalg.inv(V); z=v-G@p+a0; o=np.ones(len(z)); va=1/(o@Vi@o); sh=va*(o@Vi@z); c2=(z-sh)@Vi@(z-sh); r[m]=(sh,va**.5,c2,len(z)-1)
            if len(r)<2: continue
            mean=(r['0'][0]+r['1'][0])/2; em=np.hypot(np.hypot(r['0'][1],r['1'][1])/2,e0); T.append(f'| {D} | {D0} | {kc} | {r["0"][0]:.4f}({r["0"][1]:.4f}), {r["0"][2]:.0f}/{r["0"][3]} | {r["1"][0]:.4f}({r["1"][1]:.4f}), {r["1"][2]:.0f}/{r["1"][3]} | {mean:.4f}({em:.4f}) | {abs(r["0"][0]-r["1"][0])/2:.4f} |'+(f' {PUB[D][0]}({PUB[D][1]}) |' if D in PUB else f' {al}({er}) |'))
t='| d | reference d | k below | alpha(d) from m = 0; chi^2/ndf | alpha(d) from m = 1; chi^2/ndf | mean (statistical error) | half difference of the models | published |\n|---|---|---|---|---|---|---|---|\n'+'\n'.join(T); open(S+'tables/collapse.txt','w').write(t+'\n'); print(t); print('written',[(D,len(Q[(D,"0")]),len(Q[(D,"1")])) for D,*_ in P])
