"""final/results.json: every number quoted in README.md, manifest.json and status.json, read from the trial records and the evaluation reports.
Usage: collect.py  (needs final/seed{1,2,3}, final/seed1_repeat, final/eval/*). Background-only quantities; nothing here involves a signal or test event."""
import json, os, re, sys, subprocess
os.environ.setdefault('MODES', 'class'); sys.path.insert(0, '/workspace/scratch'); sys.path.insert(0, '/workspace/code')
import numpy as np, cmp2, suite
V = 'v5'; F = '/workspace/final'; E = F + '/eval'
T = [json.loads(l) for l in open('/workspace/trials.jsonl')]
J = lambda p: json.load(open(p))
R = {}
# 1. candidates on the current suite: 3-seed ensembles, leave-one-group-out and all classes
P = {'1e-5': (0.5e-5, 1e-5, 2e-5), '1e-4': (1e-4,)}
runs = {'C': [f'C1{V}-w-s{s}' for s in (1000, 1001, 1002)], 'D': [f'D1{V}-w-s{s}' for s in (1000, 1001, 1002)]}
L = {k: cmp2.load('+'.join(v)) for k, v in runs.items()}
ref = {fp: cmp2.logo(*L['D'], 0.5, 'class', P[fp]) for fp in P}
def cand(spec, a):
    o = {}
    for fp in P:
        r = cmp2.logo(*spec, a, 'class', P[fp]); f = cmp2.full(*spec, a, 'class', P[fp])
        o[fp] = {'J_LOGO': round(r['J'], 3), 'J_LOGO_sigma': round(r['J_sigma'], 3), 'J_all': round(f['J'], 3), 'minus_final_method': [round(r['J'] - ref[fp]['J'], 3), round(float((r['J_boot'] - ref[fp]['J_boot']).std()), 3)],
                 'tpr_logo_percent': {k: round(v, 3) for k, v in r['tpr_1e-5_percent'].items()}, 'tpr_all_percent': {k: round(v, 3) for k, v in f['tpr_1e-5_percent'].items()}}
    return o
R['candidates'] = {f'{k} ensemble of 3, alpha {a}': cand(L[k], a) for k in L for a in (1, 0.5)}
R['candidates_single_seeds_J_LOGO'] = {f'{k} alpha {a}': [round(cmp2.logo(*cmp2.load(r), a, 'class', P['1e-5'], boot=False)['J'], 3) for r in runs[k]] for k in runs for a in (1, 0.5)}
b = [r for r in T if r['id'] == f'B-{V.upper()}'][-1]
R['candidates']['B density-only, 1 network'] = cand(cmp2.load(f'B-{V.upper()}'), 1)
R['candidates']['D single network, alpha 0.5 (seed 1000)'] = cand(cmp2.load(runs['D'][0]), 0.5)
R['density_only'] = {'J_all': round(b['J_all'], 3), 'J_sigma': round(b['J_sigma'], 3), 'tpr_percent': b['tpr_1e-5_percent'], 'stress': b['stress_tpr_1e-5_percent']}
A = [r for r in T if r.get('family') == 'A' and r.get('suite') == V]
R['family_A'] = {r['id']: {'J': round(r['J_all'], 3), 'J_sigma': round(r['J_sigma'], 3), 'tpr_percent': r['tpr_1e-5_percent'], 'stress': r['stress_tpr_1e-5_percent']} for r in A}
# rotated split: same recipe, held-out third that no decision ever used
fr = [r['id'] for r in T if r.get('suite') == V + '-fresh']
if len(fr) >= 2:
    LF = cmp2.load('+'.join(fr)); keep = suite.SCR, getattr(suite.boot_weights, 'n', None); suite.SCR = '/workspace/scratch/fresh'
    if hasattr(suite.boot_weights, 'n'): del suite.boot_weights.n
    o = {}
    for fp in P:
        r = cmp2.logo(*LF, 0.5, 'class', P[fp]); f = cmp2.full(*LF, 0.5, 'class', P[fp]); o[fp] = {'J_LOGO': round(r['J'], 3), 'J_LOGO_sigma': round(r['J_sigma'], 3), 'J_all': round(f['J'], 3), 'tpr_all_percent': {k: round(v, 3) for k, v in f['tpr_1e-5_percent'].items()}, 'tpr_logo_percent': {k: round(v, 3) for k, v in r['tpr_1e-5_percent'].items()}}
    R['rotated_split_D_alpha_0.5'] = {'runs': fr, 'n_heldout': len(LF[0]['bkg']), **o}
    suite.SCR = keep[0]; suite.boot_weights.n = keep[1]
