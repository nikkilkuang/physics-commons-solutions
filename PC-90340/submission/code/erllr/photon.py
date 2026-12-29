"""Number of detected S1 photons on the bottom array, by maximum likelihood, each event on its own.

Model: PMT j sees a Poisson number k_j of photons with mean mu_j = L f_j(x, y, dt). Its area is the sum of k_j draws from the
single-photon area spectrum g_1, which includes the single-photoelectron resolution and double photoelectron emission.
  f_j   shares of the bottom PMTs (sum 1): two small neural networks fitted to the training patterns, averaged;
  g_1   measured on PMTs with a small expected occupancy.
The estimate solves L = sum_j E[k_j | area_j, L f_j]. Counting photons instead of adding areas removes most of the area noise at
small S1 and about half of it at 40-70 PE."""
import numpy as np
import torch

GRID = 0.05             # PE, bin width of the area spectra
NG = 240                # number of bins (12 PE)
KMAX = 12               # largest number of photons considered per PMT
EPS = 2e-8              # outlier probability per hit (2e-5) times its flat density per area bin (1e-3)


def network_input(xy, dt):
    return np.column_stack([xy / 30.0, (np.clip(dt, 60, 620) - 330.0) / 150.0])


def forward(W, x):
    """Two hidden layers with SiLU activation, softmax output. W = [weight, bias] * 3."""
    h = x
    for i in range(0, len(W) - 2, 2):
        a = h @ W[i] + W[i + 1]
        h = a / (1.0 + np.exp(-np.clip(a, -60, 60)))
    o = h @ W[-2] + W[-1]
    o = o - o.max(1, keepdims=True)
    e = np.exp(o)
    return e / e.sum(1, keepdims=True)


class BottomLRF:
    """f_j(x, y, dt): mean of the networks."""

    def __init__(self, nets):
        self.nets = nets

    def __call__(self, xy, dt):
        x = network_input(xy, dt)
        return np.concatenate([np.mean([forward(W, x[a:a + 4000]) for W in self.nets], 0) for a in range(0, len(x), 4000)])


def train_net(x, target, seed, epochs, hidden=64, batch=512, start=None):
    """Multinomial likelihood of the patterns `target` given position and drift time."""
    gen = torch.Generator().manual_seed(seed)
    size = [x.shape[1], hidden, hidden, target.shape[1]]
    if start is None:
        par = [torch.randn(a, b, generator=gen) / np.sqrt(a) if k == 0 else torch.zeros(b)
               for a, b in zip(size[:-1], size[1:]) for k in (0, 1)]
    else:
        par = [torch.tensor(w, dtype=torch.float32) for w in start]
    par = [p.clone().requires_grad_(True) for p in par]
    steps = epochs * (len(x) // batch + 1)
    opt = torch.optim.Adam(par, 1e-2)
    schedule = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-2 if start is None else 2e-3, steps)
    X, Y = torch.tensor(x, dtype=torch.float32), torch.tensor(target, dtype=torch.float32)
    silu = torch.nn.functional.silu
    for _ in range(epochs):
        for b in torch.randperm(len(X), generator=gen).split(batch):
            h = silu(X[b] @ par[0] + par[1])
            h = silu(h @ par[2] + par[3])
            loss = -(Y[b] * torch.log_softmax(h @ par[4] + par[5], 1)).sum() / Y[b].sum()
            opt.zero_grad()
            loss.backward()
            opt.step()
            schedule.step()
    return [p.detach().numpy().astype(np.float64) for p in par]


def add_areas(a, b):
    """Spectrum of the sum of two areas; all spectra are given at the bin centres. The sum of two bin centres lies on a bin edge,
    so its content is shared equally between the two neighbouring bins."""
    c = np.convolve(a, b)[:NG]
    return 0.5 * (c + np.concatenate([[0.0], c[:-1]]))


