"""How many events get another list of pi0 / K_S candidates on a CPU than on a GPU (rounding at the edges of the mass windows, 32-bit numbers)?   python candidates_cpu_gpu.py FOLDER FIRST LAST"""
import sys, time
sys.path.insert(0, '/workspace/final')
import numpy as np, torch
from data import composites
from features import TRK, CLU
torch.set_num_threads(3)
d, first, last = '/workspace/cache/' + sys.argv[1] + '/', int(sys.argv[2]), int(sys.argv[3])
nt, nc = np.load(d + 'nt.npy').astype(np.int64), np.load(d + 'nc.npy').astype(np.int64); trk, clu = np.load(d + 'trk.npy', mmap_mode='r'), np.load(d + 'clu.npy', mmap_mode='r')
t0, c0 = np.concatenate([[0], np.cumsum(nt)]), np.concatenate([[0], np.cumsum(nc)]); start = time.time(); n = cand = 0; bad, order = [], []; big = 0.0
for i in range(first, last, 32768):
    j = min(i + 32768, last); a, b = torch.from_numpy(nt[i:j]), torch.from_numpy(nc[i:j]); mt, mc = torch.arange(10) < a[:, None], torch.arange(20) < b[:, None]
    T, C = torch.zeros(j - i, 10, len(TRK)), torch.zeros(j - i, 20, len(CLU)); T[mt] = torch.from_numpy(np.array(trk[t0[i]:t0[j]])); C[mc] = torch.from_numpy(np.array(clu[c0[i]:c0[j]]))
    x = composites(T, mt, C, mc); y = [z.cpu() for z in composites(T.cuda(), mt.cuda(), C.cuda(), mc.cuda())]
    moved = ((x[3] != y[3]) | (x[4] != y[4])).any(1); differ = moved & (x[4].sort(1)[0] != y[4].sort(1)[0]).any(1); order += (i + torch.nonzero(moved & ~differ)[:, 0]).tolist(); bad += (i + torch.nonzero(differ)[:, 0]).tolist(); n += j - i; cand += int(x[3].sum())          # bits: the daughters of each candidate
    same = ~moved; big = max(big, float((x[1][same] - y[1][same]).abs().max()))
print(f'{sys.argv[1]} {first}-{last}: {n} events, {cand} candidates, events with other candidates on the CPU: {len(bad)} {bad[:20]}, with the same ones in another order (without effect): {len(order)} {order[:20]}; largest difference of the geometry in the others {big:.1e}; {time.time() - start:.0f} s')
