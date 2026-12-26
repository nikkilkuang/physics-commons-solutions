# Written by the drafting agent (Claude), not by the solver or the review agent.
# Summarizes the JSON lines printed by green_sweep.py / green_sweep2.py in the layout of the review's sweep summary:
# per regime and azimuth m the number of cases, the largest |K|*B and |K|/B, and the case with the largest |K|*B;
# then, per m, the overall maxima. Usage: python summarize_sweep.py file.jsonl [file2.jsonl ...]
import json, sys

rows = [json.loads(l) for f in sys.argv[1:] for l in open(f) if l.strip()]
err = [r for r in rows if 'err' in r]
ok = [r for r in rows if 'err' not in r]
print('cases %d errors %d' % (len(rows), len(err)))
for r in err:
    print('ERROR', r)
groups = {}
for r in ok:
    groups.setdefault((r['tag'], r['m']), []).append(r)
for (tag, m) in sorted(groups):
    g = groups[(tag, m)]
    w = max(g, key=lambda r: r['KB'])
    print('%-13s m=%4d n=%2d  max K*B=%7.3f  max K/B=%.3g  worst s=%d lev=%d alpha=%.12g  Wspread<=%.0e'
          % (tag, m, len(g), w['KB'], max(r['K_over_B'] for r in g), w['s'], w['lev'], w['alpha'],
             max(r['Wspread'] for r in g)))
for m in sorted({r['m'] for r in ok}):
    g = [r for r in ok if r['m'] == m]
    print('m=%d overall max K*B=%.3f max K/B=%.3g' % (m, max(r['KB'] for r in g), max(r['K_over_B'] for r in g)))
print('largest Wronskian spread over all cases %.0e' % max(r['Wspread'] for r in ok))
sys.exit(1 if err or not ok else 0)
