"""Renders a Markdown file with $..$ and $$..$$ formulas to PDF. pandoc (PyPI package pypandoc_binary) converts it to typst, and typst
(PyPI package typst) sets it; no TeX installation is needed. Stops if pandoc cannot convert a formula.
Usage: make_pdf.py in.md out.pdf [out.typ]"""
import re, sys, os, subprocess, pypandoc, typst
src, out = sys.argv[1:3]; typ = sys.argv[3] if len(sys.argv) > 3 else out[:-4] + '.typ'
s = open(src, encoding='utf-8').read()
code, count = {}, [0, 0]
def keep_code(m): k = f'zCODE{len(code)}z'; code[k] = m.group(0); return k
SIZED = re.compile(r'\\(?:big|Big)(\(|\)|\[|\]|\\\{|\\\}|\\langle|\\rangle)')
def pairs(t):
    """\\big( .. \\big) become \\left( .. \\right) if both stand in the same row and column, so that typst chooses the size itself."""
    stack, rep = [], {}
    for m in SIZED.finditer(t):
        b = m.group(1)
        if b in ('(', '[', '\\{', '\\langle'): stack.append(m)
        else:
            a = stack.pop(); inner = re.sub(r'\\begin\{(\w+)\}.*?\\end\{\1\}', '', t[a.end():m.start()], flags=re.S)
            split = '&' in inner or '\\\\' in inner; assert {'(': ')', '[': ']', '\\{': '\\}', '\\langle': '\\rangle'}[a.group(1)] == b, t
            rep[a.start()] = (a, a.group(1) if split else '\\left' + a.group(1)); rep[m.start()] = (m, b if split else '\\right' + b)
    assert not stack, t
    for p in sorted(rep, reverse=True): m, r = rep[p]; t = t[:m.start()] + r + t[m.end():]
    return t
def fix(t): return pairs(re.sub(r'\{\\rm\s+([^{}]+)\}', r'{\\mathrm{\1}}', t.strip().replace('\\!', '')))  # pandoc makes \! far too wide
def display(m):
    t = m.group(1).strip(); count[1] += 1; g = re.fullmatch(r'\\begin\{gather\}(.*)\\end\{gather\}', t, re.S)
    rows = re.split(r'\\\\\s*\n', g.group(1)) if g else [t]; res = []
    for r in rows:
        tags = re.findall(r'\\tag\{([^}]*)\}', r); assert len(tags) <= 1, r
        res.append('$$' + fix(re.sub(r'\\tag\{[^}]*\}', '', r)) + '$$' + (f'zTAG{tags[0]}z' if tags else ''))
    return '\n\n'.join(res) if g else res[0]
def inline(m): count[0] += 1; return '$' + fix(m.group(1)) + '$'
s = re.sub(r'```.*?```|`[^`\n]*`', keep_code, s, flags=re.S)
parts = re.split(r'(\$\$.*?\$\$)', s, flags=re.S)
s = ''.join(re.sub(r'\$\$(.*?)\$\$', display, p, flags=re.S) if p.startswith('$$') else re.sub(r'(?<!\\)\$([^$\n]+)\$', inline, p) for p in parts)
for k, v in code.items(): s = s.replace(k, v)
r = subprocess.run([pypandoc.get_pandoc_path(), '-f', 'markdown+tex_math_dollars+pipe_tables+lists_without_preceding_blankline-raw_tex-auto_identifiers', '-t', 'typst', '--wrap=none'], input=s, text=True, capture_output=True)
assert r.returncode == 0 and not r.stderr.strip(), r.stderr[:3000]
b = re.sub(r'\$ ((?:[^$\\]|\\.)*?) \$zTAG([^z]*)z', lambda m: f'#teq("({m.group(2)})", $ {m.group(1)} $)', r.stdout, flags=re.S)
b = b.replace('columns: (33.33%, 33.33%, 33.33%)', 'columns: (28%, 40%, 32%)')
assert 'zTAG' not in b and 'zCODE' not in b and '#scale(' not in b
b = b.replace('times.circle', 'times.o').replace('square.stroked.tiny', 'square.stroked.small')  # first: name since typst 0.14
def bars(m):
    """| and || as ordinary symbols without extra space, so that indices stand beside them; \\parallel occurs only as an index and is kept."""
    f = m.group(1); d = f.startswith(' ') and f.endswith(' '); f = f.strip()
    f = re.sub(r'\s*(?<![_a-zA-Z])parallel(?![a-zA-Z])\s*', '#nb;', re.sub(r'\s*\\\|\s*', '#vb;', f))
    return '$ ' + f + ' $' if d else '$' + f + '$'
b = re.sub(r'\$([^$]*)\$', bars, b)
title = re.search(r'^# (.*)$', open(src, encoding='utf-8').read(), re.M).group(1)
head = f'''#set document(title: "{title}")
#set page(paper: "a4", margin: (x: 2.3cm, y: 2.4cm), numbering: "1")
#set text(font: "New Computer Modern", size: 10.5pt, lang: "en", top-edge: 0.8em, bottom-edge: -0.25em)
#set par(justify: true, leading: 0.40em, spacing: 0.76em)
#show heading.where(level: 1): it => block(below: 1.2em, text(size: 16pt, it.body))
#show heading.where(level: 2): it => block(above: 1.6em, below: 0.9em, text(size: 13pt, it.body))
#show heading.where(level: 3): it => block(above: 1.3em, below: 0.7em, text(size: 11pt, it.body))
#show raw: set text(size: 9pt)
#show figure: set block(breakable: true)
#set table(stroke: 0.4pt + gray, inset: 5pt)
#show table.cell: set align(left)
#set table.cell(breakable: false)
#show table: set text(size: 9pt)
#show table: set par(justify: false)
#let vb = math.class("normal", "|")
#let nb = math.class("normal", "‖")
#let horizontalrule = line(length: 100%, stroke: 0.4pt + gray)
#let fit(e) = layout(s => {{ let w = measure(e).width; if w > s.width {{ set text(size: 10.4pt * (s.width / w)); e }} else {{ e }} }})
#show math.equation.where(block: true): it => fit(it)
#let teq(n, body) = grid(columns: (1fr, auto), column-gutter: 6pt, align: (center + horizon, right + horizon), body, n)

'''
open(typ, 'w', encoding='utf-8').write(head + b)
typst.compile(typ, output=out)
print('written', out, os.path.getsize(out), 'bytes;', count[0], 'inline and', count[1], 'displayed formulas, all converted')
