"""Training of one network. All events live in GPU memory. Batches hold events of similar length (sorted within groups of `pool` random batches),
and the order of the batches is random. Everything random follows from the seed."""
import gc
import math
import os
import time

import torch
import torch.nn.functional as F

import metrics
from data import WIDTHS, compile_features, hide, pair_features, triple_features, width
from model import Tagger
from muon import Muon

# Settings; config.json holds those of the method. The last two lines are switches: the method has all of its parts, the ablation takes some away.
DEFAULT = dict(d=192, layers=6, heads=8, cz=96, wide=192, tri=64, three=32, edge=24, drop=0.1, hide=0.2, aux=0.2, lr=1e-3, wd=0.05, beta2=0.98, clip=1.0, batch=2048, pool=64,
               epochs=64, warm=0.01, hold=0.9375, final=0.01, maxpairs=300000, maxtriples=6000000,
               pairs=True, vertex=True, comp=True, odd=True, opt="muon",
               no_id=False)


BUDGET = 715040256          # training events of the shortest of the published reference trainings (seed 1: 73 epochs); one network of the method may not process more


def build(c, store, device="cuda"):
    x, k, _, g, bits = store.batch(torch.arange(min(2, store.n), device=device), 40)
    npair = pair_features(g, k, c, bits)[0].shape[-1] if c["pairs"] else 0
    return Tagger(c, x.shape[-1], npair).to(device)


def evaluate(net, store, idx, n, sign, c, training=False):
    """Logits of the events idx, padded to n tokens; in the training also the loss for the hidden quantities."""
    x, k, m, g, bits = store.batch(idx, n, sign)
    target = None
    if training and c["aux"]:
        assert c["odd"], "the hidden-track task needs the charge-odd network; otherwise the hidden charge stays visible (set aux=0)"
        x, g, target = hide(x, g, k, store.dims, c["hide"])
    mixed = torch.is_autocast_enabled()
    with torch.autocast(x.device.type, enabled=False):   # masses, angles and vertices in 32 bits: autocast would run the dot products in 16 bits
        fp, M = pair_features(g, k, c, bits) if c["pairs"] else (None, None)
        m3 = triple_features(g, k) if c["pairs"] and c["three"] else None
    if m3 is not None and not mixed:
        m3 = m3.float()
    if c["odd"]:                         # no absolute charge among the features: columns 0 (total charge) and dims[0] (track charge)
        x[..., 0] = 0
        x[..., store.dims[0]] = 0
    return net(x.float(), k, m, fp, M, m3, g[..., 6], target)


