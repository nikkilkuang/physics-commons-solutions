"""Diluted weights with a contact enhancement: a random fraction `keep` of the allowed values of |a| (the contact bins always kept) times a smooth profile.
usage: mkmix.py p keep seed profile out.npy     profile: c2.5 = contact bins x 2.5, rest flat;  2.5,0,0,0 = continuum profile 1 + 2.5 exp(-u/.05) of cfam.py (trapezoidal rule)"""
import sys, numpy as np
from cfam import cfam
def mix(p, keep, seed, prof):
    d = p//20; n = p//2-d+1; rng = np.random.default_rng(seed); m = np.zeros(p//2+1); m[d+rng.permutation(n)[:round(keep*n)]] = 1; m[d] = 1
    if prof[0] == "c": g = np.ones(p//2+1); g[d] = float(prof[1:])
    else: g = cfam([float(z) for z in prof.split(",")], p, .05)[:p//2+1]
    h = m*g; f = np.r_[h, h[1:-1][::-1]]; return f/f.mean()
if __name__ == "__main__": np.save(sys.argv[5], mix(int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]))
