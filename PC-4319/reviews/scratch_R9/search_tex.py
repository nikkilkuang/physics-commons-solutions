"""Search all LaTeX sources (and the PDF text files given) for a regular expression.

usage: python -I search_tex.py <regex> [context] [path-filter]
Prints file:line and the context around each hit. Comment lines are marked with %.
"""
import glob
import os
import re
import sys

rx = re.compile(sys.argv[1], re.I)
ctx = int(sys.argv[2]) if len(sys.argv) > 2 else 120
flt = sys.argv[3] if len(sys.argv) > 3 else ''

files = []
for pat in ('sources/x_*/**/*.tex', 'sources/src_/**/*.tex'):
    files += glob.glob(pat, recursive=True)
files = sorted(set(files))
n = 0
for f in files:
    if flt and flt not in f:
        continue
    text = open(f, encoding='utf8', errors='replace').read()
    starts = [0]
    for m in re.finditer('\n', text):
        starts.append(m.end())
    import bisect
    last = -10**9
    for m in rx.finditer(text):
        if m.start() - last < ctx:
            continue
        last = m.start()
        ln = bisect.bisect_right(starts, m.start())
        line = text[starts[ln - 1]:text.find('\n', starts[ln - 1])]
        com = '%' if line.lstrip().startswith('%') else ' '
        s = text[max(0, m.start() - ctx):m.end() + ctx]
        s = re.sub(r'\s+', ' ', s)
        print(f"{com}{os.path.relpath(f, 'sources')}:{ln}: ...{s}...")
        n += 1
print('hits:', n, 'files:', len(files))
