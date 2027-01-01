#!/usr/bin/env python3
"""second figure: local exponents of the low modes against the wave number, both models, with the curves of the fit forms (b2) and (a). One panel per dimension. writes solution/fig_local.png and solution/tables/fig_local.txt (the plotted numbers)
 point: ln[P_n(L2)/P_n(L1)]/(2 ln(L2/L1)) for neighbouring sizes, averaged over the orbits of a shell in |n|^2 with fixed weights (multiplicities) for which the cubic terms K4 and K6 cancel, then averaged in bins of k (inverse variances); points with errors above .006 (d = 6: .02) are left out; all shells, also those, are counted in the lines that the program prints and in headline_loc.json (d4sh ..)
 k of a point: k^2 = (k1^2-k2^2)/(2 ln(k1/k2)), the value for which a k^2 correction gives exactly the local exponent of the finite step
 curve: alpha - k I'(k)/2 with the isotropic part I(k) of the fit. usage: figure_local.py D:Lmin [D:Lmin ..]"""
import sys,json,numpy as np,matplotlib
from math import factorial
matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0,'./src'); from gls import Data,Fit
import itertools
S='./solution/'; INK,INK2,GRID='#191919','#666666','#e3e3e3'; COL={'0':'#257de0','1':'#f47230'}; PUB={4:(.2537,.0008),5:(.232,.007),6:(.197,.008)}; SD=(.005,.01,.015,.02,.03,.04,.05,.07,.1,.14); EL={6:(.05,.02)}; ED=[.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8]
P=[tuple(int(v) for v in a.split(':')) for a in sys.argv[1:]]; out=[]; SH=[]
def mult(o,D):
    r=factorial(D)
    for v in set(o): r//=factorial(o.count(v))
    return r*2**sum(v>0 for v in o)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK,'axes.labelcolor':INK2,'xtick.color':INK2,'ytick.color':INK2})
fig,ax=plt.subplots(1,len(P),figsize=(4.9*len(P)+.6,4.7),squeeze=False,facecolor='white')
for a,(D,Lm) in zip(ax[0],P):
    X=Data(D,['1','0'],[8,12,16,24,32,48,64,96,128,192,256]); K6=np.array([sum(v**6 for v in o)/float(sum(v*v for v in o))**3 for o in X.orbs])-15/((D+2)*(D+4)); F=Fit(X,X.select(kmax=.8,Lmin=Lm)); C=['cw','c4~.3']; fits={'b2':F.run(['i2','i4~.05','iw~.1','i0.5~.3']+C,sds=SD),'protocol':F.run(['i2','i4~.05','iw~.1']+C,sds=SD)}; hi=[];lo=[];lab=[]
    for m in ('0','1'):
        Ls=sorted(L for (q,L) in X.sets if q==m and L>=Lm); B={}
        for L1,L2 in zip(Ls[:-1],Ls[1:]):
            i1={i:j for j,i in enumerate(X.idx[(m,L1)])}; i2={i:j for j,i in enumerate(X.idx[(m,L2)])}; c=2*np.log(L2/L1)
            for s1,s2 in ((2,4),(5,7),(8,10),(11,14),(15,19),(20,26),(27,35),(36,48)):
                I=[i for i in i1 if i in i2 and s1<=X.n2[i]<=s2 and 2*np.pi*np.sqrt(X.n2[i])/L1<=.85]
                if len(I)<3: continue
                w=np.array([mult(X.orbs[i],D) for i in I],float); K=np.array([X.K4[I],K6[I]]); G=(K*w)@K.T
                if np.linalg.cond(G)>1e5: continue
                w=w*(1-np.linalg.solve(G,K@w)@K); w/=w.sum(); e1=X.e[(m,L1)][[i1[i] for i in I]]; e2=X.e[(m,L2)][[i2[i] for i in I]]; R=X.rho[np.ix_(I,I)]; y=X.y[(m,L2)][[i2[i] for i in I]]-X.y[(m,L1)][[i1[i] for i in I]]
                v=w@(R*(np.outer(e1,e1)+np.outer(e2,e2)))@w/c**2; d_=np.log(L2/L1); k=np.exp(w@np.log(2*np.pi*np.sqrt(X.n2[I])))*np.sqrt(np.sinh(d_)/d_/(L1*L2))
                if k<.8: SH.append((D,m,L1,L2,s1,s2,k,float(w@y/c),float(v**.5)))
                if v**.5<EL.get(D,(.012,.006))[0]: B.setdefault(int(np.digitize(k,ED)),[]).append((k,w@y/c,v))
        x=[];y=[];e=[]
        for b in sorted(B): q=np.array(B[b]); g=1/q[:,2]; x.append((q[:,0]*g).sum()/g.sum()); y.append((q[:,1]*g).sum()/g.sum()); e.append(g.sum()**-.5)
        x,y,e=map(np.array,(x,y,e)); ok=(e<EL.get(D,(.012,.006))[1])&(x<.8); x,y,e=x[ok],y[ok],e[ok]; a.errorbar(x,y,e,fmt='o',ms=6.5,color=COL[m],mec='white',mew=1.2,elinewidth=1.6,zorder=5); hi.append((y+e).max()); lo.append((y-e).min())
        for u,v,s in zip(x,y,e): out.append(f'| {D} | m={m} | {u:.3f} | {v:.4f} | {s:.4f} |')
        t=np.linspace(0,.8,200)
        for n,ls in (('b2','-'),('protocol',(0,(4,3)))):
            o=fits[n]; d=dict(zip(o['nm'],o['p'])); g=lambda q:d.get(f'{q}[{m}]',0.); w=o['w']; f=o['alpha']-.5*(2*g('i2')*t**2+4*g('i4')*t**4+w*g('iw')*t**w+.5*g('i0.5')*t**.5); a.plot(t,f,color=COL[m],lw=1.8,ls=ls,zorder=4)
        d=dict(zip(fits['protocol']['nm'],fits['protocol']['p'])); w=fits['protocol']['w']; t0=.67 if (D,m)==(6,'1') else .56; f0=fits['protocol']['alpha']-.5*(2*d[f'i2[{m}]']*t0**2+4*d[f'i4[{m}]']*t0**4+w*d[f'iw[{m}]']*t0**w); lab.append((t0+.02,f0,f'm = {m}'))
    p,q=PUB[D]; a.axhspan(p-q,p+q,color='#d9d9d9',lw=0,zorder=1); a.text(.795,p+q+.0008,f'published {p}({q*1e4:.0f})' if D==4 else f'published {p}({q*1e3:.0f})',ha='right',va='bottom',fontsize=9,color=INK2); a.axhline(1/D,color=INK2,lw=1.4,dashes=(5,3),zorder=2); a.text(.795,1/D-.0008,f'1/d',ha='right',va='top',fontsize=9,color=INK2)
    o=fits['protocol']; a.errorbar([.014],[o['alpha']],[o['err']],fmt='D',ms=6.5,color=INK,mfc='white',mec=INK,mew=1.4,elinewidth=1.6,zorder=6,clip_on=False); o=fits['b2']; a.errorbar([-.004],[o['alpha']],[o['err']],fmt='D',ms=7,color=INK,mec='white',mew=1.2,elinewidth=1.8,zorder=7,clip_on=False); a.set_xlim(-.02,.81); L0=min(lo+[o['alpha']-o['err']]); H0=max(hi+[p+q,fits['b2']['alpha']+fits['b2']['err']]); a.set_ylim(L0-.06*(H0-L0),H0+.1*(H0-L0)); [a.text(u,v+.03*(H0-L0),q,ha='left',va='bottom',fontsize=9.5,color=INK) for u,v,q in lab]; a.grid(True,axis='y',color=GRID,lw=1); a.set_axisbelow(True); a.tick_params(length=0)
    for s in a.spines.values(): s.set_visible(False)
    a.set_title(f'd = {D}, L = {Lm} to {max(L for _,L in X.sets)}',loc='left',fontsize=11,fontweight='bold',color=INK,pad=8); a.set_xlabel('wave number k')
