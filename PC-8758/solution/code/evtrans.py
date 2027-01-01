#!/usr/bin/env python3
"""stationary width and one low mode for growing evaporation rate p- = 2^-k (growth is attempted with probability 1/2), to see how far the models with p- = 1/32 and 1/64 are from the transition to the smooth phase (d = 3 and 4).
 Short runs for p- = 1/4, 1/8, 1/16 (commands: src/evtrans_jobs.sh), block means in data/evtrans/red/*.npz; p- = 1/32, 1/64 and 0: block means of the production runs in data/red. Local exponent of the width w and effective exponent of the mode (2,1,1,0..) between two sizes.
 usage: evtrans.py D L1,L2,L3,... ; evtrans.py reduce (raw files data/evtrans/*.bin -> block means)"""
import sys,os,glob,numpy as np; sys.path.insert(0,'./src'); E='./data/evtrans/'
if sys.argv[1]=='reduce':
    from ana import load; os.makedirs(E+'red',exist_ok=True)
    for f in sorted(glob.glob(E+'*_b0.bin')):
        l,c,B,W,info=load(f,blen=10.0); g=len(B)//256+1; n=len(B)//g*g; W2=W[:n].reshape(-1,g).sum(1); B2=(B[:n]*W[:n,None]).reshape(-1,g,B.shape[1]).sum(1)/W2[:,None] # at most 256 blocks
        np.savez_compressed(E+'red/'+os.path.basename(f)[:-7]+'.npz',cols=np.array([str(x) for x in c]),B=B2,W=W2,records=info[0][1],replicas=info[0][2])
    sys.exit()
D=int(sys.argv[1]); LS=[int(v) for v in sys.argv[2].split(',')]; MO='P'+'.'.join(['2','1','1','0'][:D])
def get(v,L):
    for f in (f'{E}red/d{D}{v}_L{L}.npz',f'./data/red/d{D}{v}_L{L}.npz'):
        if os.path.exists(f):
            z=np.load(f,allow_pickle=False); c=[str(x) for x in z['cols']]; B,W=z['B'],z['W'].astype(float); o={}
            for k in ('w2',MO): b=B[:,c.index(k)]; a=(b*W).sum()/W.sum(); o[k]=(a,np.sqrt((W**2*(b-a)**2).sum())/W.sum()*np.sqrt(len(b)/(len(b)-1)))
            return o
p=lambda v,e: f'{v:.4f}({max(1,round(1e4*e)):.0f})'; PA=list(zip(LS[:-1],LS[1:]))
print(f"| d | model | p- | share of removal attempts | "+' | '.join(f'w^2, L = {L}' for L in LS)+' | '+' | '.join(f'exponent of w, L = {a} to {b}' for a,b in PA)+' | '+' | '.join(f'exponent of the mode ({MO[1:].replace(".",",")}), L = {a} to {b}' for a,b in PA)+' |\n|'+'---|'*(4+len(LS)+2*len(PA)))
for m in '10':
    for k in (None,6,5,4,3,2):
        v=f'm{m}'+(f'e{k}' if k else ''); q={L:get(v,L) for L in LS}
        if not q[LS[-1]]: continue
        pm=2.0**-k if k else 0
        def ex(a,b,key):
            if not q[a] or not q[b]: return '-'
            (x,dx),(y,dy)=q[a][key],q[b][key]; return f"{np.log(y/x)/2/np.log(b/a):+.3f}({max(1,round(1e3*np.hypot(dx/x,dy/y)/2/np.log(b/a))):.0f})"
        print(f"| {D} | m = {m} | {'1/'+str(2**k) if k else '0'} | {pm/(.5+pm):.3f} | "+' | '.join(p(*q[L]['w2']) if q[L] else '-' for L in LS)+' | '+' | '.join(ex(a,b,'w2') for a,b in PA)+' | '+' | '.join(ex(a,b,MO) for a,b in PA)+' |')
