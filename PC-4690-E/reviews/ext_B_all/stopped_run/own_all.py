"""Runs the referee's own certificate (own_cert.py, own_strip.py; unchanged copies from ../ext_B) for ALL strips of the partition of [0,1] in
../../solution/data_extension/strips.json.  Only the end points in c, the mode and a_0 are taken from that file; mesh, centres, cutoffs and all bounds are those of the referee's program.
usage: own_all.py OUT.jsonl PROCESSES     (continues an interrupted run)"""
import sys, json, time, io, os, contextlib, multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
def job(a):
    i, mode, c0, c1, a0 = a
    import own_strip
    t = time.time(); buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf): ok = own_strip.run(mode, c0, c1, a0, verbose=True)
    except BaseException as e: ok = False; buf.write('EXCEPTION ' + repr(e)[:300])
    L = [l for l in buf.getvalue().splitlines() if l.strip()]
    return dict(i=i, mode=mode, c=[c0, c1], a0=a0, ok=bool(ok), last=L[-1] if L else '', before=L[-2] if len(L) > 1 else '', failed=[l.strip() for l in L if 'failed:' in l][-4:], seconds=round(time.time() - t))
if __name__ == '__main__':
    S = json.load(open(HERE + '/../../solution/data_extension/strips.json')); S = S['strips'] if isinstance(S, dict) else S
    J = [(i, s['mode'], s['c'][0], s['c'][1], s['a0']) for i, s in enumerate(S)]
    done = {json.loads(l)['i'] for l in open(sys.argv[1])} if os.path.exists(sys.argv[1]) else set()
    J = sorted([j for j in J if j[0] not in done], key=lambda j: j[2] if j[2] < .28 else 1 + j[2])      # small c takes longest: first
    t = time.time()
    with open(sys.argv[1], 'a') as f, mp.get_context('spawn').Pool(int(sys.argv[2]), maxtasksperchild=1) as p:
        for n, r in enumerate(p.imap_unordered(job, J), 1):
            f.write(json.dumps(r) + '\n'); f.flush(); print(n, len(J), r['i'], r['c'], r['ok'], r['seconds'], 's | total', round(time.time() - t), 's |', r['last'][:200], flush=True)
    R = [json.loads(l) for l in open(sys.argv[1])]; R.sort(key=lambda r: r['i'])
    assert [r['i'] for r in R] == list(range(len(S))) and all(r['c'] == s['c'] and r['mode'] == s['mode'] and r['a0'] == s['a0'] for r, s in zip(R, S))
    assert R[0]['c'][0] == 0. and R[-1]['c'][1] == 1. and all(a['c'][1] == b['c'][0] for a, b in zip(R, R[1:]))
    bad = [r['i'] for r in R if not (r['ok'] and ': VERIFIED,' in r['last'] and r['last'].startswith('OWN CERTIFICATE ') and '(part)' not in r['last'])]
    print('ALL STRIPS VERIFIED BY THE SECOND PROGRAM' if not bad else 'NOT VERIFIED: %s' % bad, len(R), 'strips,', sum(r['seconds'] for r in R), 's of CPU time')
