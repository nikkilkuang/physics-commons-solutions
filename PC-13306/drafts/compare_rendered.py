"""Compares the visible (rendered) text of a Markdown file with the raw text of a reference file: white space, table bars, block markup and intended emphasis markers are ignored, every other character counts.
Usage: python3 drafts/compare_rendered.py NEW.md REFERENCE.md"""
import sys,re,difflib
sys.path.insert(0,'drafts'); from check_markdown import parse,visible
new,ref=[open(f,encoding='utf-8').read() for f in sys.argv[1:3]]
def strip(s):
    L=[]
    for l in s.split('\n'):
        l=re.sub(r'^\s*(> ?)+','',l); l=re.sub(r'^\s*(#{1,6} |- |\d+\. )','',l)
        if not re.match(r'^\s*(---|\|[-| ]+\|)\s*$',l): L.append(l)
    t='\n'.join(L).replace('\\_','_').replace('\\*','*').replace('_*','_⋆').replace('*','').replace('_⋆','_*').replace('`','').replace('|','')
    return re.sub(r'\s+','',t)
r=strip(ref)
for conv in (False,True):
    v=re.sub(r'\s+','',visible(parse(new,conv)).replace('|','')); d=[o for o in difflib.SequenceMatcher(None,r,v,autojunk=False).get_opcodes() if o[0]!='equal'] if v!=r else []
    print('new' if conv else 'old','convention: rendered',len(v),'reference',len(r),'identical',v==r); [print('  ',o[0],repr(r[max(0,o[1]-15):o[2]+10]),'->',repr(v[max(0,o[3]-15):o[4]+10])) for o in d[:8]]
print('table bars',new.count('|'),ref.count('|'))
