"""Run the separately written checker on dumped terminal boxes.
usage: run_check.py CLEAN_OUT SAMPLE.json RESULT.jsonl JOBS [budget]"""
import sys, os, json, time, math
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(__file__))
from pathlib import Path
OUT, SAMPLE, RES, JOBS = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4])
BUDGET = int(sys.argv[5]) if len(sys.argv) > 5 else 64
DATA = OUT.parent / 'solution' / 'data' / 'pivot_charts'
def parse(forest, rec, want):
    f = (OUT / forest / rec).with_suffix('.iv')
    boxes = {}
    for line in f.read_text().split('\n'):
        t = line.split()
        if not t: continue
        if t[0] == 'B':
            o = int(t[1])
            if o in want:
                vals = [float.fromhex(x) for x in t[5:65]]
                boxes.setdefault(o, {}).update(level=int(t[2]), code=int(t[3]), need=int(t[4]), pre=vals[:30], post=vals[30:60], succ=[])
        elif t[0] == 'T':
            o = int(t[1])
            if o in want: boxes.setdefault(o, {})['T'] = t[1:]
        elif t[0] == 'S':
            o = int(t[1])
            if o in boxes: boxes[o].setdefault('succ', []).append((float(t[2]), float(t[3])))
    return boxes
CENT = None
TG = None
def init():
    global CENT
    global TG
    import iv2 as I
    c, aux, rej, kinds = I.load_centres(str(DATA / '14_0_0_least/input.txt'), str(DATA / 'aux_centers.bin'))
    CENT = c + aux
    I.centre_tensors(CENT)
    TG = I.Tangents(str(Path(__file__).resolve().parent.parent / 'data' / 'tangent_tables.pkl'))
def work(job):
    import importlib; I = importlib.import_module(os.environ.get('IV_CHECKER', 'iv3'))
    forest, rec, o, b = job
    t0 = time.time()
    lo, hi = b['pre'][:15], b['pre'][15:]
    try:
        kw = {'seed': o} if 'seed' in I.check_box.__code__.co_varnames else {}
        r = I.check_box(lo, hi, forest, CENT, TG, budget=BUDGET, **kw)
        r['checker'] = I.__name__
    except Exception as e:
        import traceback
        r = dict(status='ERROR', err=traceback.format_exc()[-600:])
    Tl = b.get('T', [])
    their = dict(code=b['code'], level=b['level'], need_in=b['need'], n_succ=len(b['succ']),
                 succ=b['succ'], min_margin=float(Tl[7]) if Tl else None, mind_centre=float(Tl[10]) if Tl else None)
    return dict(forest=forest, record=rec, ordinal=o, their=their, mine=r, seconds=round(time.time() - t0, 2))
if __name__ == '__main__':
    sample = json.loads(SAMPLE.read_text())
    finished = None
    if os.environ.get('IV_REPLAYLOG'):
        finished = set()
        for fn in os.environ['IV_REPLAYLOG'].split(':'):
            for line in open(fn):
                if line.startswith('{'):
                    d = json.loads(line)
                    if d['identical']: finished.add((d['forest'], d['record']))
    jobs = []
    for forest, v in sample['forests'].items():
        byrec = {}
        for s in v['samples']: byrec.setdefault(s['record'], set()).add(s['local'])
        for rec, want in byrec.items():
            if finished is not None and (forest, rec) not in finished: continue
            bx = parse(forest, rec, want)
            for o in sorted(want):
                assert o in bx and 'pre' in bx[o], (forest, rec, o)
                jobs.append((forest, rec, o, bx[o]))
    done = set()
    if RES.exists():
        for line in RES.read_text().split('\n'):
            if line.strip():
                d = json.loads(line); done.add((d['forest'], d['record'], d['ordinal']))
    jobs = [j for j in jobs if (j[0], j[1], j[2]) not in done]
    import random; random.Random(20270102).shuffle(jobs)   # processing order only (sample already uniform)
    print('jobs', len(jobs), flush=True)
    with Pool(JOBS, initializer=init) as pool, open(RES, 'a') as fo:
        for r in pool.imap_unordered(work, jobs):
            fo.write(json.dumps(r) + '\n'); fo.flush()
            print(r['forest'], r['their']['code'], r['mine'].get('status'), r['mine'].get('closed'), r['mine'].get('top'), r['mine'].get('err'), r['seconds'], flush=True)
