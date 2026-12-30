"""Mechanical checks of solution.md: balanced math delimiters and braces, tags defined once, every (x.y) reference defined,
numbered statements referenced and defined."""
import re, sys, os
here = os.path.dirname(os.path.abspath(__file__))
p = sys.argv[1] if len(sys.argv) > 1 else next(q for q in (os.path.join(here, '..', 'solution.md'), os.path.join(here, '..', 'solution', 'solution.md')) if os.path.exists(q))
s = open(p).read(); ok = True
def bad(msg):
    global ok; ok = False; print('PROBLEM:', msg)
disp = re.findall(r'\$\$(.*?)\$\$', s, re.S)
if s.count('$$') % 2: bad('odd number of $$')
rest = re.sub(r'\$\$.*?\$\$', ' DISPLAY ', s, flags=re.S)
for i, par in enumerate(rest.split('\n')):
    if len(re.findall(r'(?<!\\)\$', par)) % 2: bad(f'odd number of $ in line: {par[:100]}')
for m in disp + re.findall(r'(?<!\\)\$([^$]+)\$', rest):
    t = m.replace(r'\{', '').replace(r'\}', '')
    if t.count('{') != t.count('}'): bad('braces: ' + m[:90])
    if len(re.findall(r'\\left(?![a-z])', t)) != len(re.findall(r'\\right(?![a-z])', t)): bad('left/right: ' + m[:90])
    for e in set(re.findall(r'\\begin\{(\w+)\}', m)):
        if m.count(r'\begin{%s}' % e) != m.count(r'\end{%s}' % e): bad('environment: ' + m[:90])
tags = re.findall(r'\\tag\{((?:[A-Z]|\d+)\.\d+)\}', s) + re.findall(r'\*\*\((\d+\.\d+)\)\*\*', s)
for t in set(tags):
    if tags.count(t) > 1: bad(f'tag ({t}) defined twice')
# Numbers of statements in cited papers are not references to this file: drop "[McC, ...]", "[LR1, ...]", "[arXiv:..., ...]" and column 2 of the table of counterparts.
s = re.sub(r'\[(?:McC|LR\d|arXiv:)[^\]]*\]', '', s)
if '| Here |' in s:
    a = s.index('| Here |'); b = s.index('\n\n', a)
    s = s[:a] + '\n'.join('|'.join(row.split('|')[:2] + row.split('|')[3:]) for row in s[a:b].split('\n')) + s[b:]
refs = set(re.findall(r'\(((?:[A-Z]|\d+)\.\d+)\)', re.sub(r'\\tag\{[A-Z\d.]+\}', '', s)))
refs |= {x for a, b in re.findall(r'\(((?:[A-Z]|\d+)\.\d+)\)–\(((?:[A-Z]|\d+)\.\d+)\)', s) for x in (a, b)}
for r in sorted(refs - set(tags)): bad(f'reference ({r}) has no definition')
for t in sorted(set(tags) - refs): print('note: tag', t, 'is never referred to')
stm = re.findall(r'\*\*(?:Lemma|Theorem|Proposition|Corollary) (\d+\.\d+)', s); cited = {n for l in re.findall(r'(?:Lemma|Theorem|Proposition|Corollary|Lemmas|Propositions) ((?:\d+\.\d+)(?:(?:, | and |–)\d+\.\d+)*)', s) for n in re.findall(r'\d+\.\d+', l)}
for r in sorted(cited - set(stm)): bad(f'statement {r} cited, not defined')
for t in set(stm):
    if stm.count(t) > 1: bad(f'statement {t} defined twice')
secs = set(re.findall(r'^#+ (\d+(?:\.\d+)?)', s, re.M)); used = set(re.findall(r'Sections? (\d+(?:\.\d+)?)', s))
for r in sorted(used - secs): bad(f'section {r} referenced, not present')
print('tags', len(tags), 'statements', sorted(stm, key=lambda t: tuple(map(int, t.split('.')))), 'result:', 'OK' if ok else 'PROBLEMS')
