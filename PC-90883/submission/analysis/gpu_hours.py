"""GPU time used so far, as a sentence for the README, from the history of the job queue and the logs of the reference.   python gpu_hours.py"""
import collections, datetime as D, os, re
T = lambda s: D.datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ')  # noqa: E731
now = D.datetime.utcnow(); start, H = {}, collections.Counter()
def family(n):
    for pattern, name in ((r'reference_seeds', 'matched reference'), (r'no_id', 'the two runs without identification columns (this method and TFlaT)'), (r'final_seed|rehearsal_seed|F2_C96_final', 'final seeds'), (r'learning', 'learning curve'), (r'larger', 'larger network'), (r'(^|_)u\d\d_', 'ablation')):
        if re.search(pattern, n): return name
    return 'trials and cost figures'
FAIL = D.datetime(2026, 12, 28, 20, 52)          # the machine failure ended every running job without an entry in the history
def close(until):
    for (g, name), t in list(start.items()): H[family(name)] += (until - start.pop((g, name))).total_seconds() / 3600
H['trials and cost figures'] += (13 + 13 + 20 + 24) / 60          # the first four trials (10:14 to 10:27, 10:27, 10:34 and 10:38), before the queue existed
for l in open('/workspace/runs/queue/history.txt'):
    a = l.split()
    if len(a) < 4: continue
    t, g, what, name = T(a[0]), a[1], a[2], a[3]
    if t > FAIL and any(x < FAIL for x in start.values()): close(FAIL)
    if what == 'start':          # one job at a time on each GPU: a new start ends what is still open there (one end is missing in the history)
        for k in [k for k in start if k[0] == g]: H[family(k[1])] += (t - start.pop(k)).total_seconds() / 3600
        start[g, name] = t
    elif what == 'end' and (g, name) in start: H[family(name)] += (t - start.pop((g, name))).total_seconds() / 3600
close(now)
end = now          # seeds 1 to 3 of the reference ran on GPU 0 outside the queue, from 09:23 on 2026-12-28 until the later of seeds 2 and 3 ended
p = '/workspace/runs/logs/reference_next.log'
if os.path.exists(p):
    e = [T(m[1]) for m in re.finditer(r'^(\S+Z) end reference seed [23] ', open(p).read(), re.M)]
    if len(e) == 2: end = max(e)
H['matched reference'] += (end - D.datetime(2026, 12, 28, 9, 23)).total_seconds() / 3600 - 28 / 60          # without the 28 minutes of the failure
assert sum(H.values()) <= 5 * (now - D.datetime(2026, 12, 28, 9, 12)).total_seconds() / 3600, 'more GPU hours than five GPUs have had'
order = ('final seeds', 'matched reference', 'the two runs without identification columns (this method and TFlaT)', 'ablation', 'learning curve', 'larger network', 'trials and cost figures')
print(', '.join(f'{k} {H[k]:.0f} h' for k in order if H[k] > 0.5) + f'; in all {sum(H.values()):.0f} GPU hours')
