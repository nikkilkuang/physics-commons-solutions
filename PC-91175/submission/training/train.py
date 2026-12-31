"""Training of one run:  python train.py --seed K --prep /data --out ../model  [--device cuda] [--workers 3]
Reads only prep/public (training events; validation events only to print the loss) and writes one file with the weights of all networks.

Preparation:
1. Smooth weights of the signal events (signal_weights.py).
2. Constants of the balance fit: mass of the Higgs candidates, jet resolution, soft momentum (calibration.py).
3. Four small "scout" networks, trained on the training events. They only say how signal-like an event is.
4. Our own hemisphere mixing of the background training events with a learned density ratio (mixing.py), in two recipes. Signal-like mixed events are kept more often and weighted down accordingly.
Main part:
5. The final networks, in many small groups. Every group has its own settings for the structure, the regularisation and the training of its networks (groups.py). They are trained on signal, real background and mixed background (one half of the groups with the mixed events of the first recipe, the other half with those of the second).
The score is the plain mean of all networks. Networks with different settings make partly different errors. In our tests their mean was about 1% better than the mean of equally many networks with our standard setting.

Several groups are trained at the same time on one GPU, each by a process of its own (--workers). Every group has its own random numbers, derived from the seed and the number of the group, so they do not depend on the number of processes. The results of two runs with the same seed still differ slightly, because a GPU does not always add in the same order.
A group that fails (for example because another program needs the memory of the GPU) is trained again at the end. If that fails too, or if many networks are broken, the program stops with an error and writes no weights."""
import argparse, gc, math, multiprocessing, os, sys, threading, time
from concurrent.futures import ProcessPoolExecutor, as_completed
sys.dont_write_bytecode = True                             # no additional files in the directory of the submission
import numpy as np, torch, torch.nn.functional as F
import kinematics as kin, mixing, signal_weights
from calibration import calibrate
from data import Data
from groups import GROUPS
from network import PairingNet
from optimizer import Optimizer, Step

MIXING = dict(neighbours=40, neighbours_part=16, networks=12, at_once=12, net=dict(d=40, H=4, L=3, ff=80, dp=20, h=60, dt=15, drop=.05), epochs=32, batch=2048, lr=3e-3, decay=3e-2, muon=1.4e-2, muon_decay=.1, soft=.4, events=2000000, keep_min=.02)
SETTINGS = dict(
    scouts=dict(networks=4, net=dict(d=48, H=4, L=3, ff=128, dp=24, h=64, dt=16, drop=.1), steps=5000, signal=128, real=896, mixed=0, share_mixed=0., lr=1e-3, decay=1e-2, soft=0., prior=.1),
    mixing=[dict(MIXING, weighted=True, crossed=True, at_once=10, mixed_samples=2),                  # first recipe: three-tag data and top events are mixed
            dict(MIXING, weighted=False, crossed=False, mixed_samples=1)],                          # second recipe: only three-tag data; all top events are real
    main=dict(networks=2, net=dict(d=96, ff=192, dp=48, dt=24), decay=1e-2),          # the same for all final networks
    groups=GROUPS)                                         # everything else: 32 settings with two values each; prior: sum of the signal weights / sum of the background weights in the loss


def validation_loss(net, data, prior):
    """Cross entropy with equal sums for signal and background, mean over the networks. Only printed; nothing is chosen with it."""
    x, n, y, w = data.val
    s = y == 2
    w = torch.where(s, w / w[s].sum(), w / w[~s].sum()) / 2
    o = torch.cat([net(x[j][None], n[j][None]).float() for j in torch.arange(len(n), device=x.device).split(2048)], 1) - math.log(prior)
    return (w * (F.softplus(o) - s * o)).sum(1).mean().item()


