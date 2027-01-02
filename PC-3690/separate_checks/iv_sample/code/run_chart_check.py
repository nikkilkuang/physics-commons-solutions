"""usage: run_chart_check.py RCLEAN BOXDATA RESULT.jsonl JOBS [budget]"""
import sys, os, json, time
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
from pathlib import Path
RC, BD, RES, JOBS = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4])
BUDGET = int(sys.argv[5]) if len(sys.argv) > 5 else 40
CH = {}; TG = None
def init():
    global TG
    import iv2
    TG = iv2.Tangents(str(Path(__file__).resolve().parent.parent / 'data' / 'tangent_tables.pkl'))
def chart(inp, c):
    import iv_chart
    if inp not in CH:
        par = {z['chart']: z['parity'] for z in json.load(open(BD / 'pivot_charts/radius300_input_checks/parities.json'))['charts']}
        rp = inp[len('/workspace/'):] if inp.startswith('/workspace/') else inp
        CH[inp] = iv_chart.Chart(str(BD.parent.parent / rp), par[c])
    return CH[inp]
def work(s):
    import iv_chart
    t0 = time.time(); C = chart(s['input'], s['chart'])
    try: r = iv_chart.check_box(C, s['box'], TG, budget=BUDGET)
    except Exception:
        import traceback; r = dict(status='ERROR', err=traceback.format_exc()[-600:])
    return dict(chart=s['chart'], record=s['record'], index=s['index'], type=s['type'], depth=s['depth'], need=s['need'],
                centres_verified=len(C.centres), centres_rejected=C.rejected, mine=r, seconds=round(time.time() - t0, 2))
if __name__ == '__main__':
    S = json.loads((RC / 'reflection_sample.json').read_text())['samples']
    done = set()
    if RES.exists():
        for l in RES.read_text().split('\n'):
            if l.strip(): d = json.loads(l); done.add((d['record'], d['index']))
    S = [s for s in S if (s['record'], s['index']) not in done]
    print('jobs', len(S), flush=True)
    with Pool(JOBS, initializer=init) as pool, open(RES, 'a') as fo:
        for r in pool.imap_unordered(work, S):
            fo.write(json.dumps(r) + '\n'); fo.flush()
            print(r['chart'], r['type'], r['mine'].get('status'), r['mine'].get('closed'), r['mine'].get('top'), r.get('centres_verified'), r.get('centres_rejected'), r['mine'].get('err'), r['seconds'], flush=True)
