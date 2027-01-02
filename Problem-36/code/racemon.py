"""status of a race7 run: racemon.py OUT"""
import sys, json, numpy as np, collections, time
R = [json.loads(l) for l in open(sys.argv[1] + '/rows.jsonl')]; print(time.strftime('%H:%M:%S', time.gmtime()), len(R), 'rows,', sum(1 for r in R if 'error' in r), 'errors; iterations', sum(r.get('its', 0) for r in R if r['rung'] == max(q['rung'] for q in R if q['id'] == r['id'])))
for k in range(8):
    S = sorted([r for r in R if r['rung'] == k and np.isfinite(r['score'])], key=lambda r: r['score'])
    if S: print('rung %d: %d done; ' % (k, len(S)), '  '.join('#%d %.4e%s g%.3f m%.0f' % (r['id'], r['J'], '/%.4e' % r['Je'] if 'Je' in r else '', r['gain'], r['moved']) for r in S[:int(sys.argv[2]) if len(sys.argv) > 2 else 6]))
