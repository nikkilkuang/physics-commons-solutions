"""All tables of Sec. 6 of solution.md from the stored solutions (solution/data/*.jsonl).   usage: python3 tables6.py [rings|lines|dspin|saturn|all]
Every row: first-law potential Phi, delta=E-|J1|-|J2|, S*=S*_Kerr(E,J1,J2), S/S*, T(S*-S), and the lower bound m of T(S*-S) (kappa>=2) or (S*-S)/pi (kappa<2) from Lemma 4."""
import sys,glob; from phi_net import *; from dspin_table import ring_net,S1; from saturn_flat import flat; from saturn_table import seed_flat
XC=.1          # a path is followed up to the first solution with kappa error > 1e-3, z > XC or a conical defect > AXC; z=xi^2 (size)^2, size=min(1,S^(1/3))
ZC=.01         # only the solutions with z < ZC are used in the tables and fits (weak=True in ring_rows, sat_rows: all with z < XC)
zof=lambda r:r['xi2']*min(1.,r['S']**(2/3))
strict=lambda R:{t:q for t,q in ((t,[r for r in R[t] if zof(r)<ZC]) for t in R) if q}
have=lambda ts:[t for t in ts if os.path.exists(os.path.join(data,t+'.jsonl'))]
COLD=['U17','U20','U20h','I28h','A102b','A102h','A102c','A102d','A101r','A103','A103c','A103d','A105','A105c','A107','A107c','A110','A110c','A115','A115c','A115d','A120','A120c','A130','A130c','V140','V150','V170','V200','V240','V280','V350','V500','V800','B45','B30','B15','B12','BF1','BF2','B22','B22u']
import re; RUNS=sorted(f[:-6] for f in os.listdir(data) if f.endswith('.jsonl')); DS=[t for t in RUNS if re.fullmatch(r'(S|K|Z)\d{3}[a-px]?|X(10|07|12|R|L|10r|12r|10s|12s|10t|12t)',t)]          # doubly spinning rings: S spin-up, K cooling, Z cold spin-up, X transversals
SAT=['S11','S8','S3','S1','S2','S4','S9','S10','S20','S21','SA07h','SA08h','SA16h','SA20h','SA28h','SA38h']+[t for t in RUNS if re.fullmatch(r'T\d{3}[a-d]?',t)]; SDS=[t for t in RUNS if re.fullmatch(r'T(S|K)\d{3}[a-d]?',t)]      # black Saturns without and with Omega2
CHECK=[t for t in RUNS if re.fullmatch(r'(Q[mcS]|ZA)\w+|W(120|140|200|280)|A(140|150|170|200|240|280|350)',t)]      # solutions repeated on other grids or with another reference metric, used only in resolution.py
def cached(name,tags,make):
    """result of make() stored in data/rows_<name>.json; recomputed when a data file or one of the scripts is newer"""
    fn=os.path.join(data,'rows_%s.json'%name); here=os.path.dirname(os.path.abspath(__file__)); src=[os.path.join(data,t+'.jsonl') for t in have(tags)]+[os.path.join(here,f) for f in ('thermo.py','phi_net.py','dspin_table.py','tables6.py')]; key=[[os.path.basename(f),round(os.path.getmtime(f),2)] for f in src]
    if os.path.exists(fn):
        z=json.load(open(fn))
        if z['key']==key or os.environ.get('STALE'): return z['rows'],[tuple(l) for l in z['loops']]          # STALE=1: use the stored table although data files have changed
    R,l=make(); json.dump(dict(key=key,rows=R,loops=[[float(v) if isinstance(v,(float,np.floating)) else v for v in q] for q in l]),open(fn,'w')); return R,l
counted=lambda L:[r for r in L if 'anchor' not in r]
distinct=lambda A:len({(round(np.log(r['kap']),4),round(np.log(r['O1']-1),4),round(r['O2'],4)) for r in A})
def ring_rows(weak=False):
    def make(): Q,D,l=ring_net(have(COLD+DS),kmax=1e-3,xmax=XC); return {t:counted(rows(Q[t],D[t])) for t in Q if t in D},l
    R,l=cached('rings',S1+COLD+DS,make); return R if weak else strict(R),l
def sat_rows(weak=False):
    def make():
        Q=paths(have(SAT+SDS),kmax=1e-3,xmax=XC); root='S11'; f=integrate(Q[root],0.); D,l=net(Q,root,seed_flat(Q[root][-1])[0]-f[-1]); return {t:[dict(z,share=z['Sc']/z['S']) for z in counted(rows(Q[t],D[t]))] for t in Q if t in D},l
    R,l=cached('saturns',SAT+SDS,make); return R if weak else strict(R),l
HEAD='|  κ  |  Ω₁  |  Ω₂  |   S   |  J₁  |  J₂  |  Φ  |  δ  |  S*  | S/S* | T(S*−S) | m |'
def line(r,extra=''): return '| %.3f | %.4f | %.2f | %.4f | %.4f | %.4f | %.4f | %.4f | %.4f | %.3f | %.3f | %.3f |%s'%(r['kap'],r['O1'],r['O2'],r['S'],r['J1'],r['J2'],r['Phi'],r['delta'],r['Sst'],r['ratio'],r['TdS'],r['m'],extra)
def pick(R,n):
    i=np.unique(np.round(np.linspace(0,len(R)-1,n)).astype(int)); return [R[k] for k in i]
