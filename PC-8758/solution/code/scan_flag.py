#!/usr/bin/env python3
"""Scan of the two-state waiting-time models with the bit-packed code. usage: scan_flag.py D nproc 'm,f,Q;...' secs_scale Lset ; output data/d{D}/d{D}m{m}f{f}q{Q}_L{L}_s0.bin"""
import subprocess,sys,time,zlib
W='./'; D=int(sys.argv[1]); NP=int(sys.argv[2]); S=[tuple(int(y) for y in x.split(',')) for x in sys.argv[3].split(';')]; sc=float(sys.argv[4]); Ls=[int(x) for x in sys.argv[5].split(',')]
z={4:1.745,5:1.785,6:1.81}[D]; spl={5:{8:'1,2,2,2,2',12:'1,2,2,2,2',16:'1,4,4,2,2',24:'2,4,4,4,4'},4:{8:'1,2,2,2',12:'1,2,2,2',16:'2,4,4,4',24:'2,4,4,4',32:'2,8,8,4'},6:{8:'1,2,2,2,2,2',12:'1,2,2,2,2,2',16:'2,4,4,4,2,2'}}[D]; T={8:12,12:22,16:45,24:60,32:60}
jobs=[]
for m,f,Q in S:
    r=2.0**-f; slow=((1-r)*2+r*1.75*Q)/2
    for L in Ls:
        u=L**z*slow; ev=max(1,round(0.8*u/Q))*Q; b=(int(5*u)//Q+1)*Q; tag=f'd{D}m{m}f{f}q{Q}_L{L}_s0'
        jobs.append((T[L]*sc,f'{W}bin3/rsos_d{D}m{m}f{f} -L {L} -s {spl[L]} -T 1 -M {L} -K 2 -n2 8 -burn {b} -n 100000000 -every {ev} -Q {Q} -seed {zlib.crc32(tag.encode())%100000} -tmax {T[L]*sc:.0f} -o {W}data/d{D}/{tag}.bin'))
jobs.sort(key=lambda j:-j[0]); run=[]
while jobs or run:
    run=[p for p in run if p.poll() is None]
    while jobs and len(run)<NP: run.append(subprocess.Popen(jobs.pop(0)[1].split(),stderr=subprocess.DEVNULL))
    time.sleep(0.1)
