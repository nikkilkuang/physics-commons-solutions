"""Builds /workspace/README.md from the sections in drafts/readme and the result files. Every number in the text comes from a file.

  python build_readme.py [--interim] [--out FILE]      --interim: missing numbers become "(pending)"; without it a missing number is an error"""
import argparse, collections, contextlib, datetime as D, glob, io, json, os, re, runpy, subprocess, sys
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument('--interim', action='store_true'); ap.add_argument('--out', default='/workspace/README.md'); ap.add_argument('--sub', default='/workspace/submission')
ap.add_argument('--report', default='/workspace/runs/final_report.json'); ap.add_argument('--ablation', default='/workspace/runs/ablation'); ap.add_argument('--texts', default='/workspace/drafts/readme/texts.json'); a = ap.parse_args()
J, V = os.path.join, {}
load = lambda p: json.load(open(p)) if os.path.exists(p) else None
def table(*args):
    b = io.StringIO(); old = sys.argv; sys.argv = ['make_tables.py', *args]
    try:
        with contextlib.redirect_stdout(b): runpy.run_path('/workspace/code/make_tables.py')
    finally: sys.argv = old
    return b.getvalue().strip()

R = load(J(a.sub, 'validation', 'all_metrics.json'))
if R:
    V['table_results'] = table('results', J(a.sub, 'validation', 'all_metrics.json')); V['table_reference'] = table('reference', J(a.sub, 'validation', 'all_metrics.json'))
    seeds = [int(k.split()[-1]) for k in R if k.startswith('submission')]; refs = [int(k.split()[-1]) for k in R if k.startswith('reference')]
    e, r = ([R[f'{g} seed {s}']['eps'] for s in x] for g, x in (('submission', seeds), ('reference', refs)))
    V.update(eps_list=', '.join(f'{x:.5f} (seed {s})' for x, s in zip(e, seeds)), eps_mean=f'{np.mean(e):.5f}', eps_sd=f'{np.std(e, ddof=1):.5f}', n_seeds=str(len(e)), n_ref=str(len(r)))
    for name, fixed, there in (('final_seeds', [1, 2, 3, 1301, 1302, 1303], seeds), ('all_reference_seeds', list(range(1, 8)), refs)):          # the seeds that were fixed on 2026-12-28 at 22:05
        rest = [s for s in fixed if s not in there]; assert set(there) <= set(fixed) and (a.interim or not rest), f'{name}: {rest} missing'
        V[name] = ', '.join(map(str, fixed)) + (f" (not finished yet: {', '.join(map(str, rest))})" if rest else '')
    V['expected_test'] = f'{np.mean(e) * 0.43044 / 0.43190:.4f}'          # test over validation for the three published networks of TFlaT
    if r: V.update(gain_interim=f'{100 * (np.mean(e) / np.mean(r) - 1):+.1f}%', gain_over_median=f'{100 * (np.mean(e) / np.median(r) - 1):+.1f}%', ref_median=f'{np.median(r):.5f}')
    if len(e) > 1 and len(r) > 2:          # the task's check of a retrained reference seed, simulated with the scatter found here
        import verification_sim; spread = [np.std(x, ddof=1) / np.mean(x) for x in (e, r)]; V.update({f'refused_{n_}': f'{100 * verification_sim.refused(len(e), n_, *spread)[1]:.0f}' for n_ in (3, 7)})
    V['gain_over_published'] = f'{100 * (np.mean(e) / 0.43190 - 1):+.1f}%'
    if r: V.update(ref_list=', '.join(f'{x:.5f}' for x in r), ref_mean=f'{np.mean(r):.5f}', ref_sd=f'{np.std(r, ddof=1):.5f}' if len(r) > 1 else '–', reference_seeds=', '.join(map(str, refs)))
    if all('eps_without_k' in R[f'submission seed {s}'] for s in seeds): V.update(eps_without_k=f"{np.mean([R[f'submission seed {s}']['eps_without_k'] for s in seeds]):.5f}", c_without_k=f"{np.mean([R[f'submission seed {s}']['C_without_k'] for s in seeds]):.4f}")
    if r: V['c_tflat'] = f"{np.mean([R[f'reference seed {s}']['C'] for s in refs]):.4f}"
    K_ = [R[f'submission seed {s}']['k'] for s in seeds]; V.update(k_low=f'{min(K_):.3f}', k_high=f'{max(K_):.3f}')
    V['k_mean'] = f"{np.mean([R[f'submission seed {s}']['k'] for s in seeds]):.2f}"; first = R[f'submission seed {seeds[0]}']; H = [R[f'submission seed {s}']['seconds'] / 3600 for s in seeds]
    ev_s = {s: R[f'submission seed {s}']['events'] for s in seeds}; usual = min(ev_s.values())
    V.update(events_submission=f"{usual:,}" + ''.join(f"; seed {s}: {x:,} (with up to one pass lost in the machine failure)" for s, x in ev_s.items() if x != usual), parameters=f"{first['parameters']:,}", hours_per_seed=f'{np.mean(H):.1f}')
    first_summary = load(J(a.sub, 'networks', f'seed{seeds[0]}', 'summary.json'))
    if first_summary: V['peak_memory'] = f"{first_summary['peak_gpu_memory_gb']:.0f}"
    if r and os.path.exists('/workspace/cache/val/strata.npz'):          # which events carry the result, and what L4 would need
        share = [float((np.load('/workspace/cache/val/strata.npz')['content'] == i).mean()) for i in range(3)]; names = ('lepton', 'kaon', 'other')
        A, B = ([np.mean([R[f'{g} seed {s}']['eps_' + x] for s in ss]) for x in names] for g, ss in (('submission', seeds), ('reference', refs))); target = 1.3 * np.mean(r)
        V['table_classes'] = '| Events | share | ε, this method | ε, TFlaT | gain | part of the total ε |\n|---|---|---|---|---|---|\n' + '\n'.join(f'| {n} | {100 * w:.0f}% | {x:.3f} | {z:.3f} | {100 * (x / z - 1):+.0f}% | {w * x:.3f} |' for n, w, x, z in zip(('lepton-like', 'kaon-like', 'other (neither)'), share, A, B))
        V.update(eps_l4=f'{target:.3f}', eps_other=f'{A[2]:.2f}', eps_other_needed=f'{A[2] + (target - np.mean(e)) / share[2]:.2f}', eps_lepton=f'{A[0]:.2f}')
    n = next((k for k in R if k.startswith('without the 160')), None)
    if n: V.update(eps_no_id=f"{R[n]['eps']:.5f}", no_id_seed=n.split()[-1], no_id_gain=f"{100 * (R[n]['eps'] / 0.4319 - 1):+.1f}%")
    N_ = load('/workspace/runs/tflat_no_id/result.json')
    if n and N_: V.update(eps_no_id_tflat=f"{N_['eps_validation']:.5f}", no_id_seed_tflat=str(N_['seed']), no_id_gain_matched=f"{100 * (R[n]['eps'] / N_['eps_validation'] - 1):+.1f}%")
    ev = [load(J(a.sub, 'reference', 'networks', f'seed{s}', 'summary.json')) for s in refs]
    if all(ev) and ev: V.update(events_reference=' / '.join(f"{x['events']:,}" for x in ev), reference_events_min=f"{min(x['events'] for x in ev) / 1e6:.0f}", reference_hours_1=f"{R[f'reference seed {refs[0]}']['seconds'] / 3600:.1f}", reference_hours=' / '.join(f"{R[f'reference seed {s}']['seconds'] / 3600:.1f}" for s in refs))
