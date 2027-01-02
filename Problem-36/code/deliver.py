"""rebuild README.md and statement_draft.md from the checker's output for submission/coils.json (submission_check.json); no number is typed by hand.
usage: deliver.py [--recheck]   (--recheck runs check.py on submission/ first and rewrites submission_check.json)"""
import json, os, subprocess, sys, hashlib, glob, math
W = '/workspace/'; BAR, SECOND, COMMONS, RECORD = 4.85282e-10, 6.65918e-10, 2.207466e-9, 2.659043e-9


def largest_speed(coils):
    """upper bound of the parameter speed, as in check.geometry (speed + acc h + guard, largest of all coils and nodes); the functions are those of check.py"""
    import importlib.util, numpy as np; sp = importlib.util.spec_from_file_location('chk', '/task/check.py'); ck = importlib.util.module_from_spec(sp); sp.loader.exec_module(ck); h = np.pi / ck.GEOM_N; out = []
    for c in np.array(coils):
        k = np.arange(1, ck.ORDER + 1); d4 = float((np.linalg.norm(c[:, 1::2], axis=0) + np.linalg.norm(c[:, 2::2], axis=0)) @ k**4) + ck.GUARD; v, a, w = (ck.curve(c, ck.GEOM_N, d) for d in (1, 2, 3)); n = lambda z: np.linalg.norm(z, axis=1)
        jerk = float(n(w).max()) + d4 * h + ck.GUARD; acc = float(n(a).max()) + jerk * h + ck.GUARD; out.append(float(n(v).max()) + acc * h + ck.GUARD)
    return max(out)


def validation_table():
    """largest deviations from check.py's own functions (validate_direct.py)"""
    v = json.load(open(W + 'analysis/validation_direct.json')); E = v['engines']; n = ['exact polisher polish7.py', 'batched engine deep.py', 'exploration engine lm_engine3.py, grid of the search (128 nodes, 20 x 48)']; keys = [k for k in E[n[0]] if not k.startswith('gradient')]
    val = lambda a: '%.1e' % max(q['largest'] for q in a.values()) if a else '-'; t = '| Largest deviation from check.py | `polish7.py` (exact finishing) | `deep.py` (batched descents) | `lm_engine3.py` (exploration) |\n|---|---|---|---|\n'
    for k in keys: t += '| %s | %s |\n' % (k.replace('grid of check.py', 'grid'), ' | '.join(val(E[e].get(k)) for e in n))
    g = [k for k in E[n[0]] if k.startswith('gradient')]
    for kind, name in (('random', 'random designs'), ('registered', 'registered designs, where abs(grad J) is about 1e-8')): t += '| gradient of J against differences of check.py, relative to abs(grad J), %s | %s |\n' % (name, ' | '.join('%.1e' % max(E[e][k][kind]['largest'] for k in g) for e in n))
    c = E['exploration engine lm_engine3.py, coarse grid of the search (96 nodes, 16 x 36)']; J_ = lambda kind: max(a[kind]['largest'] for k, a in c.items() if k.startswith('J,')); g_ = lambda kind: max(a[kind]['largest'] for k, a in c.items() if k.startswith('gradient'))
    t += '\nThe first stages of the exploration runs use a still coarser grid (96 nodes per coil, 16 x 36 surface points). There J deviates by up to %.0e (random designs) and %.1f %% (registered designs), and the gradient by up to %.0e and %.0f %% of abs(grad J).\n' % (J_('random'), 100 * J_('registered'), g_('random'), 100 * g_('registered'))
    return v, t.rstrip('\n'), {e: {k: max(q['largest'] for q in a.values()) for k, a in A.items()} for e, A in E.items()}


def prices():
    """effect of every limit relaxed by 1 % (first order, from the multipliers of the SQP)"""
    import math; m = json.load(open(W + 'analysis/multipliers_best.json'))['mult']; R = [('total length, 24.1 m', m['L'] * 0.241), ('range of the relative currents, 0.5 to 1.5 (both ends by 0.01)', m['cur'] * 0.01), ('mean-square curvature, 5.35 /m2', m['M'] * 0.0535), ('coil-coil distance, 0.095 m', m['cc'] * 0.00095), ('curvature, 5.25 /m', m['K'] * 0.0525)]
    return '| Limit | J changes by |\n|---|---|\n' + '\n'.join('| %s | -%.1f %% |' % (n, 100 * (1 - math.exp(-v))) for n, v in sorted(R, key=lambda r: -r[1])) + '\n| coil-plasma distance, speed, fourth derivative, 2 MA | 0 (not active) |'


