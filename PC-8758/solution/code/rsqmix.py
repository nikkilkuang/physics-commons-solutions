#!/usr/bin/env python3
"""plan step D2: what would a mixture of update schemes do to the published fit? Widths of this work (sublattices, d = 4, m = 1; data of the published sizes only) with the small sizes L <= 32 or L <= 64 (the paper names different programs for L = 64 in its text and in its table) multiplied by the amplitude ratio r of the other scheme
 (w2 by r, w3 by r^1.5, w4 by r^2), written to data/rsq/mix/ and fitted with src/pubfit4.py (published form). usage: rsqmix.py [r]   (without r: the constant ratio of tables/d4_rsq.txt)"""
import sys,os,re,subprocess,numpy as np
r=float(sys.argv[1]) if len(sys.argv)>1 else float(re.search(r'ratio of w2 constant: ([\d.]+)',open('./solution/tables/d4_rsq.txt').read())[1]); R=os.environ.get('REDDIR','./data/red'); M='./data/rsq/mix'; os.makedirs(M,exist_ok=True)
print('| small sizes | changed up to | alpha, L = 8 to 128 | alpha, L = 12 to 128 |\n|---|---|---|---|')
for name,f,X in (('sublattices, as measured',1.,0),('amplitude of random sites',r,32),('amplitude of random sites',r,64),('amplitude smaller by the same factor',1/r,32),('amplitude smaller by the same factor',1/r,64)):
    for L in (8,12,16,24,32,48,64,96,128):
        z=np.load(f'{R}/d4m1_L{L}.npz'); c=[str(x) for x in z['cols']]; B=z['B'][:,[c.index(x) for x in ('w2','w3','w4')]].copy(); B*=np.array([f,f**1.5,f**2]) if L<=X else 1; np.savez_compressed(f'{M}/d4m1_L{L}.npz',cols=np.array(['w2','w3','w4']),B=B,W=z['W'])
    t=subprocess.run([sys.executable,'./src/pubfit4.py','4','1','8,12','128'],capture_output=True,text=True,env=dict(os.environ,REDDIR=M)).stdout
    q=re.findall(r'published form.*?L=(\d+)-\d+ chi=([\d.]+)\(([\d.]+)\) chi2/ndf=(\S+) omega=([\d.]+)',t); print(f'| {name} | '+(f'L = {X}' if X else '-')+' | '+' | '.join(f'{float(a):.4f}({1e4*float(e):.0f}), chi^2 {c}' for _,a,e,c,o in q)+' |')
