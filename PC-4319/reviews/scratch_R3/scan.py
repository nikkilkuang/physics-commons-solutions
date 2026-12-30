import re
t=open('reviews/solution_v2_reviewed.md',encoding='utf8').read(); L=t.split('\n')
# $ parity by paragraph (display $$ removed)
in_disp=False
for i,l in enumerate(L,1):
    s=l.replace('\\$','')
    n2=s.count('$$'); s2=s.replace('$$','')
    if s2.count('$')%2: print('odd number of $ in line',i)
    # braces
    if l.count('{')-l.count('\\{')!=l.count('}')-l.count('\\}'):
        d=(l.count('{')-l.count('\\{'))-(l.count('}')-l.count('\\}'))
        if '$$' not in l and 'begin' not in l and 'end' not in l and '&' not in l: print('brace imbalance line',i,d)
print('$$ count even:',t.count('$$')%2==0,' begin/end:',len(re.findall(r'\\begin',t)),len(re.findall(r'\\end',t)),' left/right:',len(re.findall(r'\\left[^a-z]',t)),len(re.findall(r'\\right[^a-z]',t)))
print('big( balance', len(re.findall(r'\\[Bb]ig[g]?\(',t)),len(re.findall(r'\\[Bb]ig[g]?\)',t)),len(re.findall(r'\\[Bb]ig[g]?\[',t)),len(re.findall(r'\\[Bb]ig[g]?\]',t)))
tags=re.findall(r'\\tag\{([0-9.]+)\}',t)+re.findall(r'\*\*\(([0-9.]+)\)\*\*',t)
refs=set(re.findall(r'\((\d+\.\d+)\)',t)); print('tags',sorted(set(tags))); print('refs without tag',sorted(refs-set(tags)))
print('Lemma/Prop refs:',sorted(set(re.findall(r'(?:Lemma|Lemmas|Proposition|Theorem|Corollary) (\d+\.\d+)',t))))
print('defs:',sorted(set(re.findall(r'\*\*(?:Lemma|Proposition|Theorem|Corollary) (\d+\.\d+)',t))))
words=re.findall(r'\b([A-Za-z]+) \1\b',t); print('doubled words',words)
