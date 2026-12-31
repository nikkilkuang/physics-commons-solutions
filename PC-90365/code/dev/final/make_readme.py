"""README.md from README.draft.md: tables from final/tables.py (generated from final/results.json), other numbers read from the reports."""
import json, os, re, subprocess
W = '/workspace'; R = json.load(open(W + '/final/results.json')); J = lambda p: json.load(open(W + '/final/' + p))
t = subprocess.run(['python', W + '/final/tables.py'], capture_output=True, text=True, check=True).stdout
sec = {k: v.strip() for k, v in re.findall(r'### ([^\n]+)\n\n(.*?)(?=\n\n|\Z)', t, flags=re.S)}
s = open(W + '/README.draft.md').read()
S = {k: R['final'][f'seed{k}_open']['evaluation'] for k in (1, 2, 3)}; rot = max(S[k]['rotation_reflection_abs_change']['max'] for k in S); jm = max(S[k]['float_representation_jitter_1e-4_abs_change']['median'] for k in S); j99 = max(S[k]['float_representation_jitter_1e-4_abs_change']['p99'] for k in S)
fr = R['rotated_split_D_alpha_0.5']; man = J('../manifest.json') if os.path.exists(W + '/manifest.json') else {}
rep, avx = J('reproducibility.json') if os.path.exists(W + '/final/reproducibility.json') else None, R.get('seed1_avx2')
fin = {k: J(f'eval/finite_seed{k}.json') for k in (1, 2, 3)}; nonf = sum(v['non_finite'] for f in fin.values() for v in f.values())
def sub(k, v):
    global s
    assert f'@@{k}@@' in s, k
    s = s.replace(f'@@{k}@@', v)
sub('COMMIT', R['final']['seed1_open']['commit'][:12]); sub('TABLE_SELECTION', sec['selection']); sub('TABLE_LOCO', sec['held-out categories']); sub('TABLE_FAMILY', sec['efficiency per family at 1e-5']); sub('TABLE_FINAL', sec['final models'])
sub('E', f"{min(S[k]['stress_and_closure_tpr_percent_at_1e-5']['E'] for k in S):.2f}"); sub('ROT', f'{rot:.0e}'); sub('JITM', f'{jm:.0e}'); sub('JIT99', f'{j99:.3f}')
sub('FRESH', f"{fr['1e-5']['J_LOGO']:.2f} ± {fr['1e-5']['J_LOGO_sigma']:.2f}, J with all classes {fr['1e-5']['J_all']:.2f}, at 1e-4 {fr['1e-4']['J_LOGO']:.2f}")
sub('NONFINITE', str(nonf))
if rep:
    r = rep['repeat_run_resources']; sub('REPEAT', f"{r['total_wall_s'] / 60:.0f} min, peak RSS {r['peak_rss_gb']} GB"); same = rep['open']['sha256_identical'] and rep['budget10k']['sha256_identical']
    sub('REPRO', 'the second training of seed 1 reproduced both files bit for bit' if same else f"the second training of seed 1 agrees within {max(rep[k]['max_abs_score_difference_300k_heldout_events'] for k in ('open', 'budget10k')):.1e} in the score")
if avx:
    o = avx['open']['ratio_of_efficiency']; b = avx['budget10k']['ratio_of_efficiency']
    sub('AVX', f"measured by retraining seed 1 with AVX2 instead of AVX-512 kernels: J_LOGO {avx['open']['J_LOGO'][1]:.2f} against {avx['open']['J_LOGO'][0]:.2f}; efficiencies at 1e-5 change by factors {min(o.values()):.2f} to {max(o.values()):.2f} (budget10k {min(b.values()):.2f} to {max(b.values()):.2f}); {avx['open']['common_top20']} of the 20 and {avx['open']['common_top200']} of the 200 highest held-out background events are the same")
L = [json.loads(l) for l in open(W + '/trials.jsonl')]; n = lambda st: sum(r.get('status') == st for r in L)
sub('TRIALS', f"{len(L) - n('aborted') - n('validation')} evaluated trials (trainings with seeds of 1000 and more, and untrained formulas), {n('validation')} validation trainings, {n('aborted')} aborted or superseded runs and 5 complete final trainings (seeds 1, 2, 3, the repeat and the AVX2 check)")
left = re.findall(r'@@[A-Z0-9_]+@@', s); open(W + '/README.md', 'w').write(s); print('README.md written', len(s), 'characters; open placeholders:', left)