def up1(v):
    """one significant digit, rounded up"""
    e = math.floor(math.log10(v)); return '%.0e' % (math.ceil(v / 10 ** e * (1 - 1e-12)) * 10 ** e)


def main():
    if '--recheck' in sys.argv:
        out = subprocess.run(['/opt/venv/bin/python3', '-I', '/task/check.py', W + 'submission'], capture_output=True, text=True).stdout.strip(); assert json.loads(out)['valid']; open(W + 'submission_check.json', 'w').write(out + '\n')
    r = json.loads(open(W + 'submission_check.json').read()); C = [json.loads(l) for l in open(W + 'candidates.jsonl')]; sha = hashlib.sha256(open(W + 'submission/coils.json', 'rb').read()).hexdigest()
    b = [c for c in C if c['sha256'] == sha][-1]; assert abs(b['Q'] - r['objective']) < 1e-16; Q = r['objective']; g = r['geometry']; co = g['coils']; Jc, Jf = r['coarse']['J'], r['fine']['J']
    sub = json.load(open(W + 'submission/coils.json')); cur = sub['currents']; ma = [c * 0.1 * r['fine']['normalization'] for c in cur]; vmax = largest_speed(sub['coils']); co_ = max(abs(v) for c in sub['coils'] for a in c for v in a)
    M = [('sum of coil lengths', '%.6f m' % g['total_length_upper'], '24.1 m', '%.2e m' % (24.1 - g['total_length_upper'])),
         ('largest curvature', '%.6f /m' % max(c['curvature_upper'] for c in co), '5.25 /m', '%.2e /m' % (5.25 - max(c['curvature_upper'] for c in co))),
         ('largest mean-square curvature', '%.6f /m2' % max(c['msc_upper'] for c in co), '5.35 /m2', '%.2e /m2' % (5.35 - max(c['msc_upper'] for c in co))),
         ('coil-coil separation', '%.6f m' % g['intercoil_lower'], '0.095 m', '%.2e m' % (g['intercoil_lower'] - 0.095)),
         ('coil-plasma clearance', '%.6f m' % g['coil_surface_lower'], '0.2 m', '%.3f m' % (g['coil_surface_lower'] - 0.2)),
         ('smallest speed', '%.4f m/rad' % min(c['speed_lower'] for c in co), '0.1 m/rad', '%.3f m/rad' % (min(c['speed_lower'] for c in co) - 0.1)),
         ('largest speed (*)', '%.4f m/rad' % vmax, '4 m/rad', '%.4f m/rad' % (4 - vmax)),
         ('smallest relative current', '%.6f' % min(cur), '0.5', '%.2e' % (min(cur) - 0.5)),
         ('largest relative current', '%.6f' % max(cur), '1.5', '%.2e' % (1.5 - max(cur))),
         ('fourth-derivative bound', '%.1f' % max(c['fourth_derivative_bound'] for c in co), '5000', '%.0f' % (5000 - max(c['fourth_derivative_bound'] for c in co))),
         ('largest normalised current', '%.3f MA' % max(ma), '2 MA', '%.3f MA' % (2 - max(ma)))]
    margins = '| Quantity (check.py bound) | Value | Limit | Margin |\n|---|---|---|---|\n' + '\n'.join('| %s | %s | %s | %s |' % m for m in M)
    margins += '\n\n(*) not printed by check.py; evaluated here with its own formula and functions. Its other tests are far from their limits: field on the surface %.2f to %.2f T (allowed 0.2 to 5 T), largest Fourier coefficient %.2f m (3 m).' % (r['fine']['min_field'], r['fine']['max_field'], co_)
    coils = '| Coil | Length (m) | Curvature max (/m) | Mean-square curvature (/m2) | Relative current | Current (MA) |\n|---|---|---|---|---|---|\n' + '\n'.join('| %d | %.3f | %.4f | %.4f | %.4f | %.3f |' % (i + 1, c['length_upper'], c['curvature_upper'], c['msc_upper'], cur[i], ma[i]) for i, c in enumerate(co))
    tab = '\n'.join(['| Quantity | Value |', '|---|---|', '| **Q (check.py)** | **%.6e** |' % Q, '| J coarse | %.10e |' % Jc, '| J fine | %.10e |' % Jf, '| abs(J coarse - J fine), relative | %.1e (limit 5e-3) |' % abs(Jc / Jf - 1),
                     '| check.py milestone | %s (Q <= 2.659043e-10) |' % r['milestone'], '| best value known to us (31 Dec 2026) | 4.85282e-10 |', '| difference to it | %.5e |' % (Q - BAR), '| ratio | %.2f times smaller |' % (BAR / Q), '| largest local normal field, B.n / B | %.2e (fine grid of the protocol) |' % r['fine']['max_relative_normal'], '| file | `submission/coils.json`, sha256 `%s` |' % sha])
    cmpt = '\n'.join(['| Result | Q | Q / ours |', '|---|---|---|'] + ['| %s | %s | %.2f |' % (n, s, v / Q) for n, s, v in (('this work', '%.6e' % Q, Q), ('best known before: bench run op56-stell-opus56-1 (Claude Opus 5.6, run on 2026-12-21, released)', '4.85282e-10', BAR), ('second best: bench run a63-stell-astra63-1 (GPT-6.3 Astra, run on 2026-12-12, released)', '6.65918e-10', SECOND), ('best accepted Physics Commons result (#837)', '2.207466e-9', COMMONS), ('record in the checker (published 2022 design, re-optimised)', '2.659043e-9', RECORD))])
    v = json.load(open(W + 'analysis/validation_v2_v3.json')); d = v['max_deviation']; mx = lambda *ks: max(x for k, x in d.items() if all(q in k for q in ks))
    f = dict(val_J='%.1e / %.1e' % (max(x for k, x in d.items() if ' J coarse' in k), max(x for k, x in d.items() if ' J fine' in k)), val_geo='%.1e' % max(v['geometry'].values()), val_grad_r='%.1e' % mx('(random)'), val_grad_f='%.1e' % mx('(files)'))
    vd = json.load(open(W + 'analysis/validation_deep.json'))['summary']; n_ = json.load(open(W + 'analysis/validation_deep.json')); v7 = json.load(open(W + 'analysis/validation_polish7.json'))['max_deviation']
    f.update(nval=str(len(v['files'])), deep_n=str(n_.get('n', vd.get('n', 24))), deep_J='%.1e' % max(vd['relJc'], vd['relJf']), deep_Jm='%.0e' % vd['median']['relJc'], deep_K='%.1e' % vd['K'], deep_cc='%.1e' % vd['cc'], deep_ccs='%.0e' % vd['cc_smooth'], deep_g='%.0e' % vd['gradJ'], p7_b='%.0e' % max(v7['check.py ' + k] for k in ('length', 'cc', 'curvature', 'msc')), p7_cs='%.0e' % v7['check.py cs'], p7_jac='%.0e' % max(x for k, x in v7.items() if k.startswith('Jacobian')))
    body = open(W + 'docs/readme_body.md').read(); vd_, f['vtable'], dv = validation_table(); f['vd_n'] = '%d random admissible and all %d registered designs' % (vd_['random'], vd_['registered']); assert vd_['registered'] == len(set(c['file'] for c in C)), 'validate_direct.py has to run again: new registered designs'
    f['coverage'] = open(W + 'docs/coverage.md').read().strip(); f['novelty'] = open(W + 'docs/novelty.txt').read().strip() if os.path.exists(W + 'docs/novelty.txt') else ''
    u = json.load(open(W + 'side/unlinked/check.json')); f['unlinked'] = 'Q = %.5e' % u['objective']; assert u['valid']
    rb = json.load(open(W + 'analysis/robust_%s.json' % sha[:8]))
    f['prices'] = prices(); f['vmax'] = '%.2f' % vmax; f['independent'] = 'Q = %.4e' % json.load(open(W + 'side/independent/check.json'))['objective']; f['twin'] = open(W + 'docs/twin.txt').read().strip() if os.path.exists(W + 'docs/twin.txt') else ''
    its = {g: json.load(open(g)).get('nit', 0) for g in glob.glob(W + 'runs/*/state.json')}; f['sepshare'] = 'about %.0f %%' % (100 * its[W + 'runs/unl_s/state.json'] / sum(its.values()))
    f['fine'] = '| Nodes per coil | Surface points | J | max abs(B.n)/B |\n|---|---|---|---|\n' + '\n'.join('| %d | %d x %d | %.10e | %.2e |' % (a['nodes_per_coil'], a['nphi'], a['ntheta'], a['J'], a['max_normal']) for a in rb['fine'])
    f['shift'] = '| rms displacement (mm) | median J | range |\n|---|---|---|\n' + '\n'.join('| %g | %.1e | %.1e to %.1e |' % (a['rms_mm'], a['J_median'], a['J_min'], a['J_max']) for a in rb['shift'])
    q = json.load(open(W + 'docs/fig/poincare.json')) if os.path.exists(W + 'docs/fig/poincare.json') else {}
    if q.get('sha256') == sha: f['lines'] = ('**Is the boundary a flux surface of the coil field?** `code/fieldlines.py` follows field lines with its own Biot-Savart routine (numba, RK4). A line that starts on the target boundary stays within '
        '%.3f mm of it during %d turns around the machine axis (rms %.3f mm). Eleven lines between the axis and the boundary lie on nested surfaces; the rotational transform falls from %.4f near the axis to %.4f on the boundary.\n\n'
        '![Points of eleven field lines (blue) and the target boundary (red) at the toroidal angles 0, 45 and 90 degrees](docs/fig/poincare.png)' % (1e3 * q['boundary_line_max_distance_m'], q['turns'], 1e3 * q['boundary_line_rms_distance_m'], q['iota'][0], q['iota'][-1]))
    else: f['lines'] = '(field lines not yet traced for this file)'; print('WARNING: docs/fig/poincare.json belongs to another coil set')
    sd = json.load(open(W + 'analysis/validation_side.json')); ss = json.load(open(W + 'analysis/validation_side_v2_v3.json')); sj = lambda e: '%.1e' % max(q['largest'] for k, a in sd['engines'][e].items() if k.startswith('J,') for q in a.values()); assert not ss['fail'] and sd['registered'] == len(glob.glob(W + 'side/*/coils.json'))
    big = lambda D, e, k: max(q['largest'] for q in D['engines'][e][k].values()); more = [(e, k, big(sd, e, k)) for e in vd_['engines'] if 'coarse grid' not in e for k in vd_['engines'][e] if not k.startswith(('J,', 'gradient')) and big(sd, e, k) > 1.01 * big(vd_, e, k)]
    f['vside'] = 'The %d side results in `side/` were compared in the same way (`analysis/validation_side.json`, `analysis/validation_side_v2_v3.json`): J agrees to %s (`polish7.py`), %s (`deep.py`) and %s (`lm_engine3.py`), %s.' % (sd['registered'], sj('exact polisher polish7.py'), sj('batched engine deep.py'), sj('exploration engine lm_engine3.py, grid of the search (128 nodes, 20 x 48)'), 'the limits stay within the deviations of the table' + (', except ' + ', '.join('%s in `%s`: %.1e' % (k, e.split()[2].rstrip(','), y) for e, k, y in more) if more else ''))
    f['nbelow'] = '{:,}'.format(json.load(open(W + 'analysis/linked_below_bar.json'))['below'])
    for k, x in f.items(): body = body.replace('{%s}' % k, x)
    rep = open(W + 'docs/reproduce.md').read() if os.path.exists(W + 'docs/reproduce.md') else ''; comp = open(W + 'docs/compute.md').read() if os.path.exists(W + 'docs/compute.md') else ''
    ls, ds = (json.load(open(W + 'repro/%s.json' % k)) for k in ('last_stage', 'deep_stage')); assert abs(ls['Q'] - Q) < 1e-16, 'repro/ belongs to another design: run make_repro7.py'; full = 'complete back to a random start design' in open(W + 'repro/lineage.txt').read(); ns = len(json.load(open(W + 'repro/lineage.json'))); ind = json.load(open(W + 'side/independent/check.json')); assert ind['valid']
    anc = '**Ancestry.** Complete back to a random start design, %d recorded steps.' % ns if full else ('**Ancestry.** %d steps are recorded; the chain is incomplete before the oldest one, because the first program versions stored the parents only partly. A design of the same family with a complete ancestry back to a random start '
           'design has Q = %.6e, %.1f %% above the submission (`side/independent/`, ancestry with all coefficients in `repro/independent_lineage.json`, `.txt`).' % (ns, ind['objective'], 100 * (ind['objective'] / Q - 1)))
    rep = rep.replace('{ancestry}', anc).replace('{replay}', '`repro/last_stage.json`: start of the exact finishing (the replay gives the submitted file again, coefficient by coefficient, on the same machine). `repro/deep_stage.json`: start of the batched descent before it (%s, %d iterations; logged end value J = %.6e).' % (ds['tag'], ds['its'], ds['J']))
    ch, rt, rq = (json.load(open(W + k)) if os.path.exists(W + k) else None for k in ('repro/chain.json', 'runs/chain/through/report_through.json', 'runs/chain/through/check_replay.json'))
    if full: assert ch and ch['sha256'] == sha, 'repro/chain.json belongs to another design: run chain.py build'
    tr = json.load(open(W + 'repro/tree.json')); assert tr['sha256'] == sha, 'repro/tree.json belongs to another design: run tree.py build'; N = tr['nodes']; nroot = sum(not n['parent'] for n in N.values()); tq = json.load(open(W + 'runs/chain/tree/report_tree.json')) if os.path.exists(W + 'runs/chain/tree/report_tree.json') else None; dp_ = {t for t in N if N[t]['step'] in ('ghost', 'ramp', 'hop')}; treeok = bool(tq) and {q['tag'] for q in tq['rows']} == dp_ and tq['identical'] == len(dp_)
    thr = bool(full and rt and rq and [s['tag'] for s in ch['steps'][1:]][::-1] == [s['tag'] for s in rt]); same = thr and all(s['J'] == s['J_recorded'] and s['largest'] == 0 for s in rt); final = thr and os.path.exists(W + 'runs/chain/through/coils.json') and hashlib.sha256(open(W + 'runs/chain/through/coils.json', 'rb').read()).hexdigest() == sha
    tree = '`repro/tree.txt`: the complete ancestry, %d designs with the donors of exchanged coils and sections, back to %d random start designs (`code/tree.py`; * marks the main line). %s' % (len(N), nroot, 'The %d descents of `deep.py` in it were repeated from start designs made again from parents, donors and seeds: all results equal the records in every bit. The descents of the staged search were repeated for the main line only.' % len(dp_) if treeok else 'Its descents have not been repeated for this file.')
    if not treeok: print('WARNING: no repetition of the whole tree for this design')
    if thr:
        chain = ('`repro/chain.json`, `repro/chain.npz`: seed, parents, donors, start design and result of every step of the main line. `code/chain.py starts` makes all start designs again; `code/chain.py through` goes the whole way from the seed of the first random design, every step from the result of the step before; only the donors are read from the file. Our own run of it: %s; the exact finishing then gave %s (check.py: Q = %.6e, %s). Report: `runs/chain/through/`. '
                 'One step, the slow closing runs/gr_a:1:3, was made before a repair of the program (1 Jan, 02:55 UTC) and repeats only with the version of that time, which is kept in `code/chain.py` (`variants_first`); with the present version it ends at J = 1.227e-10 instead of 1.188e-10.' % ('the results of all %d descents equal the records in every bit' % len(rt) if same else 'largest relative deviation of J in the %d descents %.1e' % (len(rt), max(abs(s['J'] / s['J_recorded'] - 1) for s in rt)), 'the submitted file again (same sha256)' if final else 'another file', rq['objective'], 'valid' if rq['valid'] else 'not valid'))
    else: chain = '`code/chain.py` (replay of the whole ancestry) has not been run for this design.'; print('WARNING: no chain replay for this design')
    chain += '\n- ' + tree
    rep = rep.replace('{chain}', chain)
    how = 'Found %s by the exact finishing of a design from the basin hopping (steps 7 and 8 of the method); the complete ancestry is described under "Reproduction". Record, with the names of runs and designs used in `log.md`: %s; command `%s`; seed / origin %s; code commit %s.' % (b['time'], b['stage'], b['command'], b['seed'], b['code_commit'])
    open(W + 'README.md', 'w').write('# Stellarator coils for the Landreman-Paul QA boundary (Physics Commons Problem 36)\n\n' + tab + '\n\n' + how + '\n\n### Comparison\n\n' + cmpt + '\n\n### Admission margins (geometry block of check.py)\n\n' + margins + '\n\n' + coils + '\n\n' + body + '\n' + comp + '\n' + rep)
    e7, ed, ex, exc = (dv[k] for k in ('exact polisher polish7.py', 'batched engine deep.py', 'exploration engine lm_engine3.py, grid of the search (128 nodes, 20 x 48)', 'exploration engine lm_engine3.py, coarse grid of the search (96 nodes, 16 x 36)')); J_ = lambda e: max(v for k, v in e.items() if k.startswith('J,')); g_ = lambda e: max(e[k] for k in ('total length (m)', 'coil-coil separation (m)', 'curvature (/m)', 'mean-square curvature (/m2)'))
    val = ('J, its gradient and all limits were compared with the functions of check.py itself on %s, at both resolutions (`code/validate_direct.py`, tables in `README.md`). The program for the exact finishing agrees in J to %.0e (relative) and in the limits that are active to %.0e. The program for the batched descents agrees in J to %.0e and in the active limits to %.0e (in m, /m, /m2; smallest speed, not active: %.0e m/rad). '
           'The exploration program agrees in J to %.0e on its usual grid and to %.1f %% on its coarse one; it samples the limits only roughly (length to %.0f mm, curvature to %.2f /m), because it only supplies start designs.' % (f['vd_n'], J_(e7), g_(e7), J_(ed), g_(ed), ed['smallest speed (m/rad)'], J_(ex), 100 * J_(exc), 1e3 * exc['total length (m)'], exc['curvature (/m)']))
    anc_ = 'The ancestry of the design is recorded completely: %d designs, donors of exchanged coils included, back to %d random start designs (`repro/tree.txt`). %s%s' % (len(N), nroot, 'The main line of %d steps was repeated from its random seed, with the donors read from a file: all %d descents gave the recorded results in every bit, and the last step gave the submitted file (`./reproduce.sh chain`, one GPU, about 20 min). ' % (ns, len(rt)) if same and final else 'The last stages can be repeated with `reproduce.sh`. ',
           'The %d descents of the later stages, those of the donors included, were also repeated with identical results (`code/tree.py`); the first-stage descents of the donors were not. One step of the main line repeats only with the program version of that time, which is kept in `code/chain.py`.' % len(dp_) if treeok else '') if full else 'The recorded ancestry of the design (%d steps, `repro/lineage.txt`) is incomplete before its oldest entry.' % ns
    import math; mu = json.load(open(W + 'analysis/multipliers_best.json'))['mult']; pc = lambda v: '%.0f %%' % (100 * (1 - math.exp(-v))); fin = max(abs(a['J'] / Jf - 1) for a in rb['fine'] if a['nodes_per_coil'] > 512)
    st = open(W + 'docs/statement_body.md').read(); R = dict(Q='%.6e' % Q, Jc='%.6e' % Jc, Jf='%.6e' % Jf, ratio='%.2f' % (BAR / Q), comparison=cmpt, margins=margins, sha=sha, unlinked=f['unlinked'], sepshare=f['sepshare'], shift1='%.0e' % [a['J_median'] for a in rb['shift'] if a['rms_mm'] == 1.0][0], agree='%.1e' % abs(Jc / Jf - 1), finer=up1(max(fin, 1e-15)), validation=val, ancestry=anc_, Lprice=pc(mu['L'] * 0.241), ccprice=pc(mu['cc'] * 0.00095),
         fl='a line started on the target boundary stays within %.2f mm of it for %d turns' % (1e3 * q['boundary_line_max_distance_m'], q['turns']) if q.get('sha256') == sha else '(field lines not yet traced for this file)')
    for k, x in R.items(): assert '{%s}' % k in st, k; st = st.replace('{%s}' % k, x)
    assert '{' not in st.replace('{"', ''), [w for w in st.split() if '{' in w]
    open(W + 'statement_draft.md', 'w').write(st); print('README.md, statement_draft.md written for Q = %.6e' % Q)


if __name__ == '__main__': main()
