"""Asynchronous racing search: many independent random starts per GPU, LM iterations in a fixed batch of slots.

At iteration milestones a run survives only when its merit is within the best fraction (per milestone, from the
history of the same family).  Finished runs are stored with seed, family and hyper-parameters.
Resumable: the start counter and the statistics are kept in <out>/state.json; every start is reproducible from
(seed, counter).
usage: CUDA_VISIBLE_DEVICES=g python asha.py OUT SEED HOURS FAMSPEC
FAMSPEC: json {"MMMM": weight, "MMMS": weight, ...}
"""
import os, sys, time, json
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, jax, jax.numpy as jnp
jax.config.update('jax_compilation_cache_dir', '/workspace/jax_cache')
import coilbase as cb, lm_engine as le, starts

out, seed, hours, fams = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), json.loads(sys.argv[4])
B = int(os.environ.get('BATCH', 512)); CH = 10
MILE = [30, 60, 100, 160, 240]            # iterations at which runs are judged
KEEP = [0.6, 0.35, 0.35, 0.4, None]       # surviving fraction of those that reach the milestone
os.makedirs(out, exist_ok=True)
E = le.Engine(order=16, nq=96, nphi=20, nth=48)
rho = jnp.asarray([50., 10., 40., 5e4, 5e3, 1e-3])
lam = E.zero_lam()
run = jax.jit(jax.vmap(lambda s: E.run(s, rho, lam, CH)))
names = list(fams); pw = np.array([fams[k] for k in names], float); pw /= pw.sum()


def new_start(counter):
    rng = np.random.default_rng([seed, counter])
    fam = names[rng.choice(len(names), p=pw)]
    p = starts.draw_params(rng)
    c, cur = starts.family_design(rng, fam, p)
    return E.pack(c, cur), fam, p


st = dict(counter=0, hist={}, nfin=0, best=[])
sf = out + '/state.json'
if os.path.exists(sf):
    st = json.load(open(sf))
s0 = jax.eval_shape(lambda x: E.init_state(x, rho, lam), jnp.zeros(E.n))
s = {k: jax.tree.map(lambda a: jnp.zeros((B,) + a.shape, a.dtype), v) for k, v in s0.items()}


@jax.jit
def refill(s, mask, X):
    """slots with mask restart from X; F=inf makes the first LM step a pure evaluation"""
    def w(a, b):
        return jnp.where(mask.reshape((-1,) + (1,) * (a.ndim - 1)), b, a)
    s = dict(s)
    s['x'] = w(s['x'], X)
    s['F'] = jnp.where(mask, jnp.inf, s['F'])
    s['g'] = w(s['g'], jnp.zeros_like(s['g']))
    s['H'] = w(s['H'], jnp.zeros_like(s['H']))
    s['mu'] = jnp.where(mask, 0.5, s['mu']); s['nu'] = jnp.where(mask, 2.0, s['nu'])
    return s


meta = [None] * B; its = np.zeros(B, int); trace = [[] for _ in range(B)]
mask = np.ones(B, bool); Xn = np.zeros((B, E.n))
t0 = time.time(); tl = t0; nit = 0; done_rows = []; done_x = []
shard = len([f for f in os.listdir(out) if f.startswith('shard_')])
log = open(out + '/log.txt', 'a')
print('start', time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), sys.argv, file=log, flush=True)
while time.time() - t0 < hours * 3600 and not os.path.exists(out + '/STOP'):
    for i in np.where(mask)[0]:
        x, fam, p = new_start(st['counter'])
        Xn[i] = x; meta[i] = dict(counter=st['counter'], fam=fam, p=p); its[i] = 0; trace[i] = []
        st['counter'] += 1
    s = refill(s, jnp.asarray(mask), jnp.asarray(Xn))
    s = run(s); F = np.asarray(s['F']); nit += CH * B
    its += CH
    mask[:] = False
    fin = []
    for i in range(B):
        trace[i].append(round(float(F[i]), 3) if np.isfinite(F[i]) else 1e9)
        if its[i] in MILE:
            m = MILE.index(its[i])
            h = st['hist'].setdefault(meta[i]['fam'], [[] for _ in MILE])[m]
            f = trace[i][-1]
            h.append(f)
            if len(h) > 3000: del h[:1000]
            if KEEP[m] is None:
                mask[i] = True; fin.append(i)
            elif len(h) > 30 and f > np.quantile(h, KEEP[m]):
                mask[i] = True
            elif f > 1e8: mask[i] = True
    if fin:
        Xf = np.asarray(s['x'])[fin]; Jf = np.asarray(s['J'])[fin]
        for k, i in enumerate(fin):
            row = dict(meta[i], F=float(F[i]), J=float(Jf[k]), trace=trace[i])
            done_rows.append(row); done_x.append(Xf[k]); st['nfin'] += 1
            st['best'].append([float(F[i]), float(Jf[k]), meta[i]['counter'], meta[i]['fam']])
        st['best'] = sorted(st['best'])[:40]
    if time.time() - tl > 60:
        tl = time.time()
        if len(done_rows):
            np.savez('%s/shard_%05d.npz' % (out, shard), x=np.array(done_x), rows=json.dumps(done_rows))
            if len(done_rows) >= 2000:
                shard += 1; done_rows, done_x = [], []
        json.dump(st, open(sf + '.tmp', 'w')); os.replace(sf + '.tmp', sf)
        bf = {}
        for b in st['best']:
            bf.setdefault(b[3], round(b[0], 3))
        print(time.strftime('%H:%M:%S', time.gmtime()), 'starts', st['counter'], 'finished', st['nfin'], 'it/s %.0f' % (nit / (time.time() - t0)),
              'best', [(round(b[0], 3), '%.2e' % b[1], b[3]) for b in st['best'][:5]], bf, file=log, flush=True)
