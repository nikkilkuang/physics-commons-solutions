import re
c = open('/workspace/section11/carryover.md').read(); p = open('/workspace/prior/package/proof.md').read()
defs = set(re.findall(r'\\tag\{([^}]*)\}', c)) | set(re.findall(r'\*\*\((B\d+\.\d+)\)\*\*', c))
refs = set(re.findall(r'\((B\d\.\d)\)', c))
print('own tags', sorted(defs)); print('own refs not defined', sorted(refs - defs))
pt = set(re.findall(r'\\tag\{([^}]*)\}', p))
er = set(re.findall(r'\((\d+\.\d+)\)', c)) | set(re.findall(r'\((A\d\.\d)\)', c))
print('refs to proof.md tags not defined there', sorted(er - pt))
print('own lemmas', sorted(set(re.findall(r'\*\*(?:Lemma|Proposition) (B\.\d′?)', c))), 'refs', sorted(set(re.findall(r'(?:Lemma|Lemmas|Proposition) (B\.\d′?)', c))))
for k in ('Lemma','Proposition','Theorem','Corollary'):
    r = set(re.findall(k + r' (\d+\.\d+)', c)); d = set(re.findall(r'\*\*' + k + r' (\d+\.\d+)', p)); print(k, 'referenced', sorted(r), 'not defined in proof.md', sorted(r - d))
sec = set(re.findall(r'\[A §+(\d+(?:\.\d+)?)', c)); hd = set(re.findall(r'^#+ (\d+(?:\.\d+)?)', p, re.M)); print('sections referenced', sorted(sec, key=lambda s: [int(t) for t in s.split('.')]), 'no heading:', sorted(sec - hd))
import os
print('files', {f: os.path.exists('/workspace/section11/' + f) for f in set(re.findall(r'`(checks/[A-Za-z0-9_./]+)`', c))})
