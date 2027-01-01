#!/usr/bin/env python3
"""driver for high-statistics tilt runs: tilt_run2.py D m L splits secs nproc tag 'U,..xN;U,..xN;...'  (N independent jobs per winding vector)"""
import subprocess,sys,time
W='./'; D,m,L=int(sys.argv[1]),sys.argv[2],int(sys.argv[3]); sp=sys.argv[4]; secs=float(sys.argv[5]); np_=int(sys.argv[6]); tag=sys.argv[7]; Lz=L**(2-1.05/D); burn=int(8*Lz); ev=max(10,int(4*Lz)); q=[]; sd=hash((D,L))%1000+int(time.time())%100000*10
M=L//2 if (L//2)%4==0 else 4
for a in sys.argv[8].split(';'):
    us,n=a.split('x'); U=[int(x) for x in us.split(',')]; U+=[0]*(D-len(U)); s=','.join(map(str,U))
    for i in range(int(n)): sd+=1; q.append(f'{W}bin4/tilt_d{D}m{m} -L {L} -s {sp} -M {M} -burn {burn} -every {ev} -n 100000000 -tmax {secs} -seed {sd} -tilt {s} -vel -o {W}data/tilt/{tag}_d{D}m{m}_L{L}_{s.replace(",","_")}.{i}.txt')
run=[]
while q or run:
    run=[p for p in run if p.poll() is None]
    while q and len(run)<np_: run.append(subprocess.Popen(q.pop(0).split(),stderr=subprocess.DEVNULL))
    time.sleep(0.05)
