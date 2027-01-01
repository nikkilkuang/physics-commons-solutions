#!/usr/bin/env python3
"""S_q and K_q of block averages for pure and evaporating models from two directories; differences ev - pure. usage: skewraw3.py D q-list L-list models"""
import sys; sys.path.insert(0,'./src'); import skewq
D=int(sys.argv[1]); qs=[int(v) for v in sys.argv[2].split(',')]; Ls=[int(v) for v in sys.argv[3].split(',')]; ms=sys.argv[4].split(',')
for q in qs:
    for m in ms:
        skewq.R='./data/red_dyn/' if 'e' in m else './data/red/'; o=[]
        for L in Ls:
            r=skewq.skq(D,m,L,q)
            if r: o.append(f'L={L}: S {r[0]:+.4f}({r[1]:.4f}) K {r[2]:+.4f}({r[3]:.4f})')
        print(f'q={q} m={m:4s}','  '.join(o))
