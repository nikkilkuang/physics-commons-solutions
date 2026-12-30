"""Check every quotation of R9_credits.md outside the proposed texts against the local sources and the files under review."""
import re, glob, html
R=open('reviews/R9_credits.md',encoding='utf-8').read()
def norm(t):
    t=html.unescape(t)
    t=re.sub(r'(?<!\\)%[^\n]*','',t)
    t=re.sub(r'\\(cite|ref|eqref|namedref|label)\w*\s*(\[[^\]]*\])*\{[^}]*\}(\{[^}]*\})?','',t)
    t=re.sub(r'\\(emph|textit|textbf|it|em|textsc|geq?|mathbb|mathrm)\b',lambda m:'>=' if m.group(1) in('geq','ge') else '',t)
    t=t.replace('\\"a','ä').replace("\\'",'').replace('\\(','').replace('\\)','')
    t=re.sub(r'-\s*\n\s*','-',t) if False else t
    for a,b in (('–','-'),('—','-'),('---','-'),('--','-'),('≥','>='),('’',"'"),('“','"'),('”','"'),('~',' '),('$',''),('{',''),('}',''),('*',''),('`',''),('\\','')): t=t.replace(a,b)
    t=re.sub(r'\s+','',t)
    return t.lower()
src={}
for f in glob.glob('sources/**/*',recursive=True):
    if re.search(r'\.(tex|bbl|tsv|html|bib)$',f):
        t=open(f,encoding='utf-8',errors='replace').read()
        if f.endswith('.html'):
            t=re.sub(r'<(script|style)\b.*?</\1>',' ',t,flags=re.S|re.I); t=re.sub(r'<[^>]+>',' ',t)
        src[f.replace('sources/','')]=norm(t)
for f in ('McC','LR1','LR2'):
    t=open(f'reviews/scratch_R9/{f}.txt',encoding='utf-8').read()
    src[f+' (pdf)']=norm(re.sub(r'=== page \d+.*?\n','\n',t))
for f in ('solution/solution.md','README.md','solution/novelty.md','task.md'):
    src['TEXT '+f]=norm(open(''+f,encoding='utf-8').read())
prop=False
for ln,l in enumerate(R.split('\n'),1):
    if l.startswith('>'): continue
    for q in re.findall(r'"([^"]{6,})"',l):
        parts=[p for p in re.split(r'\[\.\.\.\]|\.\.\.',q) if len(norm(p))>5]
        for p in parts:
            hit=[k for k,t in src.items() if norm(p).rstrip('.,;:') in t]
            print(('ok  ' if hit else 'MISS'),ln,'|',p[:110],'|',hit[:3] if hit else '')
