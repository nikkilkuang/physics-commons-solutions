"""short status of the running searches: mon.py [RUN...]   (default: all runs whose log changed in the last 10 minutes)"""
import sys, glob, os, time, re, json, subprocess
W = '/workspace/'; R = sys.argv[1:] or [os.path.dirname(f) for f in glob.glob(W + 'runs/*/log.txt') if time.time() - os.path.getmtime(f) < 600]
print(time.strftime('%H:%M:%S', time.gmtime()), 'gpu', subprocess.run(['nvidia-smi', '--query-gpu=utilization.gpu', '--format=csv,noheader'], capture_output=True, text=True).stdout.split())
for r in R:
    r = r if r.startswith('/') else W + r; L = open(r + '/log.txt').read().splitlines()[-1]; h = re.search(r'^(\S+) isl (\d+) starts (\d+) Mit ([\d.]+) it/s (\d+)', L); print('==', os.path.basename(r), ' '.join(h.groups()) if h else L[:100])
    if "'TRUE'" in L:
        for k in ('TRUE', 'GHOST'):
            s = L.split("'%s'," % k)[1].split("'GHOST'")[0].split("'rungs'")[0]; e = re.findall(r"\((\d+), '(\w+)', '([^']+)', (-[\d.]+), (\d+), (\d+)\)", s); print('  ', k, ' '.join('%s:%s[%s]%s/%s' % (a[1], a[3], a[2].split('|')[0].replace(',', ''), a[5], a[0]) for a in e[:6]))
        b = {}
        for lg, k, n, f in re.findall(r"'(\w+?)(\d): n (\d+) F (-[\d.]+)/", L): b.setdefault(lg, []).append((int(k), int(n), float(f)))
        print('   leagues', '  '.join('%s %.2f(%s)' % (lg, min(v[2] for v in q), '/'.join(str(v[1]) for v in q)) for lg, q in sorted(b.items(), key=lambda t: min(v[2] for v in t[1]))))
        t = re.search(r"'clans', (\d+)", L); print('   clans', t.group(1) if t else '')
    else:
        e = re.findall(r"\((\d+), '([\d-]+\|[\d.]+)', (-[\d.]+), (\d+)\)", L.split("'active'")[0]); m = re.search(r"'funnels', (\d+), 'arrangements', (\d+), 'fresh', (\d+)", L); print('  ', 'funnels %s arrangements %s fresh %s' % m.groups() if m else '', ' '.join('%s[%s]%s' % (a[2], a[1], a[3]) for a in e[:8]))
