import re,unicodedata,difflib,collections,pymupdf
B='reviews/repro/scratch/orig/solution/'
src='\n\n'.join(open(B+p,encoding='utf-8').read() for p in ('part0.md','part1.md','part2.md','part3.md','part3b.md','part4.md','part6.md'))
pdf=pymupdf.open(B+'solution.pdf'); pages=[p.get_text() for p in pdf]
# 1. accents: source (NFD) against glyph counts in the pdf
S=unicodedata.normalize('NFD',re.sub(r'`[^`]*`|https?://\S+|!\[[^\]]*\]\([^)]*\)','',src)); T=unicodedata.normalize('NFD',''.join(pages))
for name,cs,gl in (('hat','\u0302','\u0302ˆ^'),('tilde','\u0303','\u0303˜~'),('macron','\u0304','\u0304¯'),('dot above','\u0307','\u0307˙')):
    print('%-10s source %4d   pdf %4d'%(name,S.count(cs)+(S.count('˙') if name=='dot above' else 0),sum(T.count(g) for g in gl)))
# 2. order of the words with >=4 latin letters (page numbers, contents page part and hyphenation removed)
txt='\n'.join(re.sub(r'\n\d+\s*$','',p) for p in pages); txt=re.sub(r'(\w)-\n(?=[a-z])',r'\1',txt)
W=lambda s:[w.lower() for w in re.findall(r"[A-Za-z]{4,}",unicodedata.normalize('NFKD',s))]
clean=re.sub(r'!\[[^\]]*\]\([^)]*\)|\*|\\','',src)
a,b=W(clean),W(txt); print('words source/pdf',len(a),len(b))
sm=difflib.SequenceMatcher(None,a,b,autojunk=False); n=0
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal':
        n+=1
        if n>22: print(op,' '.join(a[i1:i2])[:140],'=>',' '.join(b[j1:j2])[:140])
print('non-equal blocks:',n,' similarity %.4f'%sm.ratio())
# 3. order of the decimal numbers
D=lambda s:re.findall(r'\d+\.\d+',s); u=D(re.sub(r'\]\([^)]*\)','',clean)); v=D(txt); print('decimal numbers source/pdf',len(u),len(v),'same multiset',collections.Counter(u)==collections.Counter(v))
sm=difflib.SequenceMatcher(None,u,v,autojunk=False); print([ (op,u[i1:i2][:8],v[j1:j2][:8]) for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal'][:12])
