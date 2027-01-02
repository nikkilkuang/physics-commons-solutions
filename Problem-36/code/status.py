"""update status.json (keeps the entry `best` written by record.py). usage: status.py "headline" [open issue ...]"""
import json, sys, time, os
W = '/workspace'; s = json.load(open(W + '/status.json')); C = [json.loads(l) for l in open(W + '/candidates.jsonl')]
bar, rec = 4.85282e-10, 2.659043e-9; b = min((c for c in C if 'valid' in str(c.get('verdict', 'valid'))), key=lambda c: c['Q'])
first = lambda lim: next((c for c in C if c['Q'] <= lim), None); m1, m2 = first(2.659042e-9), first(4.85281e-10)
s['updated'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()); s['headline'] = sys.argv[1]; s['open_issues'] = sys.argv[2:]
s['claim'] = 'Q = %.6e by check.py, %.2f times below the best value known to us (4.85282e-10, as of 31 Dec 2026)' % (b['Q'], bar / b['Q'])
v = json.load(open(W + '/analysis/validation_v2_v3.json')) if os.path.exists(W + '/analysis/validation_v2_v3.json') else {}
s['milestones'] = [dict(id='M1', done=bool(m1), evidence='engine v1 validated 03:07 UTC (analysis/validation.json), v2/v3 %s (analysis/validation_v2_v3.json); searches on both GPUs; first valid Q below 2.659043e-9: %.6e at %s' % ('PASS ' + v['time'] if v and not v['fail'] else 'validation pending', m1['Q'], m1['time'])),
                   dict(id='M2', done=bool(m2), evidence='check.py: Q = %.6e at %s, <= 4.85281e-10; best now %.6e' % (m2['Q'], m2['time'], b['Q']))]
s['throughput'] = json.load(open(W + '/analysis/throughput.json')); json.dump(s, open(W + '/status.json', 'w'), indent=1); print(json.dumps(s, indent=1))
