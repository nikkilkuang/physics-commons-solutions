"""Check that quotations occur verbatim (after normalising TeX/HTML typography) in the sources.
Run: python -I verify_quotes.py"""
import glob
import html
import re

SRC = 'sources/'


def norm(t):
    t = html.unescape(t)
    t = re.sub(r'(?<!\\)%[^\n]*', '', t)            # TeX comments
    t = re.sub(r'\\cite\w*\s*(\[[^\]]*\])*\{[^}]*\}', '', t)
    t = re.sub(r'\\(emph|textit|textbf|it|em)\b\s*', '', t)
    t = t.replace('---', '-').replace('--', '-').replace('\u2013', '-').replace('\u2014', '-')
    t = t.replace('~', ' ').replace('$', '').replace('{', '').replace('}', '')
    t = t.replace('\\geq', '>=').replace('\\ge', '>=')
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r' ([,.;:])', r'\1', t)
    return t.lower()


def load(pattern, strip_tags=False):
    out = {}
    for p in sorted(glob.glob(SRC + pattern, recursive=True)):
        with open(p, encoding='utf-8', errors='replace') as fh:
            t = fh.read()
        if strip_tags:
            t = re.sub(r'<(script|style)\b.*?</\1>', ' ', t, flags=re.S | re.I)
            t = re.sub(r'<[^>]+>', ' ', t)
        out[p] = norm(t)
    return out


Q = [
    ('solution.md l.507 / novelty.md l.46-49', 'x_2612.13691/**/*.tex',
     ['placing small black holes of equal mass at the vertices of a regular polygon of the appropriate size, '
      'centred at the centre of de Sitter space, should give further solutions, with the axial symmetry used here '
      'replaced by a dihedral symmetry.',
      'However, we do not pursue this further here.',
      'We expect the same ideas to give more general static solutions. For example, placing small black holes of equal mass',
      'We also remark that it appears the ideas considered here can be used to construct much more general static solutions, '
      'however we do not pursue this analysis further here',
      'The main results of this article were found with the help of AI tools in September 2026, independent of these closely '
      'related works']),
    ('solution.md l.509', 'x_2612.13691/**/*.tex',
     ['The most closely related work though is that of LeFloch and Rozoy who use similar techniques to glue two small black '
      'holes into de Sitter space, and two equal mass black holes in Schwarzschild-de Sitter space']),
    ('solution.md l.512', 'x_2610.34555/**/*.tex',
     ['in the class of static, axisymmetric tensors with orthogonal symmetry orbits',
      'These are reference coordinates, not isotropic coordinates for',
      'Reflection imposes',
      'supply the required separation zero']),
    ('novelty.md l.76-81', 'x_2303.07361/**/*.tex',
     ['Static Black Binaries in de Sitter', 'central configurations',
      'We could also consider central configurations containing N>2 static black holes in the static patch of de Sitter',
      'These configurations can show interesting properties within the Newton-Hooke approximation',
      'when N>=13, minimal energy central configurations do not lie on a regular polyhedron',
      'We thus expect the equivalent property within general relativity']),
    ('novelty.md l.107', 'src_/x_2611.32478/**/*.tex', ['numerically, without a rigorous proof']),
    ('novelty.md l.97', 'x_2612.32747/**/*.tex', ['Extension of symmetry and the uniqueness of black holes']),
    ('novelty.md l.93-94', 'x_2612.44998/**/*.tex',
     ['Nonexistence of smooth stationary vacuum multi-black-hole configurations']),
    ('novelty.md l.88', 'x_2406.10333/**/*.tex', ['Spinning Black Binaries in de Sitter']),
]
for where, pat, quotes in Q:
    data = load(pat)
    for q in quotes:
        nq = norm(q)
        hits = [p.replace(SRC, '') for p, t in data.items() if nq in t]
        print(('OK  ' if hits else 'MISS'), where, '|', q[:90], '|', hits[:2])

print('--- Lucietti (html/text files)')
for p in sorted(glob.glob(SRC + '**/*', recursive=True)):
    if re.search(r'(lucietti|10714|s10714)', p, re.I) and re.search(r'\.(html?|txt|md|xml)$', p, re.I):
        with open(p, encoding='utf-8', errors='replace') as fh:
            t = re.sub(r'<[^>]+>', ' ', fh.read())
        nt = norm(t)
        for q in ('even the classification of static black holes in de Sitter is incomplete',
                  'Intrinsic rigidity of extremal horizons and black hole uniqueness'):
            print(('OK  ' if norm(q) in nt else 'MISS'), p.replace(SRC, ''), '|', q)
