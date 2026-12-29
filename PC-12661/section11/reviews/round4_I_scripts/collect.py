import re, glob, csv
seen = {}; diffs = []; same = 0; badraw = []; mxf = (0, None); mnf = []; n140 = [0, 0]; n000 = [0, 0]
for f in ['/tmp/refI_round4/run/raw_all_0.txt', '/tmp/refI_round4/run/raw_all_1.txt', '/tmp/refI_round4/run/raw_all_140.txt']+glob.glob('/tmp/refI_round4/run/raw_all_280*.txt'):
    try: L = open(f)
    except OSError: continue
    for l in L:
        m = re.search(r'^(\d+) (\S+) p (\d+) raw \[(.*?)\] min\|D\| (\S+) excess nodes (\S+) fine (\S+) min nodes (\S+) fine (\S+) saved-row: (.*?) \d+s$', l)
        if not m: print('unparsed', l[:100]); continue
        s = int(m[1]); seen[s] = 1; raw = [int(x) for x in m[4].split(',')]
        if any(raw): badraw.append((s, raw))
        if m[10].startswith('same'): same += 1
        elif m[10].startswith('DIFF'): diffs.append((s, m[10]))
        if float(m[7]) > mxf[0]: mxf = (float(m[7]), s)
        mnf.append((float(m[9]), float(m[8]), s, int(m[3])))
        (n000 if s < 140 else n140)[0 if m[3] == '6' else 1] += 1
for f in ('raw_zeros.txt', 'raw_zeros2.txt'):
    for l in open('/tmp/refI_round4/run/'+f):
        m = re.match(r"(\d+) (\S+) par (\S+) .*?: \[([-\d, ]+)\] min", l)
        if m:
            seen[int(m[1])] = 1; c = [int(x) for x in m[4].split(',')]
            if any(c[1:]): badraw.append((int(m[1]), c))
            e = float(re.search(r'fine excess (\S+);', l)[1]); mxf = max(mxf, (e, int(m[1])), key=lambda z: z[0])
print('distinct seeds', len(seen), 'rows compared at order 6: same', same, 'different', diffs, '; first list (order 6, order 4)', n000, 'later lists', n140)
print('nonzero raw counts for r >= 1.005 R:', badraw, ' largest fine excess', mxf); print('lowest minima (fine, nodes, seed, order)', sorted(mnf)[:5])