def summary(R,names,label):
    A=[r for t in names if t in R for r in R[t]]; a=max(A,key=lambda r:r['ratio']); b=min(A,key=lambda r:r['TdS']/ (r['kap']/(2*pi)*r['Sst'])); c=min(A,key=lambda r:r['m']); o=min(A,key=lambda r:r['O1'])
    print('%s: %d solutions at %d different parameter values; kappa %.2f..%.2f, Omega1 %.4f..%.3f, |Omega2| 0..%.2f; E from %.3g to %.3g'%(label,len(A),distinct(A),min(r['kap'] for r in A),max(r['kap'] for r in A),min(r['O1'] for r in A),max(r['O1'] for r in A),max(r['O2'] for r in A),min(r['delta']+r['J1']+r['J2'] for r in A),max(r['delta']+r['J1']+r['J2'] for r in A)))
    print('   largest S/S* = %.4f at (%.3f,%.4f,%.2f);  smallest m = %.4f at (%.3f,%.4f,%.2f);  largest kappa error %.1e'%(a['ratio'],a['kap'],a['O1'],a['O2'],c['m'],c['kap'],c['O1'],c['O2'],max(r['kerr'] for r in A)))
def maxima(R,names,share=False):
    """lines of constant Omega1, Omega2: range of kappa and the largest S/S*; the flag tells whether it is an interior maximum or lies at the coldest or hottest solution of the line"""
    G={}
    for t in names:
        for r in R.get(t,[]): G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
    print('|  Ω₁  |  Ω₂  | solutions | κ | κ at max | E at max | largest S/S* | position |'+(' S_hole/S |' if share else ''))
    for (o1,o2),L in sorted(G.items(),key=lambda z:(z[0][1],-z[0][0])):
        L=sorted(L,key=lambda r:r['kap']); k=np.array([r['kap'] for r in L])
        if len(np.unique(k.round(4)))<4 or k[-1]/k[0]<1.25: continue
        i=int(np.argmax([r['ratio'] for r in L])); r=L[i]; print('| %.3f | %.2f | %d | %.3f–%.3f | %.3f | %.3g | %.3f | %s |'%(o1,o2,len(L),k[0],k[-1],r['kap'],r['delta']+r['J1']+r['J2'],r['ratio'],'coldest' if r['kap']<k[0]*1.02 else 'hottest' if r['kap']>k[-1]/1.02 else 'interior')+(' %.2f |'%r['share'] if share else ''))
def loops_summary(l,label):
    v=np.array([abs(z[-1]) for z in l]); q=lambda z:z[2]/z[3]<(1.1 if z[4]==0 else .8); c=[z for z in l if q(z)]; print('%s: %d closed loops from %d pairs of runs, relative defect of Phi: median %.1e, 95%% %.1e, max %.1e;  loops that end in the cold part (kappa/Omega1<1.1, or <0.8 for Omega2>0): %d from %d pairs of runs, Omega1 from %.3f, largest defect %.1e'%(label,len(v),len({tuple(sorted(z[:2])) for z in l}),np.median(v),np.quantile(v,.95),v.max(),len(c),len({tuple(sorted(z[:2])) for z in c}),min([z[3] for z in c],default=np.nan),max([abs(z[-1]) for z in c],default=np.nan)))
if __name__=='__main__':
    w=sys.argv[1] if len(sys.argv)>1 else 'all'; np.seterr(all='ignore'); import warnings; warnings.filterwarnings('ignore')
    if w!='saturn':
        R,l=ring_rows(); single=[t for t in R if t not in DS]; double=[t for t in R if t in DS]
        summary(R,single,'singly spinning rings'); summary(R,double,'doubly spinning rings') if double else None; loops_summary([z for z in l if z[4]==0],'singly spinning'); loops_summary([z for z in l if z[4]!=0],'doubly spinning') if any(z[4]!=0 for z in l) else None
        print('\nlines of constant Omega1, singly spinning'); maxima(R,single); print('\nlines of constant Omega1, Omega2, doubly spinning'); maxima(R,double)
        if w in('all','rings'):
            print('\nconstant kappa, Omega1 -> 1\n'+HEAD)
            for k in ('B45','B30','B22','B15','B12'):
                for r in pick(R.get(k,[]),4): print(line(r))
        if w in('all','lines'):
            print('\nconstant Omega1, cooling\n'+HEAD)
            for t in have([t for t in COLD if re.fullmatch(r'A\d{3}[bd]?',t)]):
                if t in R:
                    o=R[t][-1]['O1']; q=[r for r in R[t] if abs(r['O1']-o)<1e-6]; a=max(q,key=lambda r:r['ratio']); print(line(a,'  <- maximum of S/S* on the line Omega1=%.2f (kappa %.2f..%.2f)'%(o,q[-1]['kap'],q[0]['kap']))); print(line(q[-1],'  <- coldest'))
        if w in('all','dspin'):
            print('\ndoubly spinning\n'+HEAD)
            for t in double:
                print('path',t); [print(line(r)) for r in pick(R[t],7)]
    if w in('all','saturn'):
        R,l=sat_rows(); summary(R,[t for t in R if t not in SDS],'black Saturns, Omega2=0'); summary(R,[t for t in R if t in SDS],'black Saturns, Omega2>0') if any(t in R for t in SDS) else None; loops_summary(l,'Saturns'); print('\nlines of constant Omega1, Omega2, black Saturns'); maxima(R,list(R),True); print('\n'+HEAD+' S_hole/S |')
        for t in R: print('path',t); [print(line(r,' %.3f |'%r['share'])) for r in pick(R[t],6)]
