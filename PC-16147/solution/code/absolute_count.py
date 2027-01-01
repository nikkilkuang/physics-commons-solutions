"""Number of zeros without a fit. The zeros lie in bands (figure 6 of solution.md); where no band crosses the lower edge of the strip, the strip holds complete bands and the counting argument of section 5 gives the absolute number:
the 4*3^m words with m+1 letters contribute one flight each, so that per unit of k
    rho_alpha = dim(alpha) 3^m <l>/(12 pi) + chi_alpha(sigma_d) (d-2)/(4 pi),        m integer,
<l> = mean flight length, all symbol sequences with equal weight. <l> is computed from the periodic orbits alone (po.py). (Idea and first calculation: review 7.)
(1) every run of windows, and every interval of the complete lists longer than 15 per cent, that has no zero in the lowest LAYER of its strip: listed number against this number. A missing or doubled zero would show directly.
(2) the constant term left open and measured. (3) growth exponent from the positions of the bands: between two plateaus the density grows by the factor 3, the position of the step in ln K (equal areas) needs no model;
    1+s = 1 + (number of steps) ln 3/(distance of the first and the last step). The means are also given for another definition of a step: K where the density crosses the level m + 1/2.
usage: absolute_count.py d [--C a,b,..: strips for part (3), default: the strips of the rule]     (LISTS=folder: other lists, see analyze.py)
       absolute_count.py d --layers a,b,..     only part (1), with other values of LAYER, all stretches"""
import sys, glob, os, numpy as np
from po import orbits
from analyze import DH,DATA
import fit_all
from final_exponents import RULE
CHI=dict(A1=1,A2=-1,E=0,T1=-1,T2=1); DIM=dict(A1=1,A2=1,E=2,T1=3,T2=3); LAYER=0.06
def mean_flight(d,n=11):
    """mean over all 3^n closed symbol sequences of length n in the fundamental domain: every primitive orbit of length q|n belongs to q of them"""
    R=orbits(d,n); return [sum(R[q]['L'].sum() for q in range(1,m+1) if m%q==0)/3**m for m in range(1,n+1)]
def intervals(q,layer=LAYER):
    """runs (or, for a complete list, long stretches) without a zero in the lowest layer of the strip: (k0, k1, number of zeros); and the number of all runs"""
    z=q['z']; C=float(q['C']); low=-z.imag>C-layer
    if len(q['runs'])>1: return [(a,b,int((q['run']==i).sum())) for i,(a,b) in enumerate(q['runs']) if not low[q['run']==i].any()],len(q['runs'])
    x=np.sort(z.real); e=np.concatenate([[100.],np.sort(z.real[low&(z.real>100)]),[1e4]]); e=e[e<=1e4]; j=np.where(np.diff(e)>0.15*e[:-1])[0]
    return [(e[i],e[i+1],int(np.searchsorted(x,e[i+1],'left')-np.searchsorted(x,e[i],'right'))) for i in j],0
def stretches(d,s,pat,lm,layer=LAYER):
    """all runs or intervals of the lists d{d}_{s}_{pat}_*: (zeros listed, zeros calculated, length, m, distance of the measured level from the integer m, ends); number of all runs"""
    T=[]; n0=0; c=(d-2)/(4*np.pi)
    for f in sorted(glob.glob(DATA+f'd{d}_{s}_{pat}_*.npz')):
        I,n=intervals(np.load(f),layer); n0+=n
        for a,b,N in I: w=b-a; g=np.log((N/w-CHI[s]*c)*12*np.pi/lm/DIM[s])/np.log(3); m=int(round(g)); T.append((N,(DIM[s]*3.**m*lm/(12*np.pi)+CHI[s]*c)*w,w,m,abs(g-m),a,b))
    return T,n0
