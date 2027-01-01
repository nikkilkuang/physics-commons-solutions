"""Job list of the final p=200 campaign: 6 overlaps x seeds per weight. usage: mkfinal.py U meas out nseeds"""
import sys
W = dict(flat=("c=1.0", 35.2, (.88, .86, .84, .82, .80, .78)), f1=("c=2.5", 39.0, (.94, .92, .90, .88, .86, .84)), f2=("c=4.6", 33.4, (.94, .92, .90, .88, .86, .84)), fopt=("opt", 38.3, (.95, .935, .92, .905, .89, .875)), fS=("file:../runs/fS_full.npy", 32., (.94, .92, .90, .88, .86, .84)), fa4=("file:../runs/fa4.npy", 39.5, (.94, .925, .91, .895, .88, .865)), fS4=("file:../runs/fS4.npy", 33.4, (.94, .92, .90, .88, .86, .84)))
U, meas, out, ns = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
for sd in range(1, ns+1):
    for n, (s, a, Q) in W.items():
        for q in Q: print(n, s, 200, q, a, U, 14, meas, sd, out)
