"""Markdown tables of README.md from final/results.json (so that no number is typed by hand)."""
import json
import numpy as np
R = json.load(open('/workspace/final/results.json')); f = lambda v: f'{v:.2g}' if abs(v) < 10 else f'{v:.0f}'
def pct(v): return '<0.0002' if v == 0 else (f'{v:.4f}'.rstrip('0') if v < 0.01 else f'{v:.3g}')
FAM = ['A1', 'A2', 'A3', 'O2', 'O3', 'S', 'K']
print('### selection\n'); print('| candidate | synthetic classes | J_LOGO at 1e-5 | difference to the final method | J_LOGO at 1e-4 | J, all classes, 1e-5 |\n|---|---|---|---|---|---|')
C = R['candidates']
def row(n, cl, o): print(f"| {n} | {cl} | {o['1e-5']['J_LOGO']:.2f} | {o['1e-5']['minus_final_method'][0]:+.2f} ± {o['1e-5']['minus_final_method'][1]:.2f} | {o['1e-4']['J_LOGO']:.2f} | {o['1e-5']['J_all']:.2f} |")
row('**D, power mean 0.5 (final method)**, 3 networks', '7 perturbation + V', C['D ensemble of 3, alpha 0.5']); row('D, arithmetic mean, 3 networks', '7 perturbation + V', C['D ensemble of 3, alpha 1'])
row('C, power mean 0.5, 3 networks', '7 perturbation', C['C ensemble of 3, alpha 0.5']); row('C, arithmetic mean, 3 networks', '7 perturbation', C['C ensemble of 3, alpha 1'])
row('D, power mean 0.5, 1 network', '7 perturbation + V', C['D single network, alpha 0.5 (seed 1000)']); row('B, density score, 1 network', 'structureless noise only', C['B density-only, 1 network'])
A = R['family_A']
print(f"| A, pilot autoencoder of the package, 3 seeds | none | {', '.join('%.2f' % A[f'A-pilot_ae-{s}']['J'] for s in (1001, 1002, 1003))} | | | same |")
for k, n in (('A-pilot_ae_wide-1001', 'A, wide autoencoder of the package'), ('A-example_ae-1001', 'A, ADC2021 example autoencoder'), ('A-st-0', 'scalar pT sum, untrained')): print(f"| {n} | none | {A[k]['J']:.2f} | | | same |")
print('\nsingle seeds', R['candidates_single_seeds_J_LOGO']); print('rotated split', json.dumps(R.get('rotated_split_D_alpha_0.5')))
print('\n### efficiency per family at 1e-5\n'); print('| family | ' + ' | '.join(FAM) + ' |\n|---|' + '---|' * 7)
S = R['final']
for k in (1, 2, 3): print(f"| seed {k}, all classes | " + ' | '.join(pct(S[f'seed{k}_open']['evaluation']['tpr_percent_at_1e-5'][x]) for x in FAM) + ' |')
for k in (1, 2, 3): print(f"| seed {k}, without the classes of the group | " + ' | '.join(pct(S[f'seed{k}_open']['evaluation']['logo_tpr_percent_at_1e-5'][x]) for x in FAM) + ' |')
for k in (1, 2, 3): print(f"| budget10k, seed {k} | " + ' | '.join(pct(S[f'seed{k}_budget10k']['evaluation']['tpr_percent_at_1e-5'][x]) for x in FAM) + ' |')
print('| pilot autoencoder | ' + ' | '.join(pct(A['A-pilot_ae-1001']['tpr_percent'][x]) for x in FAM) + ' |')
print('\n### held-out categories\n'); print('| category | events in HO | this method at 1e-5 [%] | structureless class only | pilot autoencoder | this method at 1e-4 | pilot at 1e-4 | method, earlier generators v3 / v4, 1e-5 |\n|---|---|---|---|---|---|---|---|')
H = R['heldout_categories']; nm = {'EMU': 'EMU: isolated e and mu', '3L': '3L: at least 3 isolated leptons', '6J': '6J: at least 6 jets', 'COLL': 'COLL: two leptons within dR 0.2', 'Z': 'Z: isolated pair, 81-101 GeV', 'HMET': 'HMET: MET > 100 GeV', 'HLEP': 'HLEP: lepton pT > 100 GeV', 'HHT': 'HHT: jet pT sum > 300 GeV'}
for c in nm:
    if 'v5' not in H.get(c, {}): continue
    h = H[c]['v5']; g = lambda k, fp='1e-05': f'{f(h[k][fp][0])} ± {f(h[k][fp][1])}'
    print(f"| {nm[c]} | {h['events_in_HO']} | **{g('D a=0.5')}** | {g('structureless class only')} | {g('pilot AE')} | {f(h['D a=0.5']['1e-04'][0])} | {f(h['pilot AE']['1e-04'][0])} | " + ' / '.join(f(H[c][v]['D a=0.5']['1e-05'][0]) if v in H[c] else '-' for v in ('v3', 'v4')) + ' |')
