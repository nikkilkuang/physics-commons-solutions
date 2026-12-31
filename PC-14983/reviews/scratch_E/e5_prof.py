import sys, time
sys.argv = ['x', '0.05', '1e-2', '1e-2']
import numpy as np
src = open('e5_coords.py').read().split("if __name__ == '__main__':")[0]
exec(src)
t = time.time(); b = solve_beta(np.zeros(15), np.zeros(15)); print('solve_beta', time.time() - t, np.round(b, 4), flush=True)
t = time.time(); F = field(b); print('field', time.time() - t, flush=True)
t = time.time(); print(Delta0(F), time.time() - t, flush=True)
t = time.time(); print(base(F, 0., 'p'), time.time() - t, flush=True)
