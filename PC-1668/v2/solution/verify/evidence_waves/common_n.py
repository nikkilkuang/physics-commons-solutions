"""One common frequency n for both tubes of Section 5.7, as the proof uses it (test of reviewer E, there c10b_common_n.py).
usage: python3 common_n.py 1 | 2      (tube number; about half a minute each)"""
import sys
from exact_wave import run
n = 1600000
if sys.argv[1] == '1':
    run(496/275, 1e-3, 1e-3, +1, [n])
else:
    run(485/24, 1e-3, 1e-3, -1, [n])
