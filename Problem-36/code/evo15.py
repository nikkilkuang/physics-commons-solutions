"""Staged search in the relaxed landscape, version 15: evo14 with founders from skeleton.py as well: '^2' two large and two small loops, '^6' the same with wider ranges, '^5CD' kinds C and D of make5 (one large loop or one coil with two turns
around the axis, three small loops).  With FREE=plasma only coils around the plasma may pass through each other.      usage: CUDA_VISIBLE_DEVICES=g python evo15.py OUT SEED HOURS CONFIG.json"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo14, evo12, evo6, gen, skeleton
_rs = gen.random_start


def random_start(rng, fam, p):
    if fam[0] != '^': return _rs(rng, fam, p)
    s, i = (int(v) for v in rng.integers(2 ** 31, size=2)); x = skeleton.make(s, i, True)[0] if fam[1] == '2' else skeleton.make6(s, i)[0] if fam[1] == '6' else skeleton.make5(s, i, fam[2:])[0]
    return x[:396].reshape(4, 3, 33).copy(), np.r_[1.0, x[396:]]


gen.random_start = random_start
if __name__ == '__main__':
    for n, m in list(sys.modules.items()):                                    # names that other versions took over with "from evo5 import *"
        if n.startswith('evo') and n != 'evo5' and getattr(m, 'make_step', None) is not None: m.make_step = evo14.make_step
    evo6.Bandit = evo12.Classes; evo6.main()