P = load(a.report)
if P:
    V['eps_events_error'] = f"{P['S1.eps.err']:.4f}"          # finite number of events
    V.update(table_conditions=table('conditions', a.report), gain=f"{100 * P['G']:+.2f}%", gain_data=f"{100 * P['G']:.0f}%", gain_error=f"{100 * (1 - (1 + P['G']) ** -.5):.1f}", gain_lower=f"{100 * P['G.lower']:+.2f}%",
             l3_sentence='this is ' + ('fulfilled' if P['L3.pass'] and P['conditions.pass'] else 'NOT fulfilled') + f" (d = {P['L3.d']:.4f} against the required {P['L3.t'] * P['L3.sigma']:.4f}; conditions: {'all passed' if P['conditions.pass'] else 'NOT all passed'}).")
if glob.glob(J(a.ablation, '*', 'summary.json')):
    V['table_ablation'] = table('ablation', a.ablation); p = load(J(a.ablation, 'plain', 'summary.json'))
    q_ = load(J(a.ablation, 'recipe_only', 'summary.json')); full_ = [x['validation']['eps'] for x in (load(J(a.ablation, n, 'summary.json')) for n in ('full', 'full_again')) if x]
    if full_:          # numbers for the text on the ablation: eps of every variant and its distance to the full method
        pairs_ = collections.defaultdict(list)          # one or two seeds of every variant; their mean counts
        for f_ in glob.glob(J(a.ablation, '*', 'summary.json')): pairs_[os.path.basename(os.path.dirname(f_)).removesuffix('_again')].append(load(f_)['validation']['eps'])
        for n_, x_ in pairs_.items(): V.update({f'eps_{n_}': f'{np.mean(x_):.4f}', f'loss_{n_}': f'{np.mean(full_) - np.mean(x_):.4f}'})
        if 'relative_xy' in pairs_:          # positions only relative to the leading track, on top of 'no vertex fits'
            down = {n_: np.mean(full_) - np.mean(x_) for n_, x_ in pairs_.items() if n_ not in ('full', 'old_recipe', 'recipe_only', 'plain', 'plain_large')}; assert .003 < down['relative_xy'] - down['no_vertex'] < .02 and sorted(down, key=down.get)[-2:] == ['relative_xy', 'no_pairs'], 'the sentence on the absolute impact parameters is not true'
            V['absolute_text'] = f"- **The absolute impact parameters bring {down['relative_xy'] - down['no_vertex']:.4f}.** If they are taken away together with the vertex fits, so that each track has only its distance from the leading track, as the file gives it, ε falls by another {down['relative_xy'] - down['no_vertex']:.4f} to {np.mean(pairs_['relative_xy']):.4f}. All vertex information together is therefore worth {down['relative_xy']:.4f}, the largest part after the description of pairs. It is computed from columns that TFlaT gets as well."
        gaps_ = [abs(x_[0] - x_[1]) for x_ in pairs_.values() if len(x_) == 2]; small_ = {n_: np.mean(full_) - np.mean(pairs_[n_]) for n_ in ('adamw', 'raw_id', 'no_three_body', 'no_candidates') if n_ in pairs_}
        if len(gaps_) == 1: V['noise_sentence'] = f'The two runs of the full method differ by {gaps_[0]:.4f}, so these gains are small, but probably real.'
        elif gaps_:          # error of the difference of two means of two seeds each = scatter of one run
            sd_ = np.sqrt(np.mean(np.square(gaps_)) / 2); done_ = {n_: x_ / sd_ for n_, x_ in small_.items() if len(pairs_[n_]) == 2}; assert min(done_.values()) > 2.5 and .001 < min(small_.values()) and max(small_.values()) < .0035, ('small gains', small_, sd_)
            V['noise_sentence'] = f"Runs that differ only in the seed scatter by {sd_:.4f} (from {len(gaps_)} pairs). " + (f'All four variants were trained twice, and the gains are {min(done_.values()):.0f} to {max(done_.values()):.0f} times the error of the difference: small, but real.' if len(done_) == 4 else 'So these gains are small, but probably real.')
        two_ = sorted(n_ for n_, x_ in pairs_.items() if len(x_) == 2 and n_ != 'full'); word_ = {1: 'one', 2: 'two', 3: 'three', 4: 'four'}
        V['ablation_seeds'] = 'The full method was trained with two seeds, every variant with one.' if not two_ else f"The full method and {word_[len(two_)]} variant{'s' if len(two_) > 1 else ''} with small effects were trained with two seeds, the others with one."
        if r and 'eps_old_recipe' in V: V['gain_old_recipe'] = f"{100 * (load(J(a.ablation, 'old_recipe', 'summary.json'))['validation']['eps'] / np.mean(r) - 1):+.1f}%"
        if len(full_) == 2: V['noise_full'] = f'{abs(full_[0] - full_[1]):.4f}'
    if p and q_ and full_:
        p, q_, m = p['validation']['eps'], q_['validation']['eps'], float(np.mean(full_)); share = (q_ - p) / (m - p)
        V['recipe_sentence'] = ('No. ' if share < .5 else 'Partly. ' if share < .8 else 'To a large part. ') + f"The recipe (optimiser and schedule) is a part of the method, so the ablation tests it alone, with 16 passes for every run: a plain transformer over the same particles reaches ε = {p:.4f} without the recipe and {q_:.4f} with it, the full method {m:.4f}. The recipe brings {100 * share:.0f}% of this difference; the rest comes from what the network is told about the event and how it is built."
        o_ = load(J(a.ablation, 'old_recipe', 'summary.json'))
        if o_ and r:
            o_ = o_['validation']['eps']; assert .1 < o_ / np.mean(r) - 1 < m / np.mean(r) - 1, 'the sentence on the method without the recipe is not true'
            V['recipe_sentence'] += f" The other way round, the full method without the recipe (AdamW and a cosine decay) reaches {o_:.4f}, still {100 * (o_ / np.mean(r) - 1):.1f}% above the matched reference."
        z_ = load(J(a.ablation, 'full', 'summary.json'))
        if z_ and r and all(ev):
            few, least = z_['training_events_processed'], min(x['events'] for x in ev); more = m / np.mean(r) - 1; assert more > .1 and few < .5 * least, 'the sentence on the short training is not true'
            V['recipe_sentence'] += f" Nor is it more training: with 16 passes ({few / 1e6:.0f} million training events, {100 * few / least:.0f}% of the shortest reference training) the full method is already {100 * more:.1f}% above the matched reference; the 64 passes of the final networks raise ε only by another {np.mean(e) - m:.4f}."