def photon_spectra(h, mu, mu_max=0.08):
    """Area spectrum of one photon from hits with a small expected occupancy, corrected for the few two-photon hits, and its
    k-fold sums G[k-1]. Returns G [KMAX, NG] and the mean area per photon."""
    single = (mu < mu_max) & (h > 0)
    mean_mu = float(mu[single].mean())
    hist = np.histogram(h[single], np.arange(NG + 1) * GRID)[0].astype(float)
    kernel = np.exp(-0.5 * (np.arange(-5, 6) / 1.5) ** 2)
    g = np.convolve(hist, kernel / kernel.sum(), "same")
    g /= g.sum()
    p2 = mean_mu / 2                                                  # share of two-photon hits
    g1 = g.copy()
    for _ in range(5):
        g1 = np.clip((g - p2 * add_areas(g1, g1)) / (1 - p2), 0, None)
        g1 /= g1.sum()
    G = [g1]
    for _ in range(KMAX - 1):
        G.append(add_areas(G[-1], g1))
    return np.array(G), float((g1 * (np.arange(NG) + 0.5)).sum() * GRID)


def expected_photons(h, mu, G):
    """E[k | area, mean mu] for every PMT. A small outlier component (flat in area) describes pulses that do not belong to the
    S1 (a single PMT with tens of PE); for them the area says nothing and E[k] = mu."""
    c = h / GRID - 0.5
    i = np.clip(np.floor(c).astype(int), 0, NG - 2)
    w = np.clip(c - i, 0, 1)
    inside = h < NG * GRID
    outlier = EPS * np.exp(np.minimum(mu, 50.0))                      # the common factor exp(-mu) is left out everywhere
    num = outlier * mu
    den = outlier.copy()
    poisson = np.ones_like(mu)
    for k in range(1, KMAX + 1):
        poisson = poisson * mu / k
        g = np.where(inside, poisson * ((1 - w) * G[k - 1][i] + w * G[k - 1][i + 1]), 0.0)
        den += g
        num += k * g
    return np.where(h > 0, num / den, 0.0)


def photon_number(h, f, G, m1, n_iter=15):
    """Fixed point of L = sum_j E[k_j | area_j, L f_j], each event on its own (chunks only limit the memory)."""
    out = np.zeros(len(h))
    for a in range(0, len(h), 4000):
        hits, share = h[a:a + 4000], f[a:a + 4000]
        L = np.maximum(hits.sum(1) / m1, 0.3)
        for _ in range(n_iter):
            L = np.maximum(expected_photons(hits, L[:, None] * share, G).sum(1), 0.3)
        out[a:a + 4000] = L
    return out


def fit(hits, xy, dt, rng, n_nets=2, epochs=(40, 20)):
    """Response of the bottom array and single-photon spectrum from the training events (no labels)."""
    live = hits.sum(0) > 0
    h = hits[:, live]
    total = h.sum(1)
    good = np.flatnonzero((dt > 50) & (dt < 620) & (total > 1) & (total < 140))
    x, h = network_input(xy, dt)[good], h[good]
    seeds = rng.integers(1, 2 ** 31 - 1, n_nets)
    response = lambda nets: np.mean([forward(W, x) for W in nets], 0)
    # first pass: networks fitted to the areas
    nets = [train_net(x, h, int(s), epochs[0]) for s in seeds]
    f = response(nets)
    G, m1 = photon_spectra(h, f * (h.sum(1) / 1.17)[:, None])         # 1.17: rough area per photon, start value only
    # second pass: networks fitted to the expected photon numbers
    L = photon_number(h, f, G, m1)
    k = expected_photons(h, L[:, None] * f, G)
    nets = [train_net(x, k, int(s) + 1, epochs[1], start=W) for s, W in zip(seeds, nets)]
    G, m1 = photon_spectra(h, response(nets) * L[:, None])
    return {"live": live.astype(np.int8), "nets": nets, "G": G, "m1": m1}
