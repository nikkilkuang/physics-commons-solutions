#!/usr/bin/env python3
"""copies the code, the reduced data and the run lists needed to reproduce the tables of solution.md into solution/code and solution/data; writes a manifest with sizes. Existing copies are overwritten, nothing is deleted.
 The scripts use absolute paths below .; solution/code/README says how to run them elsewhere."""
import os,glob,shutil,sys,numpy as np
sys.path.insert(0,'./src')
W='./'; S=W+'solution/'; C=S+'code/'; D=S+'data/'
for p in (C,D+'red',D+'red_w',D+'red_d2s',D+'v',D+'tilt',D+'dyn_reduced',D+'an',D+'evtrans/red',D+'rsq/red',D+'chk/red'): os.makedirs(p,exist_ok=True)
skip=('_before_','_v1','_v2.','_v5','bench','t.c','rsos_template','rsos_timing')
n=0
for f in sorted(glob.glob(W+'src/*')):
    b=os.path.basename(f)
    if os.path.isfile(f) and b.rsplit('.',1)[-1] in ('py','c','sh') and not any(s in b for s in skip): shutil.copy2(f,C+b); n+=1
print('programs',n)
def cp(pat,to):
    k=0
    for f in sorted(glob.glob(pat)):
        if os.path.isfile(f): shutil.copy2(f,to+os.path.basename(f)); k+=1
    print(pat,k)
cp(W+'data/red/*.npz',D+'red/'); cp(W+'data/red_w/*.npz',D+'red_w/'); cp(W+'data/red_d2s/*.npz',D+'red_d2s/'); shutil.copy2(W+'src/PACKAGE_README.md',C+'README.md'); shutil.copy2(W+'src/PACKAGE_README.md',C+'PACKAGE_README.md'); cp(W+'data/v/*.txt',D+'v/'); cp(W+'data/evtrans/red/*.npz',D+'evtrans/red/'); cp(W+'data/rsq/red/*.npz',D+'rsq/red/'); cp(W+'data/rsq/b[0-9]_*.txt',D+'rsq/'); cp(W+'data/chk/red/*',D+'chk/red/'); cp(W+'data/an/runscatter_d*.txt',D+'an/'); cp(W+'data/an/runscatter_d*.npz',D+'an/'); cp(W+'data/an/blocklen_d*.txt',D+'an/'); cp(W+'data/tilt/*.txt',D+'tilt/'); cp(W+'data/tilt/*.npz',D+'tilt/')
for f in ('jobs.txt','jobs.log'): shutil.copy2(W+'data/'+f,D+f)
for f in ('mk_eig_1142.txt','pool_K10_u.txt','pool_K10_e.txt'):
    if os.path.exists(W+'data/an/'+f): shutil.copy2(W+'data/an/'+f,D+'an/'+f)
for q in ('onepw_[2-6].json','wfree_[2-6].txt','rj[2-4]*.txt','r4_*.txt','after_d4_n2qh.txt'): cp(W+'data/an/'+q,D+'an/') # intermediate results read by onepwtab.py, wtab.py, stepR.py and derived.py
import dynlib,re
for d,ms,Ls in ((5,'01',(8,12,16,24,32)),(2,'01',(8,12,16,24,32,48,64,96,128))):
    for m in ms:
        for L in Ls:
            r=dynlib.reduce(d,m,L)
            if r is None: continue
            np.savez_compressed(D+f'dyn_reduced/y{d}m{m}_L{L}.npz',orb=np.array(r['orb']),y=r['y'],dy=r['dy'],xs=np.array(r['xs']),units=r['units'],groups=r['g'],note='y[orbit]=(ln P_n, ln t_n(C=.7), ln t_n(C=.5), ln t_n(C=.3)); dy: jackknife deviations [group,orbit,quantity]; covariance = mean over groups of dy dy')
print('relaxation data',len(glob.glob(D+'dyn_reduced/*.npz')))
tot=0; o=[]
for r,_,fs in os.walk(S):
    for f in sorted(fs): p=os.path.join(r,f); s=os.path.getsize(p); tot+=s; o.append(f'{s:10d}  {os.path.relpath(p,S)}')
open(S+'MANIFEST.txt','w').write('\n'.join(sorted(o,key=lambda x:x.split(None,1)[1]))+'\n'); print('total',round(tot/1e6,1),'MB,',len(o),'files')
