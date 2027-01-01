"""own first-law net for the Saturns; start value from a fit of S Omega^3, J Omega^3 of the stored Saturns themselves in (ln(kappa/Omega), 1/Omega^2), i.e. without the exact flat Saturn"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from net_own import *
R=fam(SAT,SKIPSAT); P=[r for t in R for r in R[t] if r['O2']==0 and r['O1']>1.9 and 'anchor' not in r]; print('Saturn runs',len(R),'solutions in seed fit',len(P))
w=np.array([np.log(r['kap']/r['O1']) for r in P]); e=np.array([1/r['O1']**2 for r in P]); w0=w.mean()
def basis(w,e): u=w-w0; return np.stack([u**i*e**j for i,j in ((0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2),(1,2))],-1)
cS=np.linalg.lstsq(basis(w,e),np.log([r['S']*r['O1']**3 for r in P]),rcond=None)[0]; cJ=np.linalg.lstsq(basis(w,e),np.log([r['J1']*r['O1']**3 for r in P]),rcond=None)[0]
print('fit residuals S %.1e J %.1e'%(np.abs(basis(w,e)@cS-np.log([r['S']*r['O1']**3 for r in P])).max(),np.abs(basis(w,e)@cJ-np.log([r['J1']*r['O1']**3 for r in P])).max()))
def sd(r):
    w_=np.log(r['kap']/r['O1']); g,h=np.polynomial.legendre.leggauss(20); E=1/r['O1']**2; q=E*(g+1)/2; B=basis(np.full(20,w_),q); f=np.exp(B@cS)*np.exp(w_)/(2*pi)+np.exp(B@cJ); return (E/2*h*f).sum()/2     # Phi=int (S w/2pi+J)Omega^3 dOmega/Omega^3 ; dOmega/Omega^3=de/2
seeds=[]; r=R['S11'][-1]; seeds.append(('S11',len(R['S11'])-1,sd(r),3e-3)); print('seed S11 end: kappa %.3f O1 %.3f Phi %.6e; exact-flat s,j from fit: s=%.5f j=%.5f at w=%.3f'%(r['kap'],r['O1'],seeds[0][2],np.exp(basis(np.array([np.log(r['kap']/r['O1'])]),np.array([0.]))@cS)[0],np.exp(basis(np.array([np.log(r['kap']/r['O1'])]),np.array([0.]))@cJ)[0],r['kap']/r['O1']))
Phi,res,un,neq,c,idx,ph=solve(R,seeds); print('attached',len(Phi),'not attached',un,'equations',neq)
Q=finish(R,Phi); json.dump(Q,open(OUT+'/sats_own.json','w'))
rel=[]
for t,u,k,p,d,s in res: i=int(np.abs(np.array([x(r) for r in R[t]])-p).max(1).argmin()); rel.append((abs(d/Phi[t][i]),t,u,k,float(p[2])))
v=np.array([q[0] for q in rel]); print('link residuals n %d median %.1e 95%% %.1e max %.1e'%(len(v),np.median(v),np.quantile(v,.95),v.max()),sorted(rel,reverse=True)[:4])
A=[dict(r,t=t) for t in Q for r in Q[t]]; U=[r for r in A if r['z']<.01]
for lab,L in (('O2=0',[r for r in U if r['O2']==0]),('O2>0',[r for r in U if r['O2']>0])):
    a=max(L,key=lambda r:r['ratio']); print(lab,len(L),'kappa %.3f-%.3f O1 %.3f-%.3f O2max %.2f E %.4g-%.4g max ratio %.4f at (%.3f,%.3f,%.2f) E %.4g run %s'%(min(r['kap'] for r in L),max(r['kap'] for r in L),min(r['O1'] for r in L),max(r['O1'] for r in L),max(r['O2'] for r in L),min(r['E'] for r in L),max(r['E'] for r in L),a['ratio'],a['kap'],a['O1'],a['O2'],a['E'],a['t']))
print('total',len(U),'distinct',len({(round(np.log(r['kap']),4),round(np.log(r['O1']-1),4),round(r['O2'],4)) for r in U}),'weak',len(A),'max weak %.4f'%max(r['ratio'] for r in A), [ (r['t'],round(r['kap'],3),round(r['O1'],3),round(r['O2'],2),round(r['ratio'],4),'%.0e'%r['z']) for r in sorted(A,key=lambda r:-r['ratio'])[:6]])
print('raw records in runs of the tables: rings',sum(len(load(t)) for t in RING if t not in SKIPRING),'sats',sum(len(load(t)) for t in SAT if t not in SKIPSAT))
txt=open(sys.argv[3]).read(); s=txt[txt.index('### 6.5'):txt.index('Less accurate solutions show')]
G={}
for r in U: G.setdefault((round(r['O1'],3),round(r['O2'],2)),[]).append(r)
for l in s.splitlines():
    m=re.match(r'\| ([\d.]+) \| ([\d.]+) \| ([\d.]+)–([\d.]+) \| ([\d.]+) \| ([\d.]+) \| (≥ |~ )?([\d.]+) \| ([\d.]+) \|',l)
    if m:
        o1,o2=float(m[1]),float(m[2]); L=sorted(G.get((o1,o2),[]),key=lambda r:r['kap']); a=max(L,key=lambda r:r['ratio']); cold=L[0]; mark='≥' if a['kap']<cold['kap']*1.005 else '~' if cold['ratio']>.99*a['ratio'] else ''
        bad=abs(a['ratio']-float(m[8]))>6e-4 or abs(a['kap']-float(m[5]))>1e-3 or abs(a['E']/float(m[6])-1)>6e-3 or abs(a['Sc']/a['S']-float(m[9]))>6e-3 or mark!=(m[7] or '').strip() or abs(L[0]['kap']-float(m[3]))>6e-3 or abs(L[-1]['kap']-float(m[4]))>6e-3
        print('%s %s text %s-%s %s E %s %s%s share %s | own %.3f-%.3f %.3f %.4g %s%.4f %.3f n=%d %s'%(m[1],m[2],m[3],m[4],m[5],m[6],m[7] or '',m[8],m[9],L[0]['kap'],L[-1]['kap'],a['kap'],a['E'],mark,a['ratio'],a['Sc']/a['S'],len(L),'<<<<' if bad else ''))
for o1,o2 in ((1.075,0),(1.055,0),(1.12,0),(1.12,.5),(1.12,1),(1.4,0)):
    L=sorted([r for r in A if abs(r['O1']-o1)<6e-4 and abs(r['O2']-o2)<5e-3],key=lambda r:r['kap']); print(o1,o2,' '.join('%.4f:%.4f(%.0e%s)'%(r['kap'],r['ratio'],r['z'],'' if r['z']<.01 else '!') for r in L[:7]),{r['t'] for r in L[:7]})
