"""Runs the referee's own certificate (own_cert.py, own_strip.py, own.py) for ALL strips of the partition of [0,1] in ../../solution/data_extension/strips.json.
Only the end points in c, the mode and a_0 are taken from that file, and they are compared with the table (3.1); mesh, centres, cutoffs and all bounds are those of this program.
The programs are those of ../ext_B with the corrections recommended in ../review5_second_program.md (findings 1 to 7); this driver was written by the author of the text.
usage: own_all.py OUT.jsonl PROCESSES     (continues an interrupted run if the lines in OUT.jsonl were written by exactly these programs)"""
import sys, json, time, io, os, contextlib, hashlib, multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = [(0.0, 0.28, 'omega', 3.6), (0.28, 0.34, 'omega', 3.8), (0.34, 0.4, 'alpha', 3.8), (0.4, 0.7, 'alpha', 3.7), (0.7, 0.8, 'alpha', 4.0), (0.8, 0.9, 'alpha', 4.4), (0.9, 1.0, 'alpha', 4.8)]      # (3.1)
def version():
    return hashlib.sha256(b''.join(open(os.path.join(HERE, f), 'rb').read() for f in ('own.py', 'own_cert.py', 'own_strip.py', 'own_all.py'))).hexdigest()
def job(a):
    i, mode, c0, c1, a0 = a; v = version()
    import own_strip
    t = time.time(); buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf): ok = own_strip.run(mode, c0, c1, a0, verbose=True)
    except BaseException as e: ok = False; buf.write('EXCEPTION ' + repr(e)[:300])
    L = [l for l in buf.getvalue().splitlines() if l.strip()]
    return dict(i=i, mode=mode, c=[c0, c1], a0=a0, ok=bool(ok), last=L[-1] if L else '', before=L[-2] if len(L) > 1 else '', failed=[l.strip() for l in L if 'failed:' in l][-4:], seconds=round(time.time() - t), version=v)
def check(b, what):
    if not b: sys.exit('NOT VERIFIED: ' + what)
def good(r):
    return r['ok'] is True and r['last'].startswith('OWN CERTIFICATE %s [%r, %r]: VERIFIED,' % (r['mode'], *r['c'])) and '(part)' not in r['last']
if __name__ == '__main__':
    check(__debug__, 'do not use python -O')
    S = json.load(open(HERE + '/../../solution/data_extension/strips.json')); S = S['strips'] if isinstance(S, dict) else S
    J = [(i, s['mode'], s['c'][0], s['c'][1], s['a0']) for i, s in enumerate(S)]
    check(J[0][2] == 0. and J[-1][3] == 1. and all(a[3] == b[2] for a, b in zip(J, J[1:])), 'the strips cover [0, 1]')
    check(all(a[2] < a[3] and any(u <= a[2] and a[3] <= v and a[1] == m and a[4] == a0 for u, v, m, a0 in TABLE) for a in J), 'the data of the strips are those of table (3.1)')
    V = version(); old = [json.loads(l) for l in open(sys.argv[1])] if os.path.exists(sys.argv[1]) else []
    check(all(r['version'] == V for r in old), 'the output file was written by other programs')
    done = {r['i'] for r in old}
    todo = sorted([j for j in J if j[0] not in done], key=lambda j: j[2] if j[2] < .28 else 1 + j[2])      # small c takes longest: first
    t = time.time()
    with open(sys.argv[1], 'a') as f, mp.get_context('spawn').Pool(int(sys.argv[2]), maxtasksperchild=1) as p:
        for n, r in enumerate(p.imap_unordered(job, todo), 1):
            f.write(json.dumps(r) + '\n'); f.flush(); print(n, len(todo), r['i'], r['c'], good(r), r['seconds'], 's | total', round(time.time() - t), 's |', r['last'][:200], flush=True)
    R = [json.loads(l) for l in open(sys.argv[1])]; R.sort(key=lambda r: r['i'])
    check([(r['i'], r['mode'], r['c'][0], r['c'][1], r['a0']) for r in R] == J, 'every strip of the list exactly once')
    check(all(r['version'] == V for r in R) and version() == V, 'the programs did not change')
    bad = [r['i'] for r in R if not good(r)]
    check(not bad, 'strips %s' % bad)
    print('ALL STRIPS VERIFIED BY THE SECOND PROGRAM', len(R), 'strips,', sum(r['seconds'] for r in R), 's of CPU time, programs', V[:16])