def train_networks(data, use, signal_weight, bank, c, constants, gen, log, mixed_samples=1):
    """Independent networks with the same settings c, trained side by side on batches of fixed composition: signal, real background (three-tag data and top), mixed background (bank: jets, numbers of selected jets, weights)."""
    dev, M, ns, nr, nm = data.device, c['networks'], c['signal'], c['real'], c['mixed']
    i = (use & (data.y == 2)).nonzero()[:, 0]
    sx, sn, sp = data.x[i], data.n[i], signal_weight[i].expand(M, -1)                                 # sp, bp: probabilities (networks, events)
    k = (use & (data.y < 2)).nonzero()[:, 0]
    bx, bn, bw = data.x[k], data.n[k], data.w[k]
    mixable = (data.y[k] <= mixed_samples - 1) & kin.in_region(bx)         # where mixed events exist they stand for a share of the real events
    bp = (bw * torch.where(mixable, 1 - c['share_mixed'], 1.)).expand(M, -1)
    mixed_sum = c['share_mixed'] * (bw * mixable).sum() / bw.sum()         # weight of the mixed events in the background; the rest are real events
    if c.get('own_share'):                                 # every network draws from its own random share of the training events
        sp = sp * (torch.rand(sp.shape, device=dev, generator=gen) < c['own_share'])
        bp = bp * (torch.rand(bp.shape, device=dev, generator=gen) < c['own_share'])
    net = PairingNet(M, **c['net'], constants=constants).to(dev)
    optimizer = Optimizer(net, c['lr'], c['decay'], c.get('muon', 0.), c.get('muon_decay', 0.), c.get('momentum', .95), c.get('smallest', 16), c.get('average', 0.))
    fast = mixing.compiled(net)
    target = torch.cat([torch.ones(M, ns, device=dev), torch.zeros(M, nr + nm, device=dev)], 1)

    def compute(x, n, w, rate, keep):
        with torch.autocast(dev.type, dtype=torch.bfloat16, cache_enabled=False): o = fast(x, n)
        o = o.float()
        loss = (w * (F.softplus(o) - target * o)).sum()    # cross entropy
        for p in optimizer.P: p.grad = None
        loss.backward()
        optimizer.step(rate, keep)
        return loss.detach()

    step = Step(compute)
    t0, T, block = time.time(), c['steps'], 100
    for t in range(T):
        k = t % block
        if k == 0:
            js = torch.multinomial(sp, block * ns, replacement=True, generator=gen).view(M, block, ns)
            jr = torch.multinomial(bp, block * nr, replacement=True, generator=gen).view(M, block, nr)
        s, r = js[:, k], jr[:, k]
        x, n = [sx[s], bx[r]], [sn[s], bn[r]]
        w = [torch.full((M, ns), c['prior'] / ns, device=dev), ((1 - mixed_sum) / nr).expand(M, nr)]      # the event weights are in the drawing
        if nm:
            j = torch.randint(0, len(bank[1]), (M, nm), device=dev, generator=gen)
            x.append(bank[0][j]); n.append(bank[1][j]); w.append(bank[2][j] * mixed_sum / nm)
        x, n, w = mixing.reflect(torch.cat(x, 1), gen), torch.cat(n, 1), torch.cat(w, 1)
        if c['soft']: x = mixing.remove_soft_jets(x, c['soft'], gen)
        if c.get('jitter'): x = mixing.jitter(x, c['jitter'], gen)
        rise, fall = min(1., (t + 1) / (.05 * T)), max(0., (t - .05 * T) / (.95 * T))
        fall = min(1., (1 - fall) / (1 - c['flat'])) if c.get('flat') else .5 * (1 + math.cos(math.pi * fall))          # flat: constant rate for this share of the training, then a straight line; otherwise half a cosine
        rate, keep = rise * (c.get('floor', .01) + (1 - c.get('floor', .01)) * fall), min(c.get('average', 0.), (1 + t) / (10 + t))
        loss = step(x, n, w, *torch.tensor([rate, keep], device=dev))
    net.eval()
    optimizer.finish()
    with torch.no_grad(): log(f'    {M} networks, {T} steps, {time.time() - t0:.0f} s: loss of the last batch {loss.item() / M:.4f}, on validation events {validation_loss(net, data, c["prior"]):.5f}')
    return net


def mean_score(net, x, n):
    with torch.no_grad(): return torch.cat([net(x[j][None], n[j][None]).float().mean(0) for j in torch.arange(len(n), device=x.device).split(32768)])


def own_numbers(seed, number, device):
    """Random numbers that depend only on the seed and on this number. Sets the general generator (start values, dropout); returns another one (events of the batches and their random changes)."""
    a, b = (int(k) for k in np.random.SeedSequence([seed, number]).generate_state(2, np.uint64))
    torch.manual_seed(a)
    return torch.Generator(device).manual_seed(b)


def training_events(data, holdout): return torch.ones_like(data.part, dtype=torch.bool) if holdout is None else data.part != holdout


