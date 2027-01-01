"""Figures of solution.md (static PNG).  usage: figures.py [1 2 3 4 5 6 7]"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import make_tables as mt
D=mt.D; OUT=os.path.join(D,'..','figures'); os.makedirs(OUT,exist_ok=True); has=lambda f:os.path.exists(os.path.join(D,f)); jl=lambda f:json.load(open(os.path.join(D,f)))
C=['#257de0','#f47230','#00b894']; INK,INK2,GRID='#191919','#666666','#e4e4e4'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.edgecolor':'#bdbdbd','axes.linewidth':.8,'axes.labelcolor':INK,'xtick.color':INK2,'ytick.color':INK2,'xtick.labelcolor':INK2,'ytick.labelcolor':INK2,'axes.grid':True,'grid.color':GRID,'grid.linewidth':.7,'axes.axisbelow':True,'lines.linewidth':1.8,'lines.markersize':6,'legend.frameon':False,'axes.spines.top':False,'axes.spines.right':False,'savefig.dpi':200,'axes.titlesize':9.5,'axes.titleweight':'bold','axes.titlelocation':'left'})
mk=dict(marker='o',mec='white',mew=1.2)
SC=mt.load(*[f for f in mt.SC if has(f)]); TE=mt.load(*[f for f in mt.TE if has(f)]); TB=mt.tb() if has(mt.TB[1]) else []; K0=jl('k0_table.json')
def line(R,Ls):
    """s*(T): N -> infinity where extrapolate.py gives a value, otherwise the largest size with data (as in summary_table.py)"""
    import extrapolate as ex
    ex.R=R; E={r['T']:r for r in ex.rows()}; out=[]
    for T in mt.Ts(R):
        if T is None or T<(.1 if R is TE else .15): continue
        b=[(L,mt.best(R,T,L,0)) for L in Ls]; b=[x for x in b if x[1]]; l,e=(E[T]['l'],E[T]['e']) if T in E else (b[-1][1]['l'],b[-1][1]['e']) if b else (None,None)
        if R is TE and T>=.5: v=mt.revised(mt.simple_runs(),T); l,e=(v['l'],v['e']) if v else (l,e)      # values for the simple guide (6.3)
        if l is not None: out.append((T,np.log(T)+l,e))
    return np.array(out)
def lowT(f,model):
    """s* = int_0^1 dx r0/k(x) from the event chain at low T"""
    return np.array([(r['T'],r['s'],r['e']) for r in mt.lowT_rows() if r['model']==model and r['L']==16]) if has(f) else np.zeros((0,3))
def fig1():
    f,ax=plt.subplots(1,2,figsize=(8.6,3.6)); a=ax[0]; LS=(8,12,16,20,24,32,48); S=line(SC,LS); Q=line(TE,LS)
    TT=np.linspace(.02,2.4,300); a.plot(TT,-np.log(1-np.exp(-1/TT)),color=INK2,lw=1.3,ls=(0,(5,3))); a.text(1.30,.38,'proved lower bound\n$-\\ln(1-e^{-1/T})$',color=INK2,fontsize=8)
    for X,c,n in ((S,C[0],'scalar model'),(Q,C[1],'tensorial model')): x=X[X[:,0]<=2.4]; a.plot([0,x[0,0]],[0,x[0,1]],color=c,zorder=3); a.plot(x[:,0],x[:,1],color=c,label=n,zorder=4,**mk)
    a.fill_between(np.r_[0,S[S[:,0]<=2.4][:,0]],np.r_[0,S[S[:,0]<=2.4][:,1]],2.0,color='#666666',alpha=.08,lw=0); a.text(.12,1.45,'inactive histories:\n$k=0$ exactly',color=INK,fontsize=8.5); a.text(1.05,.12,'active histories: $k>0$',color=INK,fontsize=8.5)
    a.set_xlim(0,2.02); a.set_ylim(0,1.8); a.set_xlabel('temperature $T$'); a.set_ylabel('bias $s$'); a.set_title('Transition line $s^*(T)$'); a.legend(loc='upper left',bbox_to_anchor=(0,.72))
    b=ax[1]; KL=jl('k0_lowT.json') if has('k0_lowT.json') else []; Lm=max([r['L'] for r in KL]+[0]); b.axvspan(20,1/.015,color='#666666',alpha=.08,lw=0); b.text(43.5,30,'temperatures of\narXiv:2305.00219',color=INK2,fontsize=8,ha='center',va='top')
    for m,c,X in (('scalar',C[0],S),('tensor',C[1],Q)):
        k=np.array(sorted([(1/r['T'],np.log10(r['s_low'])) for r in K0 if r['model']==m and r['T']>.055]+[(1/r['T'],r['log10_s_low']) for r in KL if r['model']==m and r['L']==Lm])); b.plot(k[:,0],10**k[:,1],color=c,lw=1.2,ls=(0,(5,3)))
        l=lowT('lowT_branch.json',m) if m=='scalar' else np.zeros((0,3)); x=np.concatenate([l[:,:2],X[~np.isin(np.round(X[:,0],3),np.round(l[:,0],3))][:,:2]]); x=x[x[:,0].argsort()]; b.plot(1/x[:,0],x[:,1],color=c,ls='none',label={'scalar':'scalar, biased dynamics','tensor':'tensorial, biased dynamics'}[m],zorder=4,**mk)
    b.plot([],[],color=INK2,lw=1.2,ls=(0,(5,3)),label='$r_0/k(0)$, unbiased dynamics'); b.set_yscale('log'); b.set_xlim(0,70); b.set_ylim(1e-26,1e2); b.set_xlabel('$1/T$'); b.set_ylabel('$s^*$'); b.set_title('Low temperature: $s^*\\to r_0/k(0)$'); b.legend(loc='lower left',fontsize=8)
    f.tight_layout(); f.savefig(os.path.join(OUT,'fig1_phase_diagram.png')); plt.close(f)
def fig2():
    f,ax=plt.subplots(1,3,figsize=(9.2,3.2)); TT=(0.3,1.0,None)
    for a,T in zip(ax,TT):
        for (R,c,n,Lm) in ((SC,C[0],'scalar',16),(TB,C[1],'tensorial',12)):        # Lm: size drawn with a line
            for L,mm in ((8,'o'),(12,'s'),(16,'^')):
                xs=sorted({round(r['e']/(T or 1),6) for r in R if r['T']==T and r['L']==L}); g=[mt.best(R,T,L,x) for x in xs]; g=[q for q in g if q]; s=np.array([(np.log(T) if T else 0)+q['l'] for q in g]); k=np.array([q['kT'] for q in g])
                if not len(s): continue
                a.plot(s,k,ls='-' if L==Lm else 'none',color=c,marker=mm,ms=4.5,mec='white',mew=.7,label='%s, L=%d'%(n,L))
                if L==Lm: a.plot([s[0],s[0],s[0]+.35*(s[0]-min(0,s.min()))+.05],[k[0],0,0],color=c,lw=1.8)
        a.set_title('$T=%s$'%('\\infty' if T is None else '%g'%T)); a.set_xlabel('$s$' if T else '$s-\\log T$'); a.set_ylim(bottom=-.02*a.get_ylim()[1]); 
    ax[0].set_ylabel('$T\\,k(s)/r_0$'); ax[2].legend(fontsize=7.5,loc='upper right'); f.tight_layout(); f.savefig(os.path.join(OUT,'fig2_activity.png')); plt.close(f)
def fig3(f_='finite_law_hist.json',L=8):
    """law of K at the equal-weight bias (one peak: at the maximum of chi_s) against the number of events per site, for increasing observation time"""
    H=[r for r in jl(f_) if r['model']=='scalar' and r['L']==L ]; TT=[T for T in (0.3,0.5,1.0,2.0,5.0) if any(r['T']==T for r in H)][-5:]; f,ax=plt.subplots(1,len(TT),figsize=(2.3*len(TT),3.3),sharey=True); ramp=['#cfe3fb','#a9cff8','#66a8ee','#257de0','#0f4a96']
    for a,T in zip(ax,TT):
        R=sorted([r for r in H if r['T']==T],key=lambda r:r['t'])[-5:]
        for r,c in zip(R,ramp[-len(R):]):
            e=np.array(r['edges']); x=.5*(e[1:]+e[:-1])*r['t']; y=np.array([np.nan if v is None else v for v in r['law']],float); m=np.isfinite(y); a.plot(x[m],y[m]-np.nanmax(y),color=c,lw=2,label='$r_0t=%.4g$'%r['t'])
        a.set_title('$T=%g$'%T); a.set_xlabel('events per site $K/N$'); a.set_ylim(-90,34); a.set_yticks([-80,-60,-40,-20,0]); a.set_xlim(left=0); a.legend(fontsize=7.5,loc='upper center',ncol=2,columnspacing=1.0,handlelength=1.4)
    ax[0].set_ylabel('$\\log P_s(K)$ (maximum = 0), L = %d'%L); f.tight_layout(); f.savefig(os.path.join(OUT,'fig3_law_of_K.png')); plt.close(f)
def fig4():
    f,ax=plt.subplots(1,2,figsize=(8.6,3.4)); W=sum([jl(q) for q in ('windows_scalar_a.json','windows_scalar_b.json','windows_scalar_c.json') if has(q)],[]); V=sum([jl(q) for q in ('windows_tensor_a.json',) if has(q)],[])
    def curve(R,T,L):
        o=[]
        for x in sorted({r['xc'] for r in R if r['T']==T and r['L']==L and r['xc']>0}): v={}; [v.setdefault(r['alpha'],[]).append(r['lnrho']) for r in R if r['T']==T and r['L']==L and r['xc']==x and r['rc']==0]; o.append((x,max(np.mean(q) for q in v.values())))
        return np.array(o)
    ramp=['#84b9f3','#257de0','#0f4a96']
    for L,c in zip((12,16,24),ramp):
        z=curve(W,None,L); 
        if len(z): ax[0].plot(z[:,0],z[:,1],color=c,label='L = %d'%L,**mk)
    loc=[]                                                                   # localised limit u -> 0: best guide for every L
    for L in (12,16,24):
        v={}; [v.setdefault(r['alpha'],[]).append(r['lnrho']) for r in W if r['xc']==0 and r['T'] is None and r['L']==L and r['rc']==0]
        if v: loc.append(max(np.mean(q) for q in v.values()))
    if loc: ax[0].axhline(np.mean(loc),color=INK2,lw=1.3,ls=(0,(5,3))); ax[0].text(.011,np.mean(loc)-.022,'localised limit $u\\to0$: %.2f'%np.mean(loc),color=INK2,fontsize=8)
    ax[0].set_xscale('log'); ax[0].set_xlabel('mean cost $u=X/N$ (window $\\pm12$ %)'); ax[0].set_ylabel('$\\log\\tilde\\rho(u)$'); ax[0].set_title('Scalar model, $T=\\infty$'); ax[0].legend(loc='upper left'); ax[0].set_ylim(.4,.72)
    for T,c in zip((None,1.0,0.3),('#a8430f','#f47230','#fab997')):
        z=curve(W,T,16); 
        if len(z): ax[1].plot(z[:,0],z[:,1],color=c,label='$T=%s$'%('\\infty' if T is None else '%g'%T),**mk)
    if loc: ax[1].axhline(np.mean(loc),color=INK2,lw=1.3,ls=(0,(5,3)))
    ax[1].set_xscale('log'); ax[1].set_xlabel('mean cost $u=X/N$'); ax[1].set_title('Scalar model, L = 16'); ax[1].legend(loc='upper left'); f.tight_layout(); f.savefig(os.path.join(OUT,'fig4_gap.png')); plt.close(f)
def fig5():
    import gap_table as gt, all_T, extrapolate as ex
    M=jl('meanfield.json'); f,ax=plt.subplots(1,2,figsize=(8.8,3.5)); a=ax[0]; G=all_T.G; b,_=all_T.bound(16); loc=gt.loc(); XI=60.                       # T=infinity is drawn at XI
    m=(G>=.35)&(G<=25); a.fill_between(G[m],.38,b[m],color=C[0],alpha=.10,lw=0); a.plot(G[m],b[m],color=C[0],lw=1,label='2D: lower bound at every $T$ (L = 16)'); E=[(r['T'] or XI,r['l'],r['e']) for r in ex.rows() if r['T'] is None or r['T']>=.35]; P=[(T or XI,mt.best(SC,T,16,0)) for T in mt.Ts(SC) if T is None or T>=.35]; P=[(x,q['l']) for x,q in P if q]
    a.plot([x for x,_ in P],[y for _,y in P],ls='none',color=C[0],label='2D lattice, L = 16',zorder=4,**mk); Q=sorted([(r['T'] or XI,r['lnrho']) for r in M['rows'] if r['T'] is None or r['T']>=.35]); a.plot([x for x,_ in Q],[y for _,y in Q],color=C[2],label='mean field',zorder=3,**mk)
    a.axhline(loc[16]['x'],color=C[0],lw=1.3,ls=(0,(5,3))); a.axhline(np.log(M['rho_loc']),color=C[2],lw=1.3,ls=(0,(5,3))); a.text(.37,loc[16]['x']-.036,'localised state, 2D (any $T$)',color=INK2,fontsize=8); a.text(.37,np.log(M['rho_loc'])-.036,'localised state, mean field (any $T$)',color=INK2,fontsize=8)
    a.set_xscale('log'); a.set_xlim(.35,80); a.set_ylim(.38,1.2); a.set_xticks([.5,1,2,5,10,XI]); a.set_xticklabels(['0.5','1','2','5','10','$\\infty$']); a.minorticks_off(); a.set_xlabel('temperature $T$'); a.set_ylabel('$\\log\\tilde\\rho(0^+)=s^*-\\log T$'); a.set_title('Transition against the localised state'); a.legend(loc='upper right')
    a=ax[1]
    for r,c in zip(jl('meanfield_profile.json'),('#00614e','#00b894','#8fdccb')): a.plot(r['D'],np.array(r['e'])*{None:1,1.0:1,.3:1}[r['T']],color=c,label='$T=%s$'%('\\infty' if r['T'] is None else '%g'%r['T']))
    a.axhline(0,color='#bdbdbd',lw=.9); a.set_xscale('log'); a.set_ylim(-.09,.02); a.set_xlabel('noise intensity $D$'); a.set_ylabel('$e_D$ at the transition'); a.set_title('Mean field: frozen ($D=0$) and active state'); a.legend(loc='lower left'); f.tight_layout(); f.savefig(os.path.join(OUT,'fig5_all_T.png')); plt.close(f)
def fig6():
    """size of the jump against the system size, and its dependence on the population"""
    f,ax=plt.subplots(1,2,figsize=(8.6,3.5)); TT=(0.2,0.3,0.5,1.0,2.0,None); ramp=['#fbc4a6','#f89a6c','#f47230','#cf5719','#9c3f10','#642607']; Ls=(8,12,16,24,32,48,64)
    for T,c in zip(TT,ramp):
        q=[(L,mt.best(SC,T,L,0)) for L in Ls]; q=[(L,b) for L,b in q if b]; ax[0].errorbar([L for L,_ in q],[b['kT'] for _,b in q],yerr=[max(.02*b['kT'],b['kTe'] if b['n']>1 else 0) for _,b in q],color=c,capsize=2,elinewidth=1,**mk); ax[0].text(68,q[-1][1]['kT']*{2.0:1.06,None:.94}.get(T,1),'$T=%s$'%('\\infty' if T is None else '%g'%T),color=INK,fontsize=8.5,va='center')
    ax[0].set_xscale('log'); ax[0].set_xlim(7,95); ax[0].set_xticks(Ls); ax[0].set_xticklabels([str(L) for L in Ls]); ax[0].minorticks_off(); ax[0].set_yscale('log'); ax[0].set_ylim(.15,9); ax[0].set_yticks([.2,.5,1,2,5]); ax[0].set_yticklabels(['0.2','0.5','1','2','5']); ax[0].minorticks_off(); ax[0].set_xlabel('linear size $L$'); ax[0].set_ylabel('$T\\,k(s^{*-})/r_0$'); ax[0].set_title('Jump of the activity at $s^*$')
    for (T,L),c,m in zip(((1.0,32),(None,32),(1.0,48),(None,48)),(C[0],C[1],C[0],C[1]),('o','o','s','s')):
        G=mt.groups(SC,T,L,0); G=[g for g in G if g['aq']] or G; a0=mt.best(SC,T,L,0)['a']; G=[g for g in G if abs(g['a']-a0)<.0151]; Ms=sorted({g['M'] for g in G}); b=[max([g for g in G if g['M']==M],key=lambda g:g['l']) for M in Ms]
        if len(b)>1: ax[1].plot(Ms,[g['kT'] for g in b],color=c,ls='-' if L==32 else (0,(4,2)),label='$T=%s$, L = %d'%('\\infty' if T is None else '%g'%T,L),**dict(mk,marker=m))
    ax[1].set_xscale('log'); ax[1].set_ylim(0,.5); ax[1].minorticks_off(); ax[1].set_xticks([300,1200,4800,19200]); ax[1].set_xticklabels(['300','1200','4800','19200']); ax[1].set_xlabel('population $M$'); ax[1].set_title('Dependence on the population'); ax[1].legend(loc='lower left'); f.tight_layout(); f.savefig(os.path.join(OUT,'fig6_jump_size.png')); plt.close(f)
def fig7():
    """controls on the lattice: activity against s with a rounded cusp, for the model of the paper, and the approach to e = 0 for the model and for the barrier exponent 1/4"""
    import control_lattice as cl; R=cl.rows(sum([jl(q) for q in ('control_lattice_L16.json','control_lattice_L24.json') if has(q)],[])); f,ax=plt.subplots(1,3,figsize=(11.6,3.6)); TT=(0.3,0.5,0.7,1.0,2.0); ramp=['#a9cff8','#66a8ee','#257de0','#1a5fb0','#0b3568']
    for T,c in zip(TT,ramp):
        for L,mm,ms in ((16,'o',5.5),(24,'s',5.5)):
            q=[(b[1],b[3]) for t,l,e,b,_,_ in R if t==T and l==L]; q=np.array(sorted(q)) if q else np.zeros((0,2)); ax[0].plot(q[:,0],q[:,1],color=c,ls='-' if L==16 else 'none',label='$T=%g$'%T if L==16 else None,**dict(mk,marker=mm,ms=ms))
        xs=sorted({round(r['e']/T,6) for r in SC if r['T']==T and r['L']==16}); g=[mt.groups(SC,T,16,x) for x in xs]; g=[q[0] for q in g if q and q[0]['l']+np.log(T)>-.02]; s=np.array([np.log(T)+q['l'] for q in g]); k=np.array([q['kT'] for q in g])
        if len(s): ax[1].plot(s,k,color=c,label='$T=%g$'%T,**mk); ax[1].plot([s[0],s[0],s[0]+.25],[k[0],0,0],color=c,lw=1.8)
    ax[0].set_title('(A) Cusp of the rate rounded'); ax[0].text(.98,.95,'circles L = 16, squares L = 24',transform=ax[0].transAxes,ha='right',va='top',fontsize=8,color=INK2); ax[1].set_title('The model itself, L = 16'); ax[0].set_ylabel('activity $T\\,k/r_0$')
    for a in ax[:2]: a.set_ylim(-.02,1.0); a.set_xlabel('bias $s$')
    ax[1].legend(loc='upper right'); a=ax[2]; W=[w for w in cl.rows(sum([jl(q) for q in ('control_lattice_none.json',) if has(q)],[])) if w[0] is None and w[2]>0]; V=[w for w in cl.rows(sum([jl(q) for q in ('control_lattice_p14.json',) if has(q)],[])) if w[0] is None and w[2]>0]
    for U,c,n in ((W,C[0],'the model'),(V,C[1],'exponent 1/4')):
        for L,mm in ((8,'o'),(12,'s'),(16,'^')): q=np.array(sorted((w[2],w[3][3]) for w in U if w[1]==L)); a.plot(q[:,0],q[:,1],color=c,ls='-' if L==16 else 'none',**dict(mk,marker=mm,ms=6)) if len(q) else None
        q=[(w[2],w[3][3]) for w in U if w[2]>=.029]; a.text(.034,np.mean([y for _,y in q]),n,color=INK,fontsize=8.5,va='center') if q else None
    x=np.array([2.5e-4,1.2e-2]); a.plot(x,.0135*(x/2.5e-4)**.5,color=INK2,lw=1.2,ls=(0,(5,3))); a.text(1.3e-3,.0195,'$\\propto e^{1/2}$',color=INK2,fontsize=8.5)
    a.set_xscale('log'); a.set_yscale('log'); a.set_xlim(2e-4,.16); a.set_ylim(.007,.6); a.set_xlabel('distance to the transition $e=T(\\psi/r_0+1)$'); a.set_title('(C) Approach to the transition, $T=\\infty$'); a.text(.98,.03,'circles, squares, triangles:\nL = 8, 12, 16',transform=a.transAxes,ha='right',fontsize=8,color=INK2)
    f.tight_layout(); f.savefig(os.path.join(OUT,'fig7_control.png')); plt.close(f)
if __name__=='__main__':
    for w in (sys.argv[1:] or '1234567'): {'1':fig1,'2':fig2,'3':fig3,'4':fig4,'5':fig5,'6':fig6,'7':fig7}[w](); print('fig',w)
