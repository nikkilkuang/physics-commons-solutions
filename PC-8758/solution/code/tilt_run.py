#!/usr/bin/env python3
"""driver: growth velocity of tilted surfaces. usage: tilt_run.py D nproc secs L splits outtag model:U-lists... e.g. 1:4,0,0,0,0;8,0,0,0,0"""
import subprocess,sys,time
W='./'; D=int(sys.argv[1]); np_=int(sys.argv[2]); secs=float(sys.argv[3]); L=int(sys.argv[4]); sp=sys.argv[5]; tag=sys.argv[6]
z=2-1/(D+0.0); Lz=L**(2-1.05/D); burn=int(8*Lz); ev=max(10,int(4*Lz)); q=[]
for a in sys.argv[7:]:
    m,us=a.split(':'); 
    for k,u in enumerate(us.split(';')):
        U=[int(x) for x in u.split(',')]; U+= [0]*(D-len(U)); s=','.join(map(str,U)); fn=f'{W}data/tilt/{tag}_d{D}m{m}_L{L}_{s.replace(",","_")}.txt'
        q.append(f'{W}bin4/tilt_d{D}m{m} -L {L} -s {sp} -M {max(4,L//2 if (L//2)%4==0 else 4)} -burn {burn} -every {ev} -n 100000000 -tmax {secs} -seed {1000+k} -tilt {s} -vel -o {fn}')
run=[]
while q or run:
    run=[p for p in run if p.poll() is None]
    while q and len(run)<np_: run.append(subprocess.Popen(q.pop(0).split(),stderr=subprocess.DEVNULL))
    time.sleep(0.05)