ax[0,0].set_ylabel('local roughness exponent of the modes')
h=[plt.Line2D([],[],marker='o',color=COL['0'],lw=0,ms=7,mec='white'),plt.Line2D([],[],marker='o',color=COL['1'],lw=0,ms=7,mec='white'),plt.Line2D([],[],color=INK2,lw=1.8),plt.Line2D([],[],color=INK2,lw=1.8,ls=(0,(4,3))),plt.Line2D([],[],marker='D',color=INK,lw=0,ms=7,mec='white'),plt.Line2D([],[],marker='D',color=INK,mfc='white',lw=0,ms=6.5,mec=INK,mew=1.4)]
fig.legend(h,['single step, m = 0','RSOS, m = 1','fit with slow term (b2)','fit without (a)','limit of (b2)','limit of (a)'],loc='lower center',ncol=6,frameon=False,fontsize=9,columnspacing=1.4,handletextpad=.5); fig.tight_layout(rect=(0,.07,1,1)); fig.savefig(S+'fig_local.png',dpi=160)
J={}
for D,_ in P:
    for m in ('0','1'):
        q=[[float(v) for v in l.strip('| ').split('|')[2:]] for l in out if l.startswith(f'| {D} | m={m} |')]; i=max(range(len(q)),key=lambda j:q[j][1]); r=min(q); J[f'd{D}m{m}']=dict(kmin=r[0],kmin_exp=r[1],kmin_err=r[2],kmax=q[i][0],max=q[i][1],max_err=q[i][2],below=round((1/D-q[i][1])/q[i][2],1))
# all shells, also those with large errors that the figure leaves out: how many lie above 1/d, and by how many errors at most
for D,_ in P:
    q=[x for x in SH if x[0]==D]; z=[(x[7]-1/D)/x[8] for x in q]; i=int(np.argmax(z)); u=q[i]; J[f'd{D}sh']=dict(n=len(q),above=sum(v>0 for v in z),zmax=round(z[i],2),val=u[7],err=u[8],L1=u[2],L2=u[3],n1=u[4],n2=u[5],m=u[1],k=u[6],cut=EL.get(D,(.012,.006))[0],pcut=EL.get(D,(.012,.006))[1],above2=sum(v>2 for v in z),exp2=round(len(q)*.02275,1))
    print(f"| {D} | {len(q)} | {J[f'd{D}sh']['above']} | {u[7]:.4f}({u[8]*1e4:.0f}) | {z[i]:+.1f} | m = {u[1]}, L = {u[2]} -> {u[3]}, |n|^2 = {u[4]} to {u[5]} |"); [print('   above 1/d:',x[1:6],f'k {x[6]:.3f} {x[7]:.4f}({x[8]*1e4:.0f}) {v:+.2f}') for x,v in zip(q,z) if v>0]
json.dump(J,open(S+'tables/headline_loc.json','w'),indent=1) # largest local exponent (max, at k = kmax) and the one at the smallest k, per dimension and model
open(S+'tables/fig_local.txt','w').write('| d | model | k | local exponent | error |\n|---|---|---|---|---|\n'+'\n'.join(out)+'\n'); print('written',P,len(out),'points')