# ---------------------------------------------------------------- preparation: what all groups share
def prepare(seed, prep, device, settings, holdout, say):
    """Smooth signal weights, constants of the balance fit, mixed events with weights (one bank for every recipe)."""
    torch.manual_seed(seed)
    gen = torch.Generator(device).manual_seed(seed + 2 ** 32)                # on a GPU another sequence than dropout, which uses the seed itself
    data = Data(os.path.join(prep, 'public'), device)
    use = training_events(data, holdout)
    say(f'seed {seed}: {int(use.sum())} training events')
    i = (use & (data.y == 2)).nonzero()[:, 0]
    a = [t[i].cpu().numpy() for t in (data.x, data.n, data.w, data.part)]
    signal_weight = torch.zeros_like(data.w)
    signal_weight[i] = torch.tensor(signal_weights.smooth(*a, seed), dtype=torch.float32, device=device)
    say(f'smooth signal weights: {len(i)} events, effective number {a[2].sum() ** 2 / (a[2] ** 2).sum():.0f} -> {(signal_weight.sum() ** 2 / (signal_weight ** 2).sum()).item():.0f}')
    constants = calibrate(data.x[i], signal_weight[i])
    say('constants of the balance fit: mass {:.2f} GeV, soft momentum {:.2f} GeV, jet resolution^2 {:.5f} + {:.2f} GeV^2 / pT^2, additional variance {:.5f}'.format(*constants))
    say('scout networks')
    scouts = train_networks(data, use, signal_weight, None, settings['scouts'], constants, gen, say)
    banks, needed = [], {settings['groups'][i]['bank'] for i in chosen(settings)}
    for k, recipe in enumerate(settings['mixing']):
        if k not in needed:                                # only in tests with a part of the groups
            banks.append(None)
            continue
        if k: gen = own_numbers(seed, 1000 + k, device)
        mix = mixing.Mixing(data, use, gen, recipe, constants, say)
        mix.fit()
        banks.append(mix.bank(lambda x, n: torch.sigmoid(mean_score(scouts, x, n))))
        del mix
    return dict(signal_weight=signal_weight, constants=constants, banks=banks)


# ---------------------------------------------------------------- groups of networks, each trained by one of several processes
SHARED = {}                                                # what a process needs for every group; filled once by `start`
MEMORY = 4e9                                               # bytes of free GPU memory for every process; about 2 GB are used


def start(seed, prep, device, settings, holdout, shared, threads):
    """First steps of a new process."""
    parent = os.getppid()

    def end_with_parent():
        while os.getppid() == parent: time.sleep(5)
        os._exit(1)

    threading.Thread(target=end_with_parent, daemon=True).start()              # no process is left over if the main program is killed
    torch.set_float32_matmul_precision('high')
    torch.set_num_threads(threads)
    data = Data(os.path.join(prep, 'public'), torch.device(device))
    put = lambda a: torch.as_tensor(a, device=device)
    SHARED.update(seed=seed, settings=settings, data=data, use=training_events(data, holdout), signal_weight=put(shared['signal_weight']), constants=shared['constants'], banks=[b and [put(a) for a in b] for b in shared['banks']])


def chosen(settings):
    """Numbers of the groups that are trained: all, or only some of them in tests of the method (setting `only`)."""
    return settings.get('only') or range(len(settings['groups']))


def merged(settings, number):
    """All settings of a group."""
    main, group = settings['main'], settings['groups'][number]
    return {**main, **group, 'net': {**main['net'], **group.get('net', {})}}


def train_group(number):
    """Trains the networks of one group. Returns its structure, the parameters of its networks and the lines for the log."""
    z, lines, t0 = SHARED, [], time.time()
    data, c = z['data'], merged(z['settings'], number)
    torch.compiler.reset()                                 # frees what the last group of this process has left, also after an error
    gc.collect()
    if data.device.type == 'cuda': torch.cuda.empty_cache()
    gen = own_numbers(z['seed'], number, data.device)      # own random numbers for every group
    net = train_networks(data, z['use'], z['signal_weight'], z['banks'][c['bank']], c, z['constants'], gen, lines.append, z['settings']['mixing'][c['bank']]['mixed_samples'])
    sample = z['use'].nonzero()[:4096, 0]
    with torch.no_grad(): out = net(data.x[sample][None], data.n[sample][None]).float()
    good = torch.stack([v.flatten(1).isfinite().all(1) for v in net.state_dict().values()]).all(0) & out.isfinite().all(1)
    if not good.all(): lines.append(f'    WARNING: {int((~good).sum())} networks are broken (parameters or outputs on training events are not finite) and are left out')
    state = {name: v[good].cpu().numpy() for name, v in net.state_dict().items()}
    return dict(number=number, net=c['net'], networks=int(good.sum()), state=state, lines=lines, seconds=time.time() - t0)


