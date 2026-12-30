"""Compiles every formula of a Markdown file with KaTeX and reports the ones that fail. Needs the PyPI package markdown-katex
(it contains the KaTeX program). Usage: check_latex.py file.md [katex program]"""
import re, sys, os, glob, subprocess
from concurrent.futures import ThreadPoolExecutor
p = sys.argv[1]; s = open(p).read()
if len(sys.argv) > 2: katex = sys.argv[2]
else:
    import markdown_katex; katex = glob.glob(os.path.join(os.path.dirname(markdown_katex.__file__), 'bin', '*x86_64-Linux'))[0]
s = re.sub(r'`[^`\n]*`', ' ', s); disp = [d.strip() for d in re.findall(r'\$\$(.*?)\$\$', s, re.S)]; rest = re.sub(r'\$\$.*?\$\$', ' ', s, flags=re.S)
inl = [m for m in re.findall(r'(?<!\\)\$([^$\n]+)\$', rest)]; jobs = [(1, d) for d in dict.fromkeys(disp)] + [(0, d) for d in dict.fromkeys(inl)]
def run(j):
    r = subprocess.run([katex] + (['--display-mode'] if j[0] else []), input=j[1], capture_output=True, text=True); return j, r.returncode, (r.stderr or '')[:300]
with ThreadPoolExecutor(6) as ex: res = list(ex.map(run, jobs))
bad = [r for r in res if r[1] != 0 or 'katex-error' in r[2]]
print(f'{len(disp)} displayed and {len(inl)} inline formulas, {len(jobs)} different ones compiled, {len(bad)} failed')
for (d, t), c, e in bad: print('---', t[:200], '\n   ', e.split(chr(10))[0][:200] if e else c)
