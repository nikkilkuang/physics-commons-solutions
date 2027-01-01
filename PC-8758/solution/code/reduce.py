#!/usr/bin/env python3
"""reduce raw run files to block means per (d, model, L): data/red/d{D}m{m}_L{L}.npz with columns, block means B[blocks,cols], weights W (records per block), info.
usage: reduce.py D [models]  (all sizes found; only sets whose raw files changed are redone; separate models can run in parallel)"""
import sys,glob,re,os,numpy as np
sys.path.insert(0,'./src'); from ana import load
W='./data/'
VERSION=6 # 6: sets with fewer than NBMIN blocks use shorter time blocks, down to 5 L^z (blocktest.py: errors of modes with |n|^2 >= 2 unchanged down to 2.5 L^z, |n|=1: about 5-10 % smaller at 5 L^z); 5: aliasing factor at small k repaired (aliascorr.py, m=0); 2: residual aliasing corrected (aliascorr.py); 3: runs with shared random streams merged into clusters, time blocks of >= 20 L^z (4: 20 instead of 10)
NBMIN=120
def reduce_all(D,verbose=True,only=None):
    J=open(W+'jobs.log').read().split('\n'); started={l.split()[3] for l in J if ' START ' in l}; done={l.split()[3] for l in J if ' DONE ' in l and 'rc=0' in l}
    sets={}
    for f in glob.glob(f'{W}d{D}/d{D}m*_L*_*.bin'):
        m=re.match(rf'.*/d{D}m([0-9a-z]+)_L(\d+)_.*\.bin',f)
        if m: sets.setdefault((m.group(1),int(m.group(2))),[]).append(f)
    for (m,L),F in sorted(sets.items(),key=lambda x:(x[0][0],x[0][1])):
        if only and m not in only: continue
        Fb=[f for f in F if re.search(r'_b\d+\.bin$',f)]; pat='b' if Fb else ''; F=Fb or F  # production (_b) runs replace the first-look (_a) runs, which have fewer modes
        out=f'{W}red/d{D}m{m}_L{L}.npz'; t=max(os.path.getmtime(f) for f in F)
        run=[x for x in (os.path.basename(f)[:-4] for f in F) if x in started and x not in done] # runs that have not finished: the set is used only when all are done, or with PARTIAL=1
        if run and 'PARTIAL' not in os.environ: print(f'd{D}m{m}_L{L}: {len(run)} of {len(F)} runs not finished, set left as it is',flush=True); continue
        if os.path.exists(out):
            z=np.load(out,allow_pickle=False)
            if float(z['mtime'])>=t and int(z['nfiles'])==len(F) and 'version' in z.files and (int(z['version'])==VERSION or (int(z['version'])==5 and z['B'].shape[0]>=NBMIN)): continue
        
        for bl in (20.0,14.0,10.0,7.0,5.0):
            l,c,B,Wt,info=load(f'{W}d{D}/d{D}m{m}_L{L}_{pat}*.bin',blen=bl)
            if len(B)>=NBMIN or (len(info) and all(i[2]>=8 for i in info)): break # runs with 8 and more replicas: one block per replica, independent of blen
        if 0<len(B)<24 and pat=='b': # two long runs (d=6, L=48): blocks down to 3 L^z, so that at least 24 blocks result (written 2026-12-31 23:31, before these runs started)
            for bl in (4.0,3.5,3.0):
                l,c,B,Wt,info=load(f'{W}d{D}/d{D}m{m}_L{L}_{pat}*.bin',blen=bl)
                if len(B)>=24: break
        if len(B)==0: continue
        if pat=='b' and len(B)<20: print(f'd{D}m{m}_L{L}: only {len(B)} blocks so far, not used',flush=True); continue # runs that have just started (limit 24 until 2027-01-01 02:45; lowered to 20 before the runs with d=6, L=48 had ended and before their values were looked at, because 23 to 26 blocks are expected there)
        np.savez_compressed(out,cols=np.array(c),B=B.astype(np.float64),W=Wt,mtime=t,nfiles=len(F),version=VERSION,blen=bl,files=np.array([i[0] for i in info]),records=np.array([i[1] for i in info]),replicas=np.array([i[2] for i in info]))
        if verbose: print(out,B.shape,'block length / L^z',bl,'records',int(Wt.sum()),'files',len(F),flush=True)
def get(D,m,L):
    p=f'{W}red/d{D}m{m}_L{L}.npz'
    if not os.path.exists(p): return None
    z=np.load(p,allow_pickle=False); return list(z['cols']),z['B'],z['W']
if __name__=='__main__':
    reduce_all(int(sys.argv[1]),only=sys.argv[2].split(',') if len(sys.argv)>2 else None)