X_ = load('/workspace/runs/larger/seed1422/summary.json'); V['larger_bullet'] = ''          # one run of a larger network, as many passes as in the ablation
if X_ and full_ and len(full_) == 2:
    big, usual_ = X_['validation']['eps'], load(J(a.ablation, 'full', 'summary.json')); more = big - np.mean(full_); assert abs(more) < .006, 'the sentence on the larger network is not true'
    V['larger_bullet'] = f"- **A larger network.** With {X_['parameters'] / 1e6:.1f} instead of {usual_['parameters'] / 1e6:.1f} million parameters (256 instead of 192 numbers per token, 8 instead of 6 layers, pair states of 128 instead of 96 numbers) and the same 16 passes, ε is {big:.4f} instead of {np.mean(full_):.4f} (one seed; seed-to-seed noise as in the ablation), for {X_['wall_seconds'] / usual_['wall_seconds']:.1f} times the training time. " + ('So size alone gives little.' if more < .003 else 'So size helps, but in small steps.')
L = load(J(a.sub, 'validation', 'learning.json'))
if L and 'eps_10x' in L:
    part = {'sixteenth': '1/16', 'eighth': '1/8', 'quarter': '1/4', 'half': '1/2', 'all': 'all'}; cols = sorted({int(p_) for r_ in L['runs'].values() for p_ in r_}); cell = lambda r_, p_: '–' if str(p_) not in r_ else f"**{r_[str(p_)]:.4f}**" if r_[str(p_)] == max(r_.values()) else f"{r_[str(p_)]:.4f}"
    low, high = (h_(x_[1] for x_ in L['other_fits_2x_10x_limit'] + [[L['eps_2x'], L['eps_10x'], L['limit']]]) for h_ in (min, max)); half, whole = L['runs']['half'], L['runs']['all']
    eighth = L['runs']['eighth']
    assert half['64'] < half['16'] - .005 and eighth['16'] < eighth['8'] - .005 and whole['64'] > whole['16'] and high < L['l4'] and min(L['doublings']) > 0 and L['events'][1] == 1228800 and L['eps'][1] > np.mean(r) + .005, 'a sentence on the learning curve is not true'
    V['learning_curve'] = (f"The method was also trained with a part of the training events, from scratch, one seed each (ε on the validation file; bold: the best number of passes). The row with all events is the mean of the two runs of the ablation (16 passes) and of the {len(e)} final networks (64 passes). The learning rate falls in the last 20% of the steps in the runs with up to 16 passes, in the last 12.5% with 32 and in the last 6% with 64:\n\n"
        f"  | Training events | {' | '.join(f'{p_} passes' for p_ in cols)} |\n  |---|{'---|' * len(cols)}\n" + ''.join(f"  | {part[k_]} ({n_ / 1e6:.1f} million) | {' | '.join(cell(L['runs'][k_], p_) for p_ in cols)} |\n" for k_, n_ in zip(L['runs'], L['events'])) +
        f"\n  The fewer the events, the sooner the network memorises them: with half of them 64 passes are far too many, with an eighth of them already 16. With all events 64 passes are still better than 16. With the best number of passes, each doubling of the data raises ε by {', '.join(f'{x_:.3f}' for x_ in L['doublings'])}. "
        f"A fit ε = A − B·N^−c through these points gives about {L['eps_2x']:.3f} for twice as many simulated events and {L['eps_10x']:.2f} for ten times as many ({low:.3f} to {high:.3f} if the smallest sample is left out or the last point is moved by 0.001). So more simulated data would help this method, but even ten times as many events would not bring +30%. The method also needs less data than TFlaT: with an eighth of the training events it reaches {L['eps'][1]:.3f}, more than TFlaT with all of them ({np.mean(r):.3f}).\n\n  ![Learning curve: ε against the number of training events](figures/learning.png)\n")
    t_ = L['times_for_l4']; assert L['limit'] > L['l4'] and 100 < t_ < 1e5, 'the sentence on unlimited data is not true'; limits = [x_[2] for x_ in L['other_fits_2x_10x_limit']]
    V.update(learning_limit=f"{L['limit']:.2f}", learning_limit_range=f'{min(limits):.2f} to {max(limits):.2f}', learning_10x=f"{L['eps_10x']:.2f}", learning_factor='hundreds of' if t_ < 1000 else 'thousands of' if t_ < 1e4 else 'tens of thousands of')
