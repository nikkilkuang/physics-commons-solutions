"""Does Markdown rendering damage formulas? Parses files with a CommonMark parser (markdown-it-py) under BOTH conventions in use:
  old: only category P counts as punctuation (CommonMark <= 0.30; cmark-gfm, i.e. GitHub);   new: categories P and S (CommonMark 0.31).
Reports what disappears from the visible text: '_' read as emphasis, '*' of a formula read as emphasis, '[..](..)' of a formula read as a link.
Intended emphasis is always written with '*' or '**' and starts with a letter, digit, bracket or quote.   Usage: python3 drafts/check_markdown.py FILE [FILE ...]"""
import sys,re,unicodedata as U
from markdown_it import MarkdownIt
import markdown_it.rules_inline.state_inline as si
def parse(s,new):
    si.isPunctChar=(lambda ch:U.category(ch)[0] in 'PS') if new else (lambda ch:U.category(ch)[0]=='P'); return MarkdownIt('commonmark').enable('table').parse(s)
def spans(tok):
    out=[]; st=[]
    for t in tok:
        if t.type in ('em_open','strong_open'): st.append([t.markup,''])
        elif t.type in ('em_close','strong_close'): out.append(tuple(st.pop()))
        elif t.type in ('text','code_inline','softbreak'):
            for x in st: x[1]+=t.content or ' '
    return out
def visible(T): return ''.join(t.content if t.type in ('text','code_inline','text_special') else ' ' if t.type=='softbreak' else '' for b in T if b.type=='inline' for t in b.children)
def problems(s,new):
    T=parse(s,new); inl=[b for b in T if b.type=='inline']; S=[(b.map[0]+1,m,c) for b in inl for m,c in spans(b.children)]
    und=[(p,c) for p,m,c in S if '_' in m]; star=[(p,c) for p,m,c in S if '*' in m and not re.match(r'[^\W_]|[(\[«"“]',c)]
    link=[(b.map[0]+1,str(t.attrs.get('href'))) for b in inl for t in b.children if t.type=='link_open' and not str(t.attrs.get('href')).startswith('http')]
    return T,und,star,link
if __name__=='__main__':
    for f in sys.argv[1:]:
        s=open(f,encoding='utf-8').read()
        for new in (False,True):
            T,u,st,l=problems(s,new); print(f'{f} [{"new" if new else "old"} convention]: lost "_" pairs {len(u)}, lost "*" pairs {len(st)}, formulas turned into links {len(l)}; tables {sum(b.type=="table_open" for b in T)}')
