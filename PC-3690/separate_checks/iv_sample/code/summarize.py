"""Merge results into per-box TSV tables and print the summary numbers used in REPORT.md."""
import json, collections, math, sys
from pathlib import Path
B = Path(__file__).resolve().parent.parent
def load(fn): return [json.loads(l) for l in open(B / fn) if l.strip()]
def rec_index(rows):
    d = collections.defaultdict(list)
    for r in rows: d[(r['forest'], r['record'], r['ordinal'])].append(r)
    return d
fix = {(r['forest'], r['record'], r['ordinal'], r['c']): r for r in load('out/recorded_recheck4.jsonl')}
def rec_rows(fn):
    out = []
    for r in load(fn):
        k = (r['forest'], r['record'], r['ordinal'], r.get('c'))
        out.append(fix.get(k, r))
    return out
nonid = {('Wilson', 'continuation/parts/24/2487d637e91d6991f47b3b5f736c1fc214221e66c91fca0f523611cb05be5b3b/part_0000008.json')}
def table(checkfile, recfile, samplefile, out_tsv, override=None):
    C = {(r['forest'], r['record'], r['ordinal']): r for r in load(checkfile)}
    for k in C: C[k]['mine'].setdefault('pass', 1)
    if override and (B / override).exists():
        for r in load(override):            # pass 2: INCONCLUSIVE boxes rerun after the zero-weight-plane fix
            k = (r['forest'], r['record'], r['ordinal'])
            if k in C and C[k]['mine'].get('status') != 'PASS':
                r['mine']['pass'] = 2; C[k] = r
    R = rec_index([r for r in rec_rows(recfile) if (r['forest'], r['record']) not in nonid])
    S = json.load(open(B / samplefile))
    lines = ['forest\trecord\tordinal\twhy\tcode\tlevel\ttheir_min_margin\tarb_margin_their_ineq\tn_S_lines\trecorded_check\tmy_status\tmy_pass\tmy_subboxes\tmy_top_energy_lower_F_minus_vplus\tmy_closures']
    stats = collections.Counter(); fails = []
    for f, v in S['forests'].items():
        for s in v['samples']:
            k = (f, s['record'], s['local'])
            if (f, s['record']) in nonid: stats[(f, 'excluded_nonidentical')] += 1; continue
            c = C.get(k); rr = R.get(k, [])
            sl = [x for x in rr if 'arb_margin_lower' in x]
            rst = 'NO_S_LINE' if not sl else ('PASS' if all(x['status'] == 'PASS' for x in sl) else 'FAIL')
            if any(x['status'] == 'FAIL' for x in rr): fails.append(('recorded', k, rr))
            ms = c['mine'] if c else {}
            st = ms.get('status', 'NOT_RUN')
            if st == 'FAIL' or st == 'ERROR': fails.append(('mine', k, ms))
            top = ms.get('top', {})
            el = min([top[x] for x in ('energy_rig_o0', 'energy_rig_o1') if x in top] or [float('nan')])
            th = c['their'] if c else {}
            lines.append('\t'.join(map(str, [f, s['record'], s['local'], s.get('why', 'uniform'), th.get('code'), th.get('level'),
                          th.get('min_margin'), min([x['arb_margin_lower'] for x in sl]) if sl else '', len(sl), rst, st, ms.get('pass'),
                          ms.get('subboxes'), '%.6g' % el, json.dumps(ms.get('closed', {}), sort_keys=True)])))
            stats[(f, 'mine', st)] += 1; stats[(f, 'recorded', rst)] += 1
            stats[(f, 'code%s' % th.get('code'), st)] += 1
            if s.get('why'): stats[(f, s['why'], st)] += 1
    (B / out_tsv).write_text('\n'.join(lines) + '\n')
    allS = [x for v in R.values() for x in v if 'arb_margin_lower' in x]
    return stats, fails, allS
for name, args in (('UNIFORM', ('out/check_uniform.jsonl', 'out/recorded_uniform.jsonl', 'data/sample_uniform.json', 'out/per_box_uniform.tsv', 'out/check_uniform_pass3.jsonl')),
                   ('TARGETED', ('out/check_targeted.jsonl', 'out/recorded_targeted.jsonl', 'data/sample_targeted.json', 'out/per_box_targeted.tsv', 'out/check_targeted_pass3.jsonl'))):
    st, fails, allS = table(*args)
    print('==', name)
    for k in sorted(st, key=str): print('  ', k, st[k])
    print('  S lines', len(allS), 'all PASS', all(x['status'] == 'PASS' for x in allS),
          'min arb margin %.3e' % min(x['arb_margin_lower'] for x in allS),
          'min their %.3e' % min(x['their_margin'] for x in allS),
          'guard slack [%.2e, %.2e]' % (min(x['guard_slack'] for x in allS), max(x['guard_slack'] for x in allS)),
          'psd', dict(collections.Counter(tuple(x['psd']) for x in allS)), 'has_aff', sum(x['has_aff'] for x in allS))
    print('  fails', len(fails))
    for f in fails: print('   ', f)
ch = load('out/check_charts_final.jsonl')
print('== CHARTS', len(ch), collections.Counter(r['mine']['status'] for r in ch), collections.Counter(r['type'] for r in ch))
fa = load('out/falsify_uniform.jsonl') + load('out/falsify_targeted.jsonl')
print('== FALSIFY boxes', len(fa), 'points', sum(r[t]['npts'] for r in fa for t in ('prebox', 'failsub')), 'accepted', sum(r[t]['nvalid'] for r in fa for t in ('prebox', 'failsub')))