A_ = load(J(a.sub, 'validation', 'averages.json'))
if A_ and R and r: V['tflat_scale_change'] = f"{A_['tflat']['eps']['1'] - np.mean(r):+.4f}"
if A_ and 'limit' in A_['method'] and 'limit' in A_.get('tflat', {}):
    m, t = (A_[k] for k in ('method', 'tflat')); V.update(avg_n=str(len(m['eps'])), avg_method=f"{m['eps'][str(len(m['eps']))]:.4f}", avg_method_limit=f"{m['limit']:.3f}", avg_tflat_n=str(len(t['eps'])), avg_tflat=f"{t['eps'][str(len(t['eps']))]:.4f}", avg_tflat_limit=f"{t['limit']:.3f}")
G = load(J(a.sub, 'validation', 'groups.json'))
if G:
    V['table_groups'] = '| Validation events | share | ε, this method | ε, TFlaT | gain |\n|---|---|---|---|---|\n' + '\n'.join(f'| {n} | {100 * w:.0f}% | {s:.4f} | {r:.4f} | {g:+.1f} ± {ge:.1f}% |' for n, w, s, e, r, g, ge in G); assert G[0][0] == 'all events'; V['gain_events_error'] = f'{G[0][6]:.1f}'; G = G[1:]; lo, hi = min(G, key=lambda g: g[5]), max(G, key=lambda g: g[5]); pix = [g for g in G if 'pixel' in g[0]]; assert len(pix) == 2 and abs(pix[0][5] - pix[1][5]) < 1.2, 'the sentence on the pixel detector is not true'
    noun = {'4 to 6': '4 to 6 clusters', '7 or more': '7 or more clusters', 'one': 'one K_S candidate', 'two or more': 'two or more K_S candidates', '±1': 'total charge ±1', '±2 or more': 'total charge ±2 or more'}
    c3 = [g[5] for g in G if g[0] in ('up to 3 clusters', '4 to 6', '7 or more')]; assert c3 == sorted(c3), 'the gain does not grow with the number of clusters'
    six = {'lepton-like events': 'lepton', 'kaon-like events': 'kaon', 'events that are neither lepton-like nor kaon-like': 'other', 'events with 1 to 3 tracks': 'tracks1-3', 'events with 4 to 6 tracks': 'tracks4-6', 'events with 7 or more tracks': 'tracks7+'}
    g6 = {n: 100 * (np.mean([R[f'submission seed {s}']['eps_' + x] for s in seeds]) / np.mean([R[f'reference seed {s}']['eps_' + x] for s in refs]) - 1) for n, x in six.items()}; l6, h6 = min(g6, key=g6.get), max(g6, key=g6.get)
    V['group_text'] = f"Among the six classes of the task the gain is smallest for {l6} ({g6[l6]:.1f}%) and largest for {h6} ({g6[h6]:.1f}%). In the groups of the table below, which the task does not ask for, it lies between {lo[5]:.1f}% ({noun.get(lo[0], lo[0])}) and {hi[5]:.1f}% ({noun.get(hi[0], hi[0])}) and grows with the number of clusters. It is about the same with and without data of the pixel detector ({pix[0][5]:.1f}% and {pix[1][5]:.1f}%), although the method uses impact parameters."