def step_positions(k,r,d,s,lm,cross=False):
    """[(m, ln K_m)]: positions of the steps from the level m to m+1 of the density r(k) in sector s, by equal areas in the plane of ln K and g = log_3 of the density in units of the leading term with m = 0
    (cross: the last K where g crosses m + 1/2 instead). No step is given if the grid has a gap of more than 0.2 in ln K between the two plateaus."""
    x=np.log(k); g=np.log((r-CHI[s]*(d-2)/(4*np.pi))*12*np.pi/lm/DIM[s])/np.log(3); P=[]
    for m in range(1,9):
        j=np.where(abs(g-m)<0.02)[0]
        if len(j): j=max(np.split(j,np.where(np.diff(j)>1)[0]+1),key=len); P.append((m,x[j].mean(),len(j)))              # longest plateau at the height m
    P=[p for p in P if p[2]>=3]; st=[]
    for (m,xa,_),(m2,xb,_) in zip(P[:-1],P[1:]):
        if m2!=m+1 or np.diff(x[(x>=xa-0.2)&(x<=xb+0.2)]).max()>0.2: continue
        u=np.linspace(xa,xb,4001); v=np.interp(u,x,g)-m; st.append((m,u[np.where(v<0.5)[0][-1]] if cross else xb-np.trapezoid(v,u)))
    return st
