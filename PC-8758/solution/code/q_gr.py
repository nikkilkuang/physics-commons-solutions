#!/usr/bin/env python3
"""queue lines for growth runs from a flat start. usage: q_gr.py d model L njobs seconds firstseed tmax [tag]   (prints lines for data/jobs.txt)"""
import sys
d,m,L,nj,sec,s0,tM=[int(x) for x in sys.argv[1:8]]; tag=sys.argv[8] if len(sys.argv)>8 else ''
base=[8,16,24,32,40,50,64,80,100,126,160,200,250,320,400,500,640,800,1000,1260,1600,2000,2520,3200,4000,5000,6400,8000,10000]
T=set()
for b in base:
    if b>tM: break
    T.add(b)
    if m==0 and b>=32: T|={b+3,b+5,b+8} if d>2 else {b+2,b+4,b+6}   # a quarter of the layer period 2/v = 10-11 sweeps (8.5 at d=2)
    if m==1 and b>=24: T.add(b+3 if d>2 else b+2)         # half of the layer period 1/v = 5.5-6 sweeps (4.7 at d=2)
T=sorted(T); sp={2:'8,64',3:'8,64,1',4:'8,64,1,1',5:'2,32,8,1,1'}[d]; tb={(2,0):'',(2,1):'',(3,0):'-tb 16',(3,1):'-tb 12',(4,0):'-tb 16 -tw 32',(4,1):'-tb 16 -tw 32',(5,0):'-tb 4 -tw 8',(5,1):'-tb 4 -tw 8'}[(d,m)]; M={2:64,3:64,4:64,5:32}[d]
for i in range(nj):
    n=f'g{d}m{m}_L{L}{tag}_b{i}'; print(f"1 | {n} | bin3/gr_d{d}m{m} -L {L} -s {sp} -T 1 -M {M} -K 1 -n2 1 {tb} -tl {','.join(map(str,T))} -rep 1000000 -tmax {sec} -seed {s0+4099*i} -o data/gr/{n}.bin")