T = load(J(a.sub, 'validation', 'votes.json'))
if T:
    v = {k: np.array(x) for k, x in T.items()}; cross = [float(np.interp(0, x[i - 1:i + 1, 3], x[i - 1:i + 1, 0])) for x in (v['electrons'], v['muons']) for i in range(1, len(x)) if x[i, 0] > 0.6 and x[i - 1, 3] < 0 <= x[i, 3]]
    top = max(v['electrons'][:, 3].max(), v['muons'][:, 3].max()); V.update(vote_top=f'{top:.1f}', vote_odds=f'{np.exp(top):.0f}', vote_cross=f'{np.mean(cross):.1f}', vote_slow=f"{v['pions'][0, 3]:+.1f}".replace('-', '−'), vote_kaon=f"{v['kaons'][0, 3]:.1f} to {v['kaons'][-1, 3]:.1f}")
B_ = load(J(a.sub, 'validation', 'robust.json'))
if B_:
    what = {'unchanged': 'none', 'momentum': 'track momenta: extra error of 0.3% (resolution about 20% worse)', 'impact': 'impact parameters: resolution 20% worse', 'calibration': 'identification: all log-likelihood ratios 20% smaller (another calibration)', 'swapped': 'identification: 3% of the tracks have the values of another track with similar momentum and direction', 'photons': 'cluster energies: extra error of 2%', 'lost': '2% of the tracks and 5% of the clusters lost', 'all': 'all of these together'}
    r_ = B_['rows']; V['robust_seed'] = str(B_['seed']); same = 'submission seed ' + V['robust_seed']; V['robust_all'] = f"{100 * (R[same]['eps'] / R['reference seed 1']['eps'] - 1):+.1f}%" if R else '(pending)'; V['robust_events'] = f"{r_['unchanged']['events']:,}"
    V['table_robust'] = '| Change | ε, this method | ε, TFlaT | gain |\n|---|---|---|---|\n' + '\n'.join(f"| {what[k]} | {x['method']:.4f}" + (f" ({x['method_change']:+.1f}%)" if k != 'unchanged' else '') + f" | {x['reference']:.4f}" + (f" ({x['reference_change']:+.1f}%)" if k != 'unchanged' else '') + f" | {x['gain']:+.1f}% |" for k, x in r_.items())
