#!/usr/bin/env python3
"""like reduce.py, but first-look (_a) and production (_b) runs of one set together, for quantities that all runs contain (moments of the height and of its block averages, common modes): data/red_w/. usage: reduce_w.py D model [L-list]; used with REDDIR=./data/red_w by pubfit4.py, skewq.py, skewjoint.py"""
import sys,glob,re,os,numpy as np
sys.path.insert(0,'./src'); from ana import load
D=int(sys.argv[1]); m=sys.argv[2]; W='./data/'; os.makedirs(W+'red_w',exist_ok=True)
Ls=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else sorted({int(re.search(r'_L(\d+)_',f).group(1)) for f in glob.glob(f'{W}d{D}/d{D}m{m}_L*_[ab]*.bin')})
for L in Ls:
    F=glob.glob(f'{W}d{D}/d{D}m{m}_L{L}_[ab][0-9]*.bin'); out=f'{W}red_w/d{D}m{m}_L{L}.npz'
    if not F: continue
    if not os.path.exists(f'{W}red/d{D}m{m}_L{L}.npz'): print(f'd{D}m{m}_L{L}: no reduced set yet, skipped'); continue # reduce.py decides whether a set has enough blocks
    t=max(os.path.getmtime(f) for f in F)
    if os.path.exists(out) and float(np.load(out)['mtime'])>=t and int(np.load(out)['nfiles'])==len(F): continue
    for bl in (20.,14.,10.,7.,5.):
        l,c,B,Wt,info=load(f'{W}d{D}/d{D}m{m}_L{L}_[ab][0-9]*.bin',blen=bl)
        if len(B)>=120 or (len(info) and all(i[2]>=8 for i in info)): break
    if not len(B): continue
    # weights: records are not comparable between runs with different sampling intervals -> weight = length of the block in L^z
    from rd import read
    if len({read(f)[0]['every'] for f in F})>1:
        import ana; Bs=[]; Ws=[]; cs=[]
        for pat in 'ab':
            fs=glob.glob(f'{W}d{D}/d{D}m{m}_L{L}_{pat}[0-9]*.bin')
            if not fs: continue
            for b2 in (bl,14.,10.,7.,5.):
                l,c,B,Wt,_=load(f'{W}d{D}/d{D}m{m}_L{L}_{pat}[0-9]*.bin',blen=b2)
                if len(B)>=60: break
            ev=float(read(fs[0])[0]['every']); Bs.append(B); Ws.append(Wt*ev/L**(2-1/D)); cs.append([str(x) for x in c])
        c=[x for x in cs[0] if all(x in q for q in cs)]; B=np.concatenate([b[:,[q.index(x) for x in c]] for b,q in zip(Bs,cs)]); Wt=np.concatenate(Ws)
    np.savez_compressed(out,cols=np.array(c),B=B.astype(float),W=Wt,mtime=t,nfiles=len(F),blen=bl); print(out,B.shape,len(F),'files',flush=True)
