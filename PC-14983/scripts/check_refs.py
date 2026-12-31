"""Check of cross references in solution/part*.md: equation numbers, lemmas, propositions, sections, figures, files. Read only."""
import re,os,glob
base='solution/'; parts=['part0.md','part1.md','part2.md','part3.md','part3b.md','part4.md','part6.md']
T={p:open(base+p,encoding='utf-8').read() for p in parts}; txt='\n'.join(T.values())
# equations: definition = '(n.m)' at the end of a displayed line (line starting with two spaces) or after two blanks
defs={}
for p,t in T.items():
    for n,l in enumerate(t.split('\n'),1):
        m=re.search(r'\s{2,}\((\d\.\d+)\)\s*$',l) or re.search(r'^\s{2}.*\((\d\.\d+)\)\s*$',l)
        if m: defs.setdefault(m.group(1),[]).append((p,n))
refs=set(re.findall(r'\((\d\.\d+)\)',txt)); print('equations defined:',sorted(defs)); print('defined more than once:',{k:v for k,v in defs.items() if len(v)>1})
print('referenced but not defined:',sorted(refs-set(defs))); print('defined but never referenced elsewhere:',sorted(k for k in defs if len(re.findall(r'\('+re.escape(k)+r'\)',txt))==1))
L=set(re.findall(r'\*\*Lemma (\d+)\.\*\*',txt)); Lr=set(re.findall(r'Lemma (\d+)',txt)); Lr|=set(x for m in re.findall(r'Lemmas ((?:\d+(?:, | and )?)+)',txt) for x in re.findall(r'\d+',m))
P=set(re.findall(r'\*\*Proposition (\d+)\.\*\*',txt)); Pr=set(re.findall(r'(?:Proposition|Prop\.) (\d+)',txt))|set(x for m in re.findall(r'(?:Propositions|Props?\.) ((?:\d+(?:, |–| and )?)+)',txt) for x in re.findall(r'\d+',m))
print('lemmas',sorted(L,key=int),'unresolved',sorted(Lr-L)); print('propositions',sorted(P),'unresolved',sorted(Pr-P))
S=set(re.findall(r'^### (\d\.\d)',txt,re.M))|set(re.findall(r'^## (\d)\.',txt,re.M)); 
Sr=set(re.findall(r'(?:section|sections|in|see|In|of|from|beginning of|By) (\d\.\d)(?![\d^])',txt)); print('sections',sorted(S)); print('section references without target:',sorted(Sr-S))
F=set(re.findall(r'\*Figure (\d)',txt)); Fr=set(re.findall(r'Figures? (\d)',txt)); print('figures',sorted(F),'referenced',sorted(Fr))
for f in sorted(set(re.findall(r'`((?:code|figures)/[\w./*]+)`',txt))|set(re.findall(r'\((figures/[\w.]+)\)',txt))):
    ok=bool(glob.glob(base+f)); print(('ok      ' if ok else 'MISSING ')+f)
print('hp logs:',[os.path.exists(base+'code/'+x) for x in ('hp_a.log','hp_b.log','hp_c.log')])