M = load(J(a.sub, 'validation', 'mass_peaks.json'))
if M:
    z = M['D+']; i = int(np.argmax(z['n'])); V.update({f'dplus_{k}': f'{z[k][i]:.3f}' for k in ('truth', 'error', 'method', 'tflat')}); V['dplus_bin'] = f"{z['mass'][i] - .005:.3f}–{z['mass'][i] + .005:.3f} GeV"
    V.update({f'{n}_rms_{k}': f"{M[m][f'rms_{k}']:.1f}" for n, m in (('d0', 'D0'), ('dplus', 'D+')) for k in ('method', 'tflat')})
p = J(a.sub, 'validation', 'artefact_tests.txt')
if os.path.exists(p):
    t = open(p).read(); n = t.count('== '); worst = lambda x: f'{max(map(float, re.findall(x + r" ([0-9.e+-]+)", t))):.0e}'  # noqa: E731
    assert t.count('all checks passed') == n, 'an artefact test failed'
    zero = lambda x: all(float(v) == 0 for v in re.findall(x + r' ([0-9.e+-]+)', t))  # noqa: E731
    assert zero(r'flipped x\)\|') and zero('index columns: largest change of qr'), 'not exactly zero'
    V['tests_sentence'] = f'''all checks passed for all {n} networks (2,000 validation events each). The output for an event is the same alone and in a large batch (largest change of qr {worst("smallest padding: largest change of qr")}, rounding) or with the events in another order ({worst("events in another order:")}), and it does not depend on the order of the clusters ({worst("clusters in another order: largest change of qr")}).
Without the label and index columns, qr changes by exactly 0. With the ten charge columns flipped, qr changes its sign exactly. In the additional training task a hidden identification cannot be read off the other inputs; hidden charges can partly be worked out (section 1).'''
C = load(J(a.sub, 'cost.json')) or (load(J(a.sub, 'manifest.json')) or {}).get('cost')
if C: V.update(parameters_used=f"{C['parameters_used_for_inference']:,}", parameters_fixed=f"{C['parameters_non_trainable']:,}", model_size=f"{C['model_size_bytes'] / 1e6:.1f}", torch_version=C['library_versions']['torch'], python_version=C['library_versions']['python'], batch_size=C['batch_size'].replace('events of equal width together, 60000', '60,000'), macs_ratio_full=f"{C['macs_full_event'] / 73.6e6:.0f}",
              macs_mean=f"{C['macs_mean_padding_skipped'] / 1e6:,.0f} million", macs_full=f"{C['macs_full_event'] / 1e6:,.0f} million", latency=f"median {C['latency_median_ms']:.1f} ms, 99% of the events below {C['latency_p99_ms']:.1f} ms (mean of 5 runs of 10,000 events; standard deviation between the runs {C['latency_spread_ms'][0]:.1f} and {C['latency_spread_ms'][1]:.1f} ms)",
              throughput=f"{C['throughput_events_per_s']:,} ± {C['throughput_spread']:,}", macs_ratio=f"{C['macs_mean_padding_skipped'] / 23.6e6:.0f}")
