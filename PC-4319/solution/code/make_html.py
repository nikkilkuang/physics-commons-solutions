"""Renders a Markdown file with $..$ and $$..$$ formulas to one self-contained HTML file. The formulas are converted by KaTeX to MathML,
which current browsers display without any style sheet or font. Needs the PyPI package markdown-katex (it contains KaTeX).
Usage: make_html.py in.md out.html"""
import re, sys, glob, os, subprocess, html
from concurrent.futures import ThreadPoolExecutor
import markdown, markdown_katex
src, out = sys.argv[1:3]; s = open(src).read(); katex = glob.glob(os.path.join(os.path.dirname(markdown_katex.__file__), 'bin', '*x86_64-Linux'))[0]
forms, code = {}, {}
def keep_code(m): k = f'zCODE{len(code)}z'; code[k] = m.group(0); return k
def keep(d):
    def f(m): k = f'zMATH{len(forms)}z'; forms[k] = (d, m.group(1).strip()); return k
    return f
s = re.sub(r'```.*?```|`[^`\n]*`', keep_code, s, flags=re.S); s = re.sub(r'\$\$(.*?)\$\$', keep(1), s, flags=re.S); s = re.sub(r'(?<!\\)\$([^$\n]+)\$', keep(0), s)
for k, v in code.items(): s = s.replace(k, v)
uniq = list(dict.fromkeys(forms.values()))
def run(j):
    r = subprocess.run([katex, '--format', 'mathml'] + (['--display-mode'] if j[0] else []), input=j[1], capture_output=True, text=True); assert r.returncode == 0, (j, r.stderr[:300]); return r.stdout.strip()
with ThreadPoolExecutor(6) as ex: ren = dict(zip(uniq, ex.map(run, uniq)))
body = markdown.markdown(s, extensions=['tables', 'fenced_code', 'sane_lists']); body = re.sub(r'zMATH\d+z', lambda m: ren[forms[m.group(0)]], body)
assert 'zMATH' not in body and 'zCODE' not in body; title = re.search(r'^# (.*)$', open(src).read(), re.M).group(1)
css = '''body{max-width:54rem;margin:2rem auto;padding:0 1rem;font:17px/1.6 Georgia,serif;color:#111;background:#fff} code{font-size:.88em} h1,h2,h3{line-height:1.25}
table{border-collapse:collapse;margin:1rem 0;font-size:.95em} td,th{border:1px solid #bbb;padding:.3rem .5rem;vertical-align:top} math[display=block]{overflow-x:auto;overflow-y:hidden;margin:.8rem 0} pre{overflow-x:auto}'''
open(out, 'w').write(f'<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{html.escape(title)}</title><style>{css}</style></head>\n<body>{body}</body></html>\n')
print('written', out, os.path.getsize(out), 'bytes,', len(forms), 'formulas, errors:', body.count('katex-error'))