@torch.no_grad()
def predict(net, store, c, pairs=250000, mixed=True):
    """Logit of every event. A network that is not exactly odd is made so by the average over the event and its charge conjugate."""
    net.eval()
    order = torch.argsort(store.length, stable=True)
    out = torch.zeros(store.n, device=store.device, dtype=torch.float64)
    ends = torch.searchsorted(store.length[order], torch.tensor([w - 1 for w in WIDTHS], device=store.device), right=True).tolist()      # events that fit each width
    i = 0
    with torch.compiler.set_stance("force_eager"), torch.autocast(torch.device(store.device).type, dtype=torch.bfloat16, enabled=mixed):
        for w, end in zip(WIDTHS, ends):
            size = max(64, pairs // max(w * w, w ** 3 // 16 if c["three"] else 0))
            while i < end:
                idx = order[i:min(i + size, end)]
                z = evaluate(net, store, idx, w, None, c).double()
                if not c["odd"]:
                    z = (z - evaluate(net, store, idx, w, -torch.ones(len(idx), device=store.device), c).double()) / 2
                out[idx] = z
                i += len(idx)
    assert i == store.n
    torch.cuda.empty_cache()
    return out


def predict32(net, store, c):
    """The final predictions: 32-bit numbers throughout, one fixed way of forming batches, so that a rerun gives the same values."""
    old = torch.backends.cuda.matmul.allow_tf32
    torch.backends.cuda.matmul.allow_tf32 = False
    try:
        return predict(net, store, c, 60000, mixed=False)
    finally:
        torch.backends.cuda.matmul.allow_tf32 = old


def lr_at(step, total, c):
    """Factor of the learning rate: a short linear rise, constant until the share `hold` of the training, then a cosine to `final`."""
    w = c["warm"] * total
    if step < w:
        return (step + 1) / w
    h = max(w, c["hold"] * total)
    if step < h:
        return 1.0
    x = (step - h) / max(total - h, 1)
    return c["final"] + (1 - c["final"]) * 0.5 * (1 + math.cos(math.pi * x))


def optimizers(net, c):
    """Muon for the hidden matrices, AdamW for the rest; no weight decay for biases, norms and the embeddings of masses and types."""
    adam = lambda g: torch.optim.AdamW(g, lr=torch.tensor(c["lr"], device="cuda"), betas=(0.9, c["beta2"]), fused=True, capturable=True)  # noqa: E731
    named = list(net.named_parameters())
    hidden = [p for n, p in named if p.dim() == 2 and n.split(".")[0] in ("blocks", "ups", "three", "e2", "h1", "pe") and not any(k in n for k in ("mass", "cont", "kind"))] if c["opt"] == "muon" else []
    ids = {id(p) for p in hidden}
    free = lambda n, p: p.dim() < 2 or "mass" in n or "kind" in n  # noqa: E731
    rest = [{"params": [p for n, p in named if id(p) not in ids and not free(n, p)], "weight_decay": c["wd"]}, {"params": [p for n, p in named if id(p) not in ids and free(n, p)], "weight_decay": 0.0}]
    return ([Muon(hidden, lr=c["lr"], weight_decay=c["wd"])] if hidden else []) + [adam(rest)]


def epoch_batches(store, B, pool, gen):
    """Every event at most once. Returns the event numbers (batches, B), in random order, and the width of each batch."""
    dev = store.device
    n = store.n // B
    perm = torch.randperm(store.n, generator=gen, device=dev)[:n * B]
    length = store.length[perm]
    whole = n // pool * pool * B
    blocks = [(0, whole, pool * B)] + ([(whole, n * B, n * B - whole)] if whole < n * B else [])
    out = []
    for a, b, size in blocks:
        if b > a:
            p, k = perm[a:b].view(-1, size), length[a:b].view(-1, size)
            out.append(p.gather(1, k.argsort(dim=1, stable=True)).view(-1, B))
    out = torch.cat(out)
    out = out[torch.randperm(len(out), generator=gen, device=dev)]
    return out, [width(int(x)) for x in store.length[out].amax(1).tolist()]


class Stepper:
    """Training steps. A step at a new width runs normally twice (this compiles the blocks); then the complete step - forward and backward
    pass, clipping, optimiser - is recorded as one CUDA graph and only replayed afterwards. The CPU launches one graph instead of thousands
    of small kernels. All random numbers in a step come from the default generator of the GPU, so they follow from the seed."""

    def __init__(self, net, opts, store, c):
        self.net, self.opts, self.store, self.c = net, opts, store, c
        self.idx = torch.zeros(c["batch"], dtype=torch.int64, device=store.device)
        self.lrs = [g["lr"] for o in opts for g in o.param_groups]
        self.total = torch.zeros((), device=store.device, dtype=torch.float64)
        self.seen, self.graphs, self.pool = {}, {}, None
        torch._dynamo.config.recompile_limit = 256
        torch._dynamo.config.accumulated_recompile_limit = 4096
        compile_features()
        for b in [*net.blocks, *(net.ups or []), net.three, net.pe]:
            if b is not None:
                b.compile(dynamic=False)

    def body(self, w):
        """One complete step on the events self.idx, padded to w tokens. Long events: the same batch in pieces."""
        c, B = self.c, self.c["batch"]
        for o in self.opts:
            o.zero_grad(set_to_none=True)
        y, s = self.store.y[self.idx], None
        if not c["odd"]:                 # the charge symmetry as augmentation
            s = torch.where(torch.rand(B, device=y.device) < 0.5, -1.0, 1.0)
            y = torch.where(s > 0, y, 1 - y)
        parts = max(1, math.ceil(B * w * w / c["maxpairs"]), math.ceil(B * w ** 3 / c["maxtriples"]) if c["three"] else 1)
        parts = 1 << (parts - 1).bit_length()
        size = B // parts
        for j in range(0, B, size):
            with torch.autocast("cuda", dtype=torch.bfloat16):
                out = evaluate(self.net, self.store, self.idx[j:j + size], w, None if s is None else s[j:j + size], c, training=True)
            logit, extra = out if isinstance(out, tuple) else (out, None)
            loss = bce = F.binary_cross_entropy_with_logits(logit, y[j:j + size]) / parts
            if extra is not None:
                loss = loss + c["aux"] * extra / parts
            loss.backward()
            self.total += bce.detach()
        torch.nn.utils.clip_grad_norm_(self.net.parameters(), c["clip"])
        for o in self.opts:
            o.step()

    def __call__(self, idx, w, lr):
        self.idx.copy_(idx)
        for x in self.lrs:
            x.fill_(lr)
        if w in self.graphs:
            self.graphs[w].replay()
            return
        k = self.seen[w] = self.seen.get(w, 0) + 1
        if k <= 2:
            return self.body(w)
        gc.collect()                               # no leftovers of the normal steps may be alive during the recording
        self.graphs[w] = torch.cuda.CUDAGraph()
        with torch.cuda.graph(self.graphs[w], pool=self.pool):
            self.body(w)
        self.pool = self.pool or self.graphs[w].pool()
        self.graphs[w].replay()                    # recording does not execute anything


def fit(c, train, val, log=print, checkpoint=None):
    """Trains one network and returns it with the history. The validation file is only looked at after each epoch; nothing follows from it.
    checkpoint: file that is written after every epoch; if it exists, the training continues from it with the same random numbers."""
    torch.manual_seed(c["seed"])
    net = build(c, train)
    count = sum(p.numel() for p in net.parameters())
    opts = optimizers(net, c)
    run = Stepper(net, opts, train, c)
    B, steps = c["batch"], train.n // c["batch"]
    total = int(steps * c["epochs"])
    gen = torch.Generator(train.device)
    gen.manual_seed(c["seed"])
    step, start, hist, before, lost = 0, time.time(), [], 0.0, 0
    assert total * B <= BUDGET, f"{total * B} training events are more than the reference has had"
    log(f"seed {c['seed']}: {count} parameters, {total} steps of {B} events")
    if checkpoint and os.path.exists(checkpoint):
        s = torch.load(checkpoint, map_location="cpu", weights_only=False)
        assert s["cfg"] == c, "the checkpoint belongs to other settings"
        net.load_state_dict(s["net"])
        for o, x in zip(opts, s["opts"]):
            if isinstance(o, Muon):
                o.restore(x)
            else:
                lrs = [g["lr"] for g in o.param_groups]
                o.load_state_dict(x)
                for g, lr in zip(o.param_groups, lrs):       # the learning rate must stay the tensor on the GPU that the recorded steps read
                    g["lr"] = lr
        gen.set_state(s["gen"])
        torch.cuda.set_rng_state(s["cuda"])
        step, hist, before, lost = s["step"], s["hist"], s["seconds"], s["lost"] + steps * B          # steps after the last checkpoint are lost: at most one epoch, counted in full
        log(f"continues after step {step}; up to {steps * B} training events were lost and are counted")
    while step < total:
        net.train()
        run.total.zero_()
        seen, t0 = 0, time.time()
        for idx, w in zip(*epoch_batches(train, B, c["pool"], gen)):
            if step >= total:
                break
            run(idx, w, c["lr"] * lr_at(step, total, c))
            step += 1
            seen += 1
        tr, tt = float(run.total) / seen, time.time() - t0
        z = predict(net, val, c)
        assert bool(torch.isfinite(z).all()) and math.isfinite(tr), "the training has failed: outputs that are not finite numbers"
        m = metrics.fast(z, val.y)
        hist.append({"epoch": round(step / steps, 3), "learning_rate": c["lr"] * lr_at(step, total, c), "train_loss": tr, **m, "seconds": round(tt, 1)})
        log(f"epoch {step / steps:.2f}: train {tr:.5f} val {m['loss']:.5f} eps {m['eps']:.5f} auc {m['auc']:.5f}  {tt:.0f} s, {seen * B / tt:.0f} events/s")
        if checkpoint:
            torch.save({"cfg": c, "net": net.state_dict(), "opts": [o.saved() if isinstance(o, Muon) else o.state_dict() for o in opts], "gen": gen.get_state(),
                        "cuda": torch.cuda.get_rng_state(), "step": step, "hist": hist, "seconds": before + time.time() - start, "lost": lost}, checkpoint + ".tmp")
            os.replace(checkpoint + ".tmp", checkpoint)
    return net, {"history": hist, "parameters": count, "training_events_processed": step * B + lost, "of_these_lost_in_interruptions_at_most": lost, "wall_seconds": round(before + time.time() - start)}