print('\n### final models\n'); print('| | seed 1 (submitted) | seed 2 | seed 3 |\n|---|---|---|---|')
E = [S[f'seed{k}_open']['evaluation'] for k in (1, 2, 3)]; B = [S[f'seed{k}_budget10k']['evaluation'] for k in (1, 2, 3)]
L = lambda n, v: print(f'| {n} | ' + ' | '.join(v) + ' |')
L('J_LOGO (1e-5)', [f"{e['J_LOGO']:.2f} ± {e['J_LOGO_sigma']:.2f}" for e in E]); L('J, all classes', [f"{e['J_all']:.2f}" for e in E]); L('J, all classes, budget10k model', [f"{e['J_all']:.2f}" for e in B])
L('unedited SM events above threshold / background rate at 1e-5, 1e-4, 1e-3', [' / '.join(f"{e['closure_I_over_background_rate'][x]:.2f}" for x in ('1e-05', '1e-04', '1e-03')) for e in E])
L('stress E (all pT x 3) / N (hard extra jet), % at 1e-5', [f"{e['stress_and_closure_tpr_percent_at_1e-5']['E']:.2g} / {e['stress_and_closure_tpr_percent_at_1e-5']['N']:.2g}" for e in E])
L('threshold at 1e-5 on HO', [f"{e['threshold_1e-5']:.3f}" for e in E])
L('largest ONNX - PyTorch difference', [f"{S[f'seed{k}_open']['onnx_check']['max_abs_diff_onnx_torch']:.1e}" for k in (1, 2, 3)]); L('stored numbers open / budget10k', [f"{S[f'seed{k}_open']['onnx_check']['stored_numbers']:,} / {S[f'seed{k}_budget10k']['onnx_check']['stored_numbers']:,}" for k in (1, 2, 3)])
L('wall time, both tracks [min]; peak RSS [GB]', [f"{S[f'seed{k}_budget10k']['resources']['total_wall_s'] / 60:.0f}; {S[f'seed{k}_budget10k']['resources']['peak_rss_gb']}" for k in (1, 2, 3)])
print('\nseed spread (relative SD of the efficiency at 1e-5 over seeds 1-3, %):', {x: round(100 * np.std([e['tpr_percent_at_1e-5'][x] for e in E], ddof=1) / np.mean([e['tpr_percent_at_1e-5'][x] for e in E]), 1) for x in FAM}, 'budget10k', {x: round(100 * np.std([e['tpr_percent_at_1e-5'][x] for e in B], ddof=1) / np.mean([e['tpr_percent_at_1e-5'][x] for e in B]), 1) for x in FAM})
print('rotation', [e['rotation_reflection_abs_change'] for e in E]); print('jitter 1e-4', [e['float_representation_jitter_1e-4_abs_change'] for e in E]); print('jitter 1 %', [e['jitter_top200_background'] for e in E])
