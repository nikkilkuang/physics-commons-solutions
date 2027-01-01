"""Figure of Sec. 6: S/S*_K against E for all stored solutions that pass the data cut, with the fold line of the singly spinning rings (foldline.py).
   Bars at the right edge: ranges of the limit Omega1 -> 1, E -> infinity (Sec. 6.6; LIM1, LIM2 below are the ranges quoted in the text).
usage: fig_summary.py [FOLDTABLE]     (FOLDTABLE: output of foldline.py, default ../data/foldline.txt);  writes ../fig_ratio.png"""
import sys,os,warnings; warnings.filterwarnings('ignore'); from tables6 import *; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
LIM1=(.70,.76); LIM2=(.76,.87)      # one spin, two spins
INK,INK2,GRID='#191919','#666666','#e6e6e6'; COL=('#257de0','#f47230','#00b894'); root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def fold(fn):
    q=[[float(x.split('±')[0]) for x in l.strip().strip('|').split('|')[:7]] for l in open(fn) if l.startswith('| ') and l[2].isdigit() and 'NOT' not in l and 'bracketed' not in l]; return np.array(q)
if __name__=='__main__':
    R,_=ring_rows(); T,_=sat_rows(); E=lambda r:r['delta']+r['J1']+r['J2']; get=lambda f:np.array([(E(r),r['ratio']) for r in f]).T
    A=get([r for t in R if t not in DS for r in R[t]]); B=get([r for t in R if t in DS for r in R[t] if r['O2']>0]); C=get([r for t in T for r in T[t]])
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':INK,'axes.labelcolor':INK,'xtick.color':INK2,'ytick.color':INK2}); f,a=plt.subplots(figsize=(8.4,4.9),dpi=160)
    a.set_xscale('log'); a.set_xlim(9e-3,1500); a.set_ylim(0,1.08); a.grid(True,which='major',color=GRID,lw=.7,ls='-'); a.set_axisbelow(True)
    for s in ('top','right'): a.spines[s].set_visible(False)
    for s in ('left','bottom'): a.spines[s].set_color('#c8c8c8')
    a.axhline(1,color=INK2,lw=1.5,ls=(0,(6,4)),zorder=2); a.text(1.05e-2,1.018,'Kerr–AdS₅ / Grey Galaxy entropy at the same charges: S/S* = 1',color=INK,fontsize=9.5,va='bottom')
    kw=dict(s=20,lw=.5,edgecolors='white',zorder=3)
    a.scatter(*C,color=COL[2],marker='^',label='black Saturns in thermal equilibrium (%d)'%C.shape[1],**kw); a.scatter(*A,color=COL[0],marker='o',label='singly spinning rings (%d)'%A.shape[1],**kw); a.scatter(*B,color=COL[1],marker='s',label='doubly spinning rings (%d)'%B.shape[1],**dict(kw,s=16))
    fn=sys.argv[1] if len(sys.argv)>1 else os.path.join(root,'data','foldline.txt'); q=fold(fn); a.plot(q[:,0],q[:,5],color='#0f4a96',lw=2,zorder=4,solid_capstyle='round',label='smallest J₁ at given E, singly spinning rings')
    a.annotate('E → 0, exact flat\nring: 0.354',xy=(9.2e-3,.354),xytext=(1.05e-2,.47),fontsize=9,color=INK,arrowprops=dict(arrowstyle='-',color=INK2,lw=.8)); a.text(1750,.985,'E → ∞\n(extrapolated)',fontsize=8.5,color=INK,va='center')
    for x,(lo,hi),c,t,yt in ((1720,LIM1,COL[0],'one spin',.70),(2250,LIM2,COL[1],'two spins',.845)):
        a.plot([x,x],[lo,hi],color=c,lw=5,solid_capstyle='butt',clip_on=False,zorder=5); a.text(3000,yt,'%.2f–%.2f\n%s'%(lo,hi,t),fontsize=8.5,color=INK,va='center')
    a.set_xlabel('G₅E  (AdS radius 1)'); a.set_ylabel('S / S*'); a.set_title('Every computed ring and Saturn has less entropy than the Grey Galaxy',loc='left',fontsize=11,color=INK,pad=10); a.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v,_:'%g'%v))
    a.legend(loc='upper left',bbox_to_anchor=(0,.93),frameon=False,fontsize=9,ncol=2,handletextpad=.4,columnspacing=1.2); f.tight_layout(); f.savefig(os.path.join(root,'fig_ratio.png')); print('rings %d + %d, Saturns %d; largest ratios %.3f %.3f %.3f'%(A.shape[1],B.shape[1],C.shape[1],A[1].max(),B[1].max(),C[1].max()))