st = [r for r in T if r['id'] == 'S10k5-i-logo'][-1]
R['student_trial'] = {'J_LOGO': round(st['J_LOGO'], 3), 'J_all': round(st['J_all'], 3), 'J_sigma': round(st['J_sigma'], 3), 'tpr_logo_percent': st['tpr_logo_1e-5_percent'], 'tpr_all_percent': st['tpr_1e-5_percent'], 'stored_numbers': st['stored_numbers']}
# 2. validation with held-out categories, all generator versions
R['heldout_categories'] = {}
for r in T:
    if r.get('status') == 'validation':
        R['heldout_categories'].setdefault(r['category'], {})[r.get('generator', 'v3')] = {'events_in_HO': r['n_category_heldout'], **r['tpr_percent']}
# 3. final models
S = {}
for k in (1, 2, 3):
    for tr in ('open', 'budget10k'):
        d = f'{F}/seed{k}' + ('' if tr == 'open' else '/budget10k'); m = J(d + '/submission.json'); e = J(f'{E}/seed{k}_{tr}.json')
        e.pop('heldout_background_score_histogram', None)
        S[f'seed{k}_{tr}'] = {'sha256': m['model_sha256'], 'commit': m['code_commit'], 'resources': m['resources'], 'onnx_check': m['onnx_check'], 'validation_cross_entropy': m.get('validation_cross_entropy'), 'evaluation': e}
R['final'] = S
# same seed, other CPU kernels (AVX2 instead of AVX-512): what a retraining on another machine changes
if os.path.exists(f'{E}/seed1_avx2_open.json'):
    R['seed1_avx2'] = {}
    for tr in ('open', 'budget10k'):
        a, b = J(f'{E}/seed1_{tr}.json'), J(f'{E}/seed1_avx2_{tr}.json'); x, y = np.load(f'{E}/seed1_{tr}_ho_scores.npy'), np.load(f'{E}/seed1_avx2_{tr}_ho_scores.npy'); t = lambda s, n: set(np.argsort(-s, kind='stable')[:n].tolist())
        R['seed1_avx2'][tr] = {'J_all': [a['J_all'], b['J_all']], 'J_LOGO': [a.get('J_LOGO'), b.get('J_LOGO')], 'ratio_of_efficiency': {f: round(b['tpr_percent_at_1e-5'][f] / a['tpr_percent_at_1e-5'][f], 3) for f in a['tpr_percent_at_1e-5']}, 'common_top20': len(t(x, 20) & t(y, 20)), 'common_top200': len(t(x, 200) & t(y, 200))}
lab = {'A1': 'SM + 1 object', 'A2': 'SM + 2 objects', 'A3': 'SM + 3 objects', 'O2': '2 SM events overlaid', 'O3': '3 SM events overlaid', 'S': 'object kinds swapped', 'K': 'kinematics scrambled'}
D = S['seed1_open']['evaluation']; pil = R['family_A']['A-pilot_ae-1001']['tpr_percent']
rows = [['Synthetic groups, each scored without its own classes', None, None]] + [[lab[f], D['logo_tpr_percent_at_1e-5'][f], pil[f]] for f in lab]
rows += [['Real SM categories, removed from training', None, None]]
cl = {'EMU': 'isolated e + mu', '3L': 'three isolated leptons', '6J': 'six or more jets', 'COLL': 'two leptons within dR 0.2', 'Z': 'Z candidates', 'HMET': 'MET > 100 GeV', 'HLEP': 'lepton pT > 100 GeV', 'HHT': 'jet pT sum > 300 GeV'}
rows += [[cl[c], R['heldout_categories'][c][V]['D a=0.5']['1e-05'][0], R['heldout_categories'][c][V]['pilot AE']['1e-05'][0]] for c in cl if V in R['heldout_categories'].get(c, {})]
R['figure_rows'] = rows
json.dump(R, open(F + '/results.json', 'w'), indent=1); print(json.dumps({k: R[k] for k in ('candidates_single_seeds_J_LOGO', 'figure_rows')}, indent=1))
for k, v in S.items(): e = v['evaluation']; print(k, 'J_all %.3f' % e['J_all'], 'J_LOGO', e.get('J_LOGO'), 'closure', e['closure_I_over_background_rate'], v['resources'])
