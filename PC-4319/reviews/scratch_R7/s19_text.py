import re
L=open('reviews/solution_v7.md',encoding='utf8').read().split('\n')
txt='\n'.join(L)
for i,l in enumerate(L,1):
    if len(re.findall(r'(?<!\\)\$',l.replace('$$','')))%2: print('odd number of $ in line',i,l[:80])
    for m in re.finditer(r'\b(\w+) \1\b',l):
        if m.group(1).isalpha() and len(m.group(1))>1: print('repeated word line',i,m.group(0))
    s=re.sub(r'\\(left|right|big|Big|bigg|Bigg)[lr]?','',l)
    for a,b in ('{}',):
        t=re.sub(r'\\[{}]','',s)
        if t.count(a)!=t.count(b): print('brace mismatch line',i,t.count(a),t.count(b))
tags=set(re.findall(r'\\tag\{([^}]*)\}',txt)); tags|={'2.1','2.2','10.2','10.3','10.4'}
refs=set(re.findall(r'\((\d+\.\d+|A\.\d)\)',txt)); print('equation refs without tag:',sorted(refs-tags)); print('tags never cited:',sorted(tags-refs))
heads=set(re.findall(r'\*\*(?:Lemma|Proposition|Theorem|Corollary) (\d+\.\d+)',txt)); cites=set(re.findall(r'(?:Lemma|Lemmas|Proposition|Propositions|Theorem|Corollary) (\d+\.\d+)',re.sub(r'\[McC[^\]]*\]','',txt)))
print('statements:',sorted(heads,key=lambda s:tuple(map(int,s.split('.'))))); print('cited but not stated here:',sorted(cites-heads))
for i,l in enumerate(L,1):
    if re.search(r'\bas above\b|\bsimilarly\b|in the same way|As in Prop|follow from',l,re.I): print('to check, line',i,[l[max(0,m.start()-60):m.end()+60] for m in re.finditer(r'\bas above\b|\bsimilarly\b|in the same way|As in Prop|follow from',l,re.I)])
