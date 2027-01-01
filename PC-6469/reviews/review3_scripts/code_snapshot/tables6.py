"""All tables of Sec. 6 of solution.md from the stored solutions (solution/data/*.jsonl).   usage: python3 tables6.py [rings|lines|dspin|saturn|all]
Every row: first-law potential Phi, delta=E-|J1|-|J2|, S*=S*_Kerr(E,J1,J2), S/S*, T(S*-S), and the lower bound m of T(S*-S) (kappa>=2) or (S*-S)/pi (kappa<2) from Lemma 4."""
import sys,glob; from phi_net import *; from dspin_table import ring_net,S1; from saturn_flat import flat; from saturn_table import seed_flat
have=lambda ts:[t for t in ts if os.path.exists(os.path.join(data,t+'.jsonl'))]
COLD=['L11','H1','H2','C45b','T3','K10','K15','K20','N20','N15','N10','N30','N13','N150','N200','N10b','N10h','N15h','N20h','N30h','N200h','N150h']; DS=['D45','D30','D21','D15','D13','E30','E21','E15','E13','F13h','F05','F20','G10b','G07','G10h','G10d','G10e','G10','G07h','G08h']
SAT=['S11','S8','S3','S1','S2','S4','S9','S10','S20','S21','S22','S12','S23','S25','S13','S26','S28']; SDS=['S24','S27','S27b']
def cached(name,tags,make):
    """result of make() stored in data/rows_<name>.json; recomputed when a data file or one of the scripts is newer"""
    fn=os.path.join(data,'rows_%s.json'%name); here=os.path.dirname(os.path.abspath(__file__)); src=[os.path.join(data,t+'.jsonl') for t in have(tags)]+[os.path.join(here,f) for f in ('thermo.py','phi_net.py','dspin_table.py','tables6.py')]; key=[[os.path.basename(f),round(os.path.getmtime(f),2)] for f in src]
    if os.path.exists(fn):
        z=json.load(open(fn))
        if z['key']==key: return z['rows'],[tuple(l) for l in z['loops']]
    R,l=make(); json.dump(dict(key=key,rows=R,loops=[[float(v) if isinstance(v,(float,np.floating)) else v for v in q] for q in l]),open(fn,'w')); return R,l
def ring_rows():
    def make(): Q,D,l=ring_net(have(COLD+DS),kmax=1e-3,xmax=1.); return {t:rows(Q[t],D[t]) for t in Q if t in D},l
    return cached('rings',S1+COLD+DS,make)
def sat_rows():
    def make():
        Q=paths(have(SAT+SDS),kmax=1e-3,xmax=1.); root='S11'; f=integrate(Q[root],0.); D,l=net(Q,root,seed_flat(Q[root][-1])[0]-f[-1]); return {t:[dict(z,share=z['Sc']/z['S']) for z in rows(Q[t],D[t])] for t in Q if t in D},l
    return cached('saturns',SAT+SDS,make)
HEAD='|  κ  |  Ω₁  |  Ω₂  |   S   |  J₁  |  J₂  |  Φ  |  δ  |  S*  | S/S* | T(S*−S) | m |'
def line(r,extra=''): return '| %.3f | %.4f | %.2f | %.4f | %.4f | %.4f | %.4f | %.4f | %.4f | %.3f | %.3f | %.3f |%s'%(r['kap'],r['O1'],r['O2'],r['S'],r['J1'],r['J2'],r['Phi'],r['delta'],r['Sst'],r['ratio'],r['TdS'],r['m'],extra)
def pick(R,n):
    i=np.unique(np.round(np.linspace(0,len(R)-1,n)).astype(int)); return [R[k] for k in i]
def summary(R,names,label):
    A=[r for t in names if t in R for r in R[t]]; a=max(A,key=lambda r:r['ratio']); b=min(A,key=lambda r:r['TdS']/ (r['kap']/(2*pi)*r['Sst'])); c=min(A,key=lambda r:r['m']); o=min(A,key=lambda r:r['O1'])
    print('%s: %d solutions; kappa %.2f..%.2f, Omega1 %.4f..%.3f, |Omega2| 0..%.2f; E from %.3g to %.3g'%(label,len(A),min(r['kap'] for r in A),max(r['kap'] for r in A),min(r['O1'] for r in A),max(r['O1'] for r in A),max(r['O2'] for r in A),min(r['delta']+r['J1']+r['J2'] for r in A),max(r['delta']+r['J1']+r['J2'] for r in A)))
    print('   largest S/S* = %.4f at (%.3f,%.4f,%.2f);  smallest m = %.4f at (%.3f,%.4f,%.2f);  largest kappa error %.1e'%(a['ratio'],a['kap'],a['O1'],a['O2'],c['m'],c['kap'],c['O1'],c['O2'],max(r['kerr'] for r in A)))
def loops_summary(l,label):
    v=np.array([abs(z[-1]) for z in l]); print('%s: %d closed loops, relative defect of Phi: median %.1e, 95%% %.1e, max %.1e'%(label,len(v),np.median(v),np.quantile(v,.95),v.max()))
if __name__=='__main__':
    w=sys.argv[1] if len(sys.argv)>1 else 'all'; np.seterr(all='ignore'); import warnings; warnings.filterwarnings('ignore')
    if w!='saturn':
        R,l=ring_rows(); single=[t for t in R if t not in DS]; double=[t for t in R if t in DS]
        summary(R,single,'singly spinning rings'); summary(R,double,'doubly spinning rings') if double else None; loops_summary([z for z in l if z[4]==0],'singly spinning'); loops_summary([z for z in l if z[4]!=0],'doubly spinning') if any(z[4]!=0 for z in l) else None
        if w in('all','rings'):
            print('\nconstant kappa, Omega1 -> 1\n'+HEAD)
            for k in ('45','30','21','17','15','13'):
                for r in pick(R['C'+k] if k!='13' else R['N13'],4): print(line(r))
        if w in('all','lines'):
            print('\nconstant Omega1, cooling\n'+HEAD)
            for t in have(['N200','N150','N30','N20','N15','N10','N07']):
                if t in R:
                    o=R[t][-1]['O1']; q=[r for r in R[t] if abs(r['O1']-o)<1e-6]; a=max(q,key=lambda r:r['ratio']); print(line(a,'  <- maximum of S/S* on the line Omega1=%.2f (kappa %.2f..%.2f)'%(o,q[-1]['kap'],q[0]['kap']))); print(line(q[-1],'  <- coldest'))
        if w in('all','dspin'):
            print('\ndoubly spinning\n'+HEAD)
            for t in double:
                print('path',t); [print(line(r)) for r in pick(R[t],7)]
    if w in('all','saturn'):
        R,l=sat_rows(); summary(R,[t for t in R if t not in SDS],'black Saturns, Omega2=0'); summary(R,[t for t in R if t in SDS],'black Saturns, Omega2>0') if any(t in R for t in SDS) else None; loops_summary(l,'Saturns'); print('\n'+HEAD+' S_hole/S |')
        for t in R: print('path',t); [print(line(r,' %.3f |'%r['share'])) for r in pick(R[t],6)]
