#!/usr/bin/env python3
"""plain programs (src/naive.c, src/naive_dp.c) against the fast programs (src/rsq.c, src/dp.c) for the data of the plan steps D1 and D2. Weights are the run lengths (not the quoted errors, which are correlated with the values).
 usage: chkplain.py raw   (files of data/chk/v0555 and v0600 -> data/chk/red)     chkplain.py   (table from data/chk/red, data/red and data/rsq)
 runs of 1 January 2027, 05:55 to 06:04 UTC: naive_dp 5 3 8 123 40000 12 (seeds 9101-9103), naive_dp 6 3 8 133 2200 13 (9201-9204) and ... 1350 13 (9501-9512), naive 4 1 12 2 500 60000 5 (9301-9304), naive 4 1 16 2 800 13000 8 (9401-9405) and ... 6200 8 (9601-9616),
 rsq4 4 1 16 600 8 95 (9701-9716), dp_d6 -L 8 as in src/rsq_jobs.sh with -tmax 95 and seeds 830008 + 4099 k, k = 1 to 4"""
import glob,re,sys,os,numpy as np; sys.path.insert(0,'./src'); C='./data/chk/'; R=C+'red/'
if len(sys.argv)>1 and sys.argv[1]=='raw':
    from rd import read
    os.makedirs(R,exist_ok=True); o=[]
    for d in ('v0555','v0600'):
        for f in sorted(glob.glob(C+d+'/*_L*_9[0-9][0-9][0-9].txt')): o.append(f'{d}/{os.path.basename(f)[:-4]} '+open(f).read().strip())
    open(R+'plain.txt','w').write('\n'.join(o)+'\n'); print(len(o),'plain runs')
    open(R+'rsq_L16_new.txt','w').write(''.join(open(f).read() for f in sorted(glob.glob(C+'v0600/rsq_L16_*.txt'))))
    Y=[]
    for f in sorted(glob.glob(C+'v0600/d6mdp3_L8_r*.bin')): d,c,a=read(f); w=a[:,0,c.index('w2')]; m=len(w)//64*64; Y+=list(w[:m].reshape(64,-1).mean(1))
    np.savez_compressed(R+'d6mdp3_L8_new.npz',w2=np.array(Y)); sys.exit()
P=[(l.split()[0],)+tuple(float(x) for x in re.search(r'w2=([0-9.]+)\(([0-9.]+)\)',l).groups()) for l in open(R+'plain.txt')]
plain=lambda k:np.array([(a,b) for n,a,b in P if n.startswith(k)]).reshape(-1,2)
def comb(V,w): # mean; the larger one of the two errors (blocks inside the runs, scatter of the runs); chi^2 of the runs with the block errors
    w=np.array(w,float); w/=w.sum(); m=(w*V[:,0]).sum(); e=np.sqrt((w**2*V[:,1]**2).sum()); n=len(V); s=np.sqrt((w**2*(V[:,0]-m)**2).sum()*n/(n-1)); return m,max(e,s),((V[:,0]-m)**2/V[:,1]**2).sum()
def blocks(B,W): m=(B*W).sum()/W.sum(); n=len(W); return m,np.sqrt(((W*(B-m))**2).sum()*n/(n-1))/W.sum()
def red(D,L): z=np.load(f'./data/red/d{D}mdp3_L{L}.npz'); return blocks(z['B'][:,[str(x) for x in z['cols']].index('w2')],z['W'])
def rsq(fs): a=np.concatenate([np.array([[float(x) for x in l.split()] for l in open(f) if len(l.split())==6]) for f in fs]); return blocks(a[:,1],a[:,0])
g=lambda m,e,k:f'{m:.{k}f}({e*10**k:.0f})'; F=lambda L:rsq(sorted(glob.glob(f'./data/rsq/b1_L{L}_*.txt'))); y=np.load(R+'d6mdp3_L8_new.npz')['w2']
print('| width w2 of | plain program, first runs (number) | plain program, later runs (number) | plain program, all | chi^2 of all plain runs | fast program, data used | fast program, later runs | plain minus data used, in errors |\n|---|---|---|---|---|---|---|---|')
for name,k1,n1,k2,n2,fa,fn,k in (('random sites, d = 4, L = 12','v0555/rs4_L12',60000,None,0,F(12),None,4),('random sites, d = 4, L = 16','v0555/rs4_L16',13000,'v0600/rs4_L16',6200,F(16),rsq([R+'rsq_L16_new.txt']),4),
  ('polymer, sum of two energies, d = 5, L = 8','v0555/dp5_L8',40000,None,0,red(5,8),None,3),('polymer, sum of two energies, d = 6, L = 8','v0555/dp6_L8',2200,'v0600/dp6_L8',1350,red(6,8),(y.mean(),y.std(ddof=1)/len(y)**.5),3)):
    a=plain(k1); b=plain(k2) if k2 else np.zeros((0,2)); V=np.concatenate([a,b]); m,e,x=comb(V,[n1]*len(a)+[n2]*len(b)); f=lambda v:g(*comb(v,[1]*len(v))[:2],k)+f' ({len(v)})' if len(v) else '-'
    print(f'| {name} | {f(a)} | {f(b)} | {g(m,e,k)} | {x:.1f}/{len(V)-1} | {g(*fa,k)} | {g(*fn,k) if fn else "-"} | {(m-fa[0])/np.hypot(e,fa[1]):+.1f} |')
