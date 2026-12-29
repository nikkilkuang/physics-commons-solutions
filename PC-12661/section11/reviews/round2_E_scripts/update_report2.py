import subprocess
p = '/workspace/reviews/round2_E.md'; s = open(p, encoding='utf8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:80]); s = s.replace(a, b)
rep("""I re-ran both rows of the table and looked at the minimum in all cases. Below, percent means smallest nodal value / largest value on B_R, on grid 3 if nothing else is said.

- Resolved, 10^0.5: the worst case is seed 106. It has -2.7, -1.7, -1.1, -0.7, -0.3 percent on grids 2, 3, 4, 5, 7, so here the negative values tend to 0, as they must.
- Resolved, 10^1.5, q + df^2: 4 of 33 cases are below -0.1 percent, the worst is -1.4 percent (seed 78).
- Unresolved, 10^1.5, q + df^2: 35 of 37 cases are below -0.1 percent, the worst is -31 percent (seed 118; -28, -31, -31, -26 percent on grids 2, 3, 4, 6). This is larger than the 12 percent quoted for the maximum, and no saved output shows it.""",
"""I re-ran both rows of the table and looked at the minimum in all cases. Below, percent means smallest nodal value / largest value on B_R, on grid 3 if nothing else is said.

| Structures | Resolved: cases below -0.1 percent, worst | Unresolved: cases below -0.1 percent, worst |
|---|---|---|
| rough | 0 of 19 | 12 of 51, -0.8 percent |
| q + df^2, 10^0.5 | 5 of 57, -1.7 percent (seed 106) | 11 of 13, -5 percent |
| q + df^2, 10^1.5 | 4 of 33, -1.4 percent (seed 78) | 35 of 37, -31 percent (seed 118) |

- Seed 106 (the worst resolved case): -2.7, -1.7, -1.1, -0.7, -0.3 percent on grids 2, 3, 4, 5, 7. Here the negative values tend to 0, as they must.
- Seed 118: -28, -31, -31, -26 percent on grids 2, 3, 4, 6. This is larger than the 12 percent quoted for the maximum, and no saved output shows it.""")
rep("""(Four of these commands took 80 to 100 s, a little over the limit of about one minute.)""",
    """(Three of my commands took 83 to 100 s, more than the limit of about one minute.)""")
t = subprocess.run(['date', '-u', '+%H:%M'], capture_output=True, text=True).stdout.strip()
rep("Work from 2026-12-29 03:10 UTC to 03:45 UTC (`date -u`).", f"Work from 2026-12-29 03:10 UTC to {t} UTC (`date -u`).")
open(p, 'w', encoding='utf8').write(s); print('ok', t, len(s.splitlines()), 'lines; last:', s.splitlines()[-1])
