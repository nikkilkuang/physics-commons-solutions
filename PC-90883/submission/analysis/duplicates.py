"""Are there events that occur twice, inside the training file or in both public files? Compares the momenta of the leading tracks (bit for bit), then also with the mirror image and with flipped charges ignored.
Usage: python duplicates.py"""
import numpy as np, time
t0 = time.time(); D = {}
for part in ('train', 'val'):
    d = f'/workspace/cache/{part}/'; nt, nc = np.load(d + 'nt.npy').astype(np.int64), np.load(d + 'nc.npy').astype(np.int64); trk = np.load(d + 'trk.npy', mmap_mode='r'); clu = np.load(d + 'clu.npy', mmap_mode='r')
    s, c = np.cumsum(nt) - nt, np.cumsum(nc) - nc
    a = np.asarray(trk[:, 1:4], dtype=np.float32); one = a[s]; two = np.where((nt > 1)[:, None], a[np.minimum(s + 1, len(a) - 1)], 0)
    e = np.asarray(clu[:, :3], dtype=np.float32); g = np.where((nc > 0)[:, None], e[np.minimum(c, len(e) - 1)], 0)
    D[part] = np.concatenate([one, two, g], 1), nt, nc; print(part, D[part][0].shape, f'{time.time() - t0:.0f} s', flush=True)
def key(x):
    b = np.ascontiguousarray(np.abs(x)).view(np.uint32).astype(np.uint64).reshape(len(x), -1); h = np.zeros(len(x), np.uint64)      # absolute values: also finds events that differ by a mirror image
    for i in range(b.shape[1]): h = (h ^ b[:, i]) * np.uint64(1099511628211); h ^= h >> np.uint64(29)
    return h
for name, cols in (('leading track', slice(0, 3)), ('two leading tracks', slice(0, 6)), ('two leading tracks and leading photon', slice(0, 9)), ('leading photon', slice(6, 9))):
    k = {p: key(D[p][0][:, cols]) for p in D}; ok = {p: (np.abs(D[p][0][:, cols]).sum(1) > 0) for p in D}
    u, n = np.unique(k['train'][ok['train']], return_counts=True); inter = np.isin(k['val'][ok['val']], u)
    print(f"{name:40s} repeated inside the training file: {int((n - 1).sum())} of {int(ok['train'].sum())}; validation events also in the training file: {int(inter.sum())} of {int(ok['val'].sum())}   {time.time() - t0:.0f} s", flush=True)