def train_groups(shared, seed, prep, device, settings, holdout, workers, say):
    """Trains all groups in several processes, the largest ones first."""
    def work(i):                                           # rough computing time of a group
        c = merged(settings, i)
        return c['networks'] * c['steps'] * (c['signal'] + c['real'] + c['mixed']) * c['net']['L']

    def finished(r):
        done[r['number']] = r
        say(f'group {r["number"] + 1} finished after {r["seconds"]:.0f} s ({len(done)} of {len(numbers)}), {settings["groups"][r["number"]]}')
        for line in r['lines']: say(line)

    def attempt(numbers, workers):
        """Trains these groups. Returns the numbers of those that failed."""
        failed, arguments = [], (seed, prep, str(device), settings, holdout, copies, max(1, min(8, (os.cpu_count() or 1) // workers)))
        pool = ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context('spawn'), initializer=start, initargs=arguments)
        try:
            jobs = {pool.submit(train_group, i): i for i in numbers}
            for job in as_completed(jobs):
                try: result = job.result()
                except Exception as error:
                    failed.append(jobs[job])
                    say(f'group {jobs[job] + 1} failed: {type(error).__name__}: {str(error).strip()[:300]}')
                else: finished(result)
        finally: pool.shutdown(cancel_futures=True)
        return failed

    done, numbers = {}, chosen(settings)
    copies = dict(signal_weight=shared['signal_weight'].cpu().numpy(), constants=shared['constants'], banks=[b and [t.cpu().numpy() for t in b] for b in shared['banks']])          # what the other processes need
    shared.clear()                                         # the memory of the GPU is free for them
    gc.collect()
    if device.type == 'cuda':
        torch.cuda.empty_cache()
        workers = max(1, min(workers, int(torch.cuda.mem_get_info(device)[0] / MEMORY)))
    say(f'{len(numbers)} groups of networks, {workers} at the same time')
    failed = attempt(sorted(numbers, key=work, reverse=True), workers)
    if failed:
        say(f'{len(failed)} groups failed and are trained again, one at a time')
        if attempt(failed, 1): raise RuntimeError('some groups could not be trained')
    return [done[i] for i in numbers]


def run(seed, prep, device, settings=SETTINGS, holdout=None, workers=3, log=print):
    """holdout: part of the training events (number modulo 5) that is left out, for tests of the method; None in the submitted runs and in their repetition."""
    t0 = time.time()
    say = lambda text: log(f'[{time.time() - t0:6.0f} s] {text}')
    torch.set_float32_matmul_precision('high')
    device = torch.device(device)
    trained = train_groups(prepare(seed, prep, device, settings, holdout, say), seed, prep, device, settings, holdout, workers, say)
    total, expected, structures = sum(r['networks'] for r in trained), sum(merged(settings, r['number'])['networks'] for r in trained), []
    if total < .9 * expected: raise RuntimeError(f'only {total} of {expected} networks are usable')
    for net in [n for i, n in enumerate(r['net'] for r in trained) if n not in [r['net'] for r in trained[:i]]]:           # groups of equal structure together
        same = [r for r in trained if r['net'] == net and r['networks']]
        if same: structures.append(dict(net=net, networks=sum(r['networks'] for r in same), weight=torch.full((sum(r['networks'] for r in same),), 1 / total),
                                        group=torch.cat([torch.full((r['networks'],), r['number']) for r in same]), state={name: torch.cat([torch.from_numpy(r['state'][name]) for r in same]) for name in same[0]['state']}))
    say(f'done, {total} of {expected} networks with {len(structures)} structures, sum of their weights {sum(z["weight"].sum().item() for z in structures):.6f}')
    return dict(structures=structures)                     # weight: weight of every network in the score


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--seed', type=int, required=True)
    p.add_argument('--prep', default='/data')
    p.add_argument('--out', required=True)
    p.add_argument('--device', default='cuda')
    p.add_argument('--workers', type=int, default=3, help='number of groups that are trained at the same time; only for speed')
    p.add_argument('--holdout', type=int, choices=range(5), help='only for tests of the method: leaves out this part of the training events')
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    result = run(a.seed, a.prep, a.device, holdout=a.holdout, workers=a.workers, log=lambda t: print(t, flush=True))
    torch.save(result, os.path.join(a.out, f'weights_seed{a.seed}.pt' if a.holdout is None else f'holdout{a.holdout}_seed{a.seed}.pt'))