F_ = load('/workspace/runs/fingerprint/seed1.json')
if F_:          # noise of half the detector resolution on the momenta and impact points
    x, y_ = F_['rows'][0], F_['rows'][-1]; assert x['noise'] == 0 and y_['noise'] == .5 and y_['gap'] > .9 * x['gap'], 'the sentence on fingerprints is not true'
    V['fingerprint_text'] = f"hardly: noise of half the detector resolution on the momenta and impact points lowers ε by {x['training'] - y_['training']:.4f} on training events and by {x['validation'] - y_['validation']:.4f} on validation events; the gap between the two shrinks only from {x['gap']:.4f} to {y_['gap']:.4f} (final network of seed 1, {F_['events']['training']:,} training events)"
again = [(float(m_[1]), float(m_[2])) for f_ in glob.glob('/workspace/runs/logs/assemble*.log') for m_ in re.finditer(r'written at the end of the training: rms (\S+) largest (\S+)', open(f_, errors='replace').read())] + [(.00025, .0052)]          # every repeated prediction of TFlaT; the last one from a rehearsal (log.md, 2026-12-29 11:22)
again += [(float(m_[1]), float(m_[2])) for m_ in re.finditer(r'reference_seed\d+\.parquet: rms (\S+), largest (\S+)', open('/workspace/runs/logs/rehearsal_final.log').read())] if os.path.exists('/workspace/runs/logs/rehearsal_final.log') else []          # those made by run_on_test.sh in the rehearsal
V['tflat_repeat'] = f'rms up to {max(x_[0] for x_ in again):.4f}, largest change {max(x_[1] for x_ in again):.3f}'
K_ = load('/workspace/runs/cpu_check/result.json')
if K_: V.update(cpu_max=f"{K_['largest']:.3f}", cpu_rms=f"{K_['rms']:.5f}", cpu_network=f"network of seed {K_['seed']}", cand_text=K_['cand_text'])
V['head_commit'] = subprocess.run(['git', '-C', '/workspace/final', 'rev-parse', '--short=7', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
b = io.StringIO()
with contextlib.redirect_stdout(b): runpy.run_path('/workspace/code/gpu_hours.py')
V['gpu_hours'] = b.getvalue().strip()
records = [json.loads(l) for l in open('/workspace/trials.jsonl') if l.strip()]
early = [r for r in records if r.get('program') != 'final' and not r['name'].startswith(('reference', 's_', 'diag', 'evaluation', 'tflat')) and 'start without a result' not in str(r.get('note'))]          # all trial trainings; without speed tests (s_), diagnoses, later evaluations and starts that gave nothing
stopped = [r for r in early if str(r.get('note')).startswith('stopped') or 'aborted' in r]
late = [r['name'] for r in early if r['time'] > '2026-12-28T21:32']; kinds = [sum(r['name'].startswith(p_) for r in records) for p_ in ('s_', 'diag')] + [sum('start without a result' in str(r.get('note')) for r in records)]
assert len(late) == 3 and kinds == [6, 9, 13] and f'Trials: {len(early)} trial trainings, {len(early) - len(stopped)} of them finished and {len(stopped)} stopped early' in open('/workspace/statement_draft.md').read(), ('numbers of trials in the text', late, kinds, len(early), len(stopped))
V.update(n_trials=str(len(records)), n_choice=str(len(early)), n_stopped=str(len(stopped)), n_finished=str(len(early) - len(stopped)))
import time; V.update(now=time.strftime('%Y-%m-%d, %H:%M', time.gmtime()))
V.update(load(a.texts) or {})          # sentences written by hand: status, level, ablation_text, tests_sentence, no_id_sentence, extra_seeds ...

out, missing = [], []
for f in sorted(glob.glob('/workspace/drafts/readme/[0-9]*.md')) + ['/workspace/drafts/inputs.md']:
    def put(m):
        if m[1] in V: return str(V[m[1]])
        missing.append(m[1]); return '(pending)'
    s = open(f).read().strip()
    while re.search(r'\{([a-z_0-9]+)\}', s): s = re.sub(r'\{([a-z_0-9]+)\}', put, s)
    out.append(s)
print('missing:', sorted(set(missing)))
if missing and not a.interim: sys.exit('README not written: numbers are missing')
text = '\n\n'.join(out) + '\n'; code_ = text.split('```'); code_[::2] = [re.sub(r'(?<=[ (|])-(?=\d)', '−', x_) for x_ in code_[::2]]          # a real minus sign in front of numbers, not in commands
open(a.out, 'w').write('```'.join(code_)); print('written', a.out)