if __name__=='__main__':
    d=int(sys.argv[1]); CS=[float(x) for x in sys.argv[sys.argv.index('--C')+1].split(',')] if '--C' in sys.argv else RULE[d]; l=mean_flight(d); lm=l[-1]; c=(d-2)/(4*np.pi)
    if '--layers' in sys.argv:
        print(f"d/R={d}, sectors A2, E, T1, T2, all lists: stretches without a zero in the lowest layer of the strip\n| layer | stretches | zeros listed | listed minus calculated: sum (standard error) | rms | largest in one stretch, where | the largest without this stretch |\n|"+'---|'*7)
        for y in [float(x) for x in sys.argv[sys.argv.index('--layers')+1].split(',')]:
            T=sorted([(t[0]-t[1],s)+t for s in ('A2','E','T1','T2') for pat in ('full','log','ext') for t in stretches(d,s,pat,lm,y)[0]],key=lambda t:-abs(t[0])); D=np.array([t[0] for t in T]); t=T[0]
            print(f"| {y:g} | {len(T)} | {sum(t[2] for t in T)} | {D.sum():+.1f} ({np.sqrt((D**2).sum()):.1f}) | {np.sqrt((D**2).mean()):.2f} | {D[0]:+.1f}, {t[1]}, k = {t[7]:.6g} - {t[8]:.6g}, {t[2]} zeros | {D[1]:+.1f} |",flush=True)
        raise SystemExit
    print(f"d/R={d}: mean flight length <l> from closed sequences of length 7 to 11: "+', '.join(f'{x:.7f}' for x in l[6:])+f"; density of the leading term per dimension: <l>/(12 pi) = {lm/12/np.pi:.6f} times 3^m\n| sector | lists | runs or intervals (of) | m | zeros listed | zeros calculated | largest difference in one of them | rms | constant term measured (standard error), predicted |\n|"+'---|'*9); tot={}; per={}
    for s in ('A2','E','T1','T2','A1'):
        for name,pat in (('complete, K <= 1e4','full'),('windows, K <= 1.2e6','log'),('windows, K > 1.2e6','ext')):
            T,n0=stretches(d,s,pat,lm)
            bad=[t for t in T if t[4]>0.02]; T=[t for t in T if t[4]<=0.02]
            for t in bad: print(f"   {s} {name}: {t[5]:.6g} - {t[6]:.6g}: {t[0]} zeros, calculated {t[1]:.1f} for m = {t[3]}: strip not filled with complete bands or list incomplete")
            if not T: continue
            q=np.array([t[:3] for t in T]); D=q[:,0]-q[:,1]; b=D.sum()/q[:,2].sum()+CHI[s]*c; e=np.sqrt((D**2).sum())/q[:,2].sum(); tot.setdefault(s!='A1',[]).append((len(T),q[:,0].sum(),q[:,1].sum(),abs(D).max(),(D**2).sum())); per.setdefault(s,[]).append((name[0]=='c',q,D,{t[3] for t in T}))
            print(f"| {s} | {name} | {len(T)}"+(f" ({n0})" if n0 else '')+f" | {', '.join(str(x) for x in sorted({t[3] for t in T}))} | {int(q[:,0].sum())} | {q[:,1].sum():.1f} | {abs(D).max():.1f} | {np.sqrt((D**2).mean()):.1f} | {b:+.4f} ({e:.4f}), {CHI[s]*c:+.4f} |",flush=True)
    print("\nper sector, all lists together\n| d/R | sector | stretches | m | zeros listed | zeros calculated | largest difference in one stretch | constant from complete lists | constant from windows | predicted constant |\n|"+'---|'*10)
    for s,P in per.items():
        q=np.concatenate([p[1] for p in P]); D=np.concatenate([p[2] for p in P]); ms=sorted(set().union(*[p[3] for p in P])); o=[]
        for w in (True,False):
            x=[p for p in P if p[0]==w]; W=sum(p[1][:,2].sum() for p in x)
            o.append(f"{sum(p[2].sum() for p in x)/W+CHI[s]*c:+.4f}({round(1e4*np.sqrt(sum((p[2]**2).sum() for p in x))/W)})" if x else '.')
        print(f"| {d} | {s} | {len(q)} | {ms[0]}-{ms[-1]} | {int(q[:,0].sum())} | {q[:,1].sum():.1f} | {abs(D).max():.1f} | {o[0]} | {o[1]} | {CHI[s]*c:+.4f} |")
    for k,v in tot.items(): v=np.array(v); print(f"{'A2, E, T1, T2' if k else 'A1'}: {int(v[:,0].sum())} runs or intervals, {int(v[:,1].sum())} zeros listed, {v[:,2].sum():.1f} calculated, largest difference {v[:,3].max():.1f}, rms {np.sqrt(v[:,4].sum()/v[:,0].sum()):.2f}")
    far=[s for s in ('A2','E','T1','T2','A1') if glob.glob(DATA+f'd{d}_{s}_far_*.npz')]
    if far: print("\nadditional decade, K > 1.2e7 (not contained in the numbers above)\n| d/R | sector | stretches (windows) | m | zeros listed | zeros calculated | largest difference in one stretch | constant from windows | predicted constant |\n|"+'---|'*9)
    for s in far:
        T,n0=stretches(d,s,'far',lm)
        for t in [t for t in T if t[4]>0.02]: print(f"   {s}: {t[5]:.6g} - {t[6]:.6g}: {t[0]} zeros, calculated {t[1]:.1f} for m = {t[3]}: strip not filled with complete bands or list incomplete")
        T=[t for t in T if t[4]<=0.02]
        if T: q=np.array([t[:3] for t in T]); D=q[:,0]-q[:,1]; W=q[:,2].sum(); print(f"| {d} | {s}, K > 1.2e7 | {len(T)} ({n0}) | {min(t[3] for t in T)}-{max(t[3] for t in T)} | {int(q[:,0].sum())} | {q[:,1].sum():.1f} | {abs(D).max():.1f} | {D.sum()/W+CHI[s]*c:+.4f}({round(1e4*np.sqrt((D**2).sum())/W)}) | {CHI[s]*c:+.4f} |")
    if 1:
        fit_all.EXT=True; print(f"\nexponent 1+s from the positions of the steps (1+d_H = {1+DH[d]:.4f}); strips C = {', '.join('%g'%x for x in CS)}\n| sector | "+' | '.join(f'C = {x:g}: steps at K = ..; 1+s' for x in CS)+" | mean |\n|"+'---|'*(len(CS)+2))
        other={}
        for s,Kx in [(s,1.2e7) for s in ('A2','E','T1','T2','A1')]+[(s,1.2e8) for s in far]:
            row=[]; v=[]; name=s if Kx<2e7 else f'{s}, K <= 1.15e8'
            for C in CS:
                try: k,r,_=fit_all.gather(d,s,C,100,Kx)
                except (FileNotFoundError,ValueError): break
                st=step_positions(k,r,d,s,lm)
                if len(st)<2: row.append('.'); continue
                e=(st[-1][0]-st[0][0])*np.log(3)/(st[-1][1]-st[0][1]); v.append(1+e); sc=step_positions(k,r,d,s,lm,True); other.setdefault(name,[]).append(1+(sc[-1][0]-sc[0][0])*np.log(3)/(sc[-1][1]-sc[0][1])); row.append(', '.join(f"{np.exp(y):.4g}".replace('e+0','e') for _,y in st)+f"; {1+e:.4f}")
            if v: print(f"| {name} | "+' | '.join(row)+f" | {np.mean(v):.4f} |",flush=True)
        for far_ in (False,True):
            o={s:v for s,v in other.items() if (',' in s)==far_}
            if o: print(f"step at the crossing of the level m + 1/2{' (K <= 1.15e8)' if far_ else ''}, exponents for these strips; mean: "+'; '.join(f"{s.split(',')[0]} {', '.join(f'{x:.4f}' for x in v)}; {np.mean(v):.4f}" for s,v in o.items()))
