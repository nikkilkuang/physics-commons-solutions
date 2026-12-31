"""Markdown tables for README.md from the result files (all numbers: validation file).

  python make_tables.py results  /workspace/submission/validation/all_metrics.json     per seed: eps, log loss, AUC, C, strata, events, time; mean and scatter
  python make_tables.py reference  all_metrics.json                                     the trainings of the matched reference
  python make_tables.py conditions report.json                                          section-9 test and conditions (report of valcheck.py)
  python make_tables.py ablation /workspace/runs/ablation                               the runs of ablation.sh"""
import glob, json, os, sys
import numpy as np

STRATA = ('lepton', 'kaon', 'other', 'tracks1-3', 'tracks4-6', 'tracks7+')

def results(path):
    R = json.load(open(path))
    print('| Network | ε | log loss | AUC | C | ε lepton-like / kaon-like / other | ε 1-3 / 4-6 / 7+ tracks | training events | hours |\n|---|---|---|---|---|---|---|---|---|')
    for k, m in R.items():
        s = [f"{m['eps_' + x]:.3f}" for x in STRATA]
        print(f"| {k} | {m['eps']:.5f} | {m['loss']:.5f} | {m['auc']:.5f} | {m['C']:.4f} | {' / '.join(s[:3])} | {' / '.join(s[3:])} | {m['events'] / 1e6:.1f} M | {m['seconds'] / 3600:.1f} |" if 'events' in m else
              f"| {k} | {m['eps']:.5f} | {m['loss']:.5f} | {m['auc']:.5f} | {m['C']:.4f} | {' / '.join(s[:3])} | {' / '.join(s[3:])} | | |")
    for g in ('submission', 'reference'):
        e = [m['eps'] for k, m in R.items() if k.startswith(g)]
        if len(e) > 1: print(f"\nMean ε of the {g}: {np.mean(e):.5f}, standard deviation between the {len(e)} seeds {np.std(e, ddof=1):.5f} ({100 * np.std(e, ddof=1) / np.mean(e):.2f}%).")
    a, b = ([m['eps'] for k, m in R.items() if k.startswith(g)] for g in ('submission', 'reference'))
    if a and b: print(f"\nGain: {100 * (np.mean(a) / np.mean(b) - 1):+.2f}%.")

def conditions(path):
    r = json.load(open(path))
    print(f"Gain G = {100 * r['G']:+.2f}%, one-sided 95% lower bound {100 * r['G.lower']:+.2f}%. L3 test: d = {r['L3.d']:.5f}, t·σ = {r['L3.t'] * r['L3.sigma']:.5f}: {'passed' if r['L3.pass'] else 'not passed'}.\n")
    print('A minus sign is better for log loss, C, abs(Δw) and abs(μ), a plus sign for AUC and ε. A condition fails if a quantity gets worse by more than the tolerance, and this is significant, or by more than the hard limit in any case.\n')
    print('| Quantity | change against the reference | tolerance | hard limit | |\n|---|---|---|---|---|')
    names = {'loss': 'log loss', 'auc': 'AUC', 'C': 'calibration error C'} | {f'adw:{i}': f'abs(Δw), bin {i + 1}' for i in range(7)} | {f'amu:{i}': f'abs(μ), bin {i + 1}' for i in range(7)}
    names |= {f'eps:{i}': 'ε, ' + n for i, n in enumerate(('lepton-like', 'kaon-like', 'other', '1-3 tracks', '4-6 tracks', '7+ tracks'))}
    f = lambda x: '' if x is None else f'{x:+.4f}'; g = lambda x: '' if x is None else f'{x:.4f}'  # noqa: E731
    for k in [k for k in r if k.startswith('cond.') and k.endswith('.pass')]:
        b = k[:-5]; n = b[5:]
        print(f"| {names.get(n, n)} | {f(r.get(b + '.d'))} | {g(r.get(b + '.tolerance'))} | {g(r.get(b + '.hard'))} | {'ok' if r[k] else 'not tested' if r[k] is None else 'FAILS'} |")

def ablation(folder):
    N = {'full': 'the full method', 'no_vertex': 'without vertex fits and resolutions (no event vertex, no two-track vertices, no impact parameter in units of its resolution; each track keeps its distance from the beam axis)', 'relative_xy': 'without vertex fits and resolutions, and each track with its distance from the leading track only, as the file gives it', 'no_hidden_task': 'without the hidden-track task',
         'no_exact_symmetry': 'without the exact charge symmetry (instead: charge-flipped copies in the training, and the prediction averaged over the event and its flipped copy) and without the hidden-track task', 'no_candidates': 'without π⁰ and K_S candidates as tokens', 'raw_id': 'identification as the probabilities of the file instead of logarithms of likelihood ratios', 'no_triangles': 'without triangle updates of the pair states',
         'no_three_body': 'without three-body masses', 'no_pairs': 'without any pair features and pair states', 'adamw': 'AdamW instead of Muon', 'cosine': 'cosine decay over the whole training', 'old_recipe': 'both: AdamW and a cosine decay over the whole training, that is the method without my recipe', 'recipe_only': 'only the recipe (Muon, constant rate, short decay) on a plain transformer over the same particles', 'plain': 'none of these: a plain transformer over the same particles, AdamW, cosine', 'plain_large': 'the same plain transformer, larger (256 instead of 192 numbers per token, 8 instead of 6 layers)'}
    R = {n: [json.load(open(p)) for p in (os.path.join(folder, x, 'summary.json') for x in (n, n + '_again')) if os.path.exists(p)] for n in N}; R = {n: r for n, r in R.items() if r}          # one or two seeds of every variant
    mean = lambda n, k='eps': float(np.mean([r['validation'][k] for r in R[n]])); full = mean('full')  # noqa: E731
    print('| Variant (16 passes over the training file) | seeds | ε of each seed | difference of the mean | log loss | AUC | parameters | hours |\n|---|---|---|---|---|---|---|---|')
    several = ('old_recipe', 'recipe_only', 'plain', 'plain_large'); order = ['full'] + sorted((n for n in R if n != 'full' and n not in several), key=mean) + [n for n in several if n in R]
    for n in order:
        if n == next((x for x in order if x in several), None): print('| *several parts at once:* | | | | | | | |')
        r = R[n]; d = '' if n == 'full' else f"{mean(n) - full:+.4f}".replace('-', '−')
        print(f"| {N[n]} | {', '.join(str(x['seed']) for x in r)} | {', '.join(format(x['validation']['eps'], '.4f') for x in r)} | {d} | {mean(n, 'loss'):.4f} | {mean(n, 'auc'):.4f} | {r[0]['parameters'] / 1e6:.2f} M | {np.mean([x['wall_seconds'] for x in r]) / 3600:.1f} |")

def reference(path):
    R = {k.split()[-1]: m for k, m in json.load(open(path)).items() if k.startswith('reference')}
    print('| Seed of the matched reference | epochs | training events | best epoch (step) | validation loss there | ε | hours |\n|---|---|---|---|---|---|---|')
    for k, m in R.items(): print(f"| {k} | {m['epochs']}{'' if m['stopped_early'] else ' (limit)'} | {m['events'] / 1e6:.1f} M | {m['best_epoch']} ({m['best_step']:,}) | {m['best_validation_loss']:.5f} | {m['eps']:.5f} | {m['seconds'] / 3600:.1f} |")

{'results': results, 'reference': reference, 'conditions': conditions, 'ablation': ablation}[sys.argv[1]](sys.argv[2])
