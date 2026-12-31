#!/usr/bin/env python3
"""Build solution.md (and solution.html) from part*.md.
Formatting only: every source line becomes its own paragraph, one-space lines become list items, two-space lines
(displayed formulas) are indented with EM SPACEs, three-space lines (tables, paragraphs) belong to the list item before them, and characters _ * that a Markdown renderer would read as emphasis
inside formulas are escaped.  Usage: python3 build.py"""
import re,sys,os,unicodedata
here=os.path.dirname(os.path.abspath(__file__))
parts=['part0.md','part1.md','part2.md','part3.md','part3b.md','part4.md','part6.md']
src='\n'.join(open(os.path.join(here,p),encoding='utf-8').read().rstrip('\n')+'\n' for p in parts)

def esc(t):
    out=[]
    for seg in re.split(r'(`[^`]*`|\]\([^)]*\)|https?://[^\s);,]*[^\s);,.])',t):      # leave code spans and link targets alone, URLs become <URL>
        if seg.startswith('http'): out.append('<'+seg+'>'); continue
        if seg.startswith('`') or seg.startswith(']('): out.append(seg); continue
        s=re.sub(r'(?<=[vPQX])\*(?!\*)',r'\\*',seg)                      # v*, P*, Q*, X*
        s=re.sub(r'(?<=_)\*',r'\\*',s)                                   # g_*, alpha_*
        r=''
        for i,ch in enumerate(s):
            if ch=='_' and (i==0 or not (s[i-1].isalnum())) and i+1<len(s) and not s[i+1].isspace(): r+='\\_'
            else: r+=ch
        out.append(r)
    return ''.join(out)

kind=lambda l: 'blank' if not l.strip() else 'table' if re.match(r'(   )?\|',l) else 'incl' if re.match(r'   \S',l) else 'quote' if l.startswith('>') else \
     'list' if re.match(r'(- |\d+\. )',l) else 'item' if re.match(r' \S',l) else 'eq' if re.match(r'  \S',l) else 'par'
res=[]; prev='blank'
for l in src.split('\n'):
    k=kind(l)
    if k=='blank':
        if prev!='blank': res.append('')
        prev='blank'; continue
    if k=='item': l='- '+re.sub(r'^ (– )?','',l); k='list'
    if k=='eq': l='\u2003\u2003'+l[2:]
    if prev!='blank':
        if k=='quote' and prev=='quote': res.append('>')
        elif not (k==prev and k in('table','list')): res.append('')
    res.append(esc(l)); prev=k
txt='\n'.join(res).rstrip('\n')+'\n'
open(os.path.join(here,'solution.md'),'w',encoding='utf-8').write(txt)
try:
    from markdown_it import MarkdownIt
except ImportError:
    print('solution.md written; markdown-it-py not installed, solution.html not rebuilt'); sys.exit()
import html
out=MarkdownIt('commonmark').enable('table').render(txt)
toc=[]
def anchor(m):
    lev,t=m.group(1),m.group(2); i='s'+re.sub(r'[^0-9a-z]+','-',html.unescape(re.sub(r'<[^>]+>','',t)).lower()).strip('-')[:40]
    toc.append((int(lev),i,t)); return f'<h{lev} id="{i}">{t}</h{lev}>'
out=re.sub(r'<h([23])>(.*?)</h\1>',anchor,out,flags=re.S)
def subsup(h):
    """typeset _x _{..} ^x ^{..} as <sub>/<sup> (outside tags and code spans)"""
    word=re.compile(r'(out|in|max|xx|xy|yy)(?![a-zα-ω])|\d+')
    def conv(t):
        r='';i=0
        while i<len(t):
            ch=t[i]
            if ch in '_^' and i+1<len(t):
                tag='sub' if ch=='_' else 'sup'
                if t[i+1]=='{':
                    k=i+2;lev=1
                    while lev: lev+={'{':1,'}':-1}.get(t[k],0);k+=1
                    arg=conv(t[i+2:k-1])
                else:
                    m=word.match(t,i+1);k=m.end() if m else i+2
                    while k<len(t) and unicodedata.combining(t[k]): k+=1
                    arg=t[i+1:k]
                r+=f'<{tag}>{arg}</{tag}>';i=k
            else: r+=ch;i+=1
        return r
    seg=re.split(r'(<code>.*?</code>|<a href.*?</a>|<[^>]+>)',h,flags=re.S)
    return ''.join(x if x.startswith('<') else conv(x) for x in seg)
flat=lambda h: re.sub(r'[_^{}]','',html.unescape(re.sub(r'<[^>]+>','',re.sub(r'<code>.*?</code>','',h,flags=re.S))))
pre=out; out=subsup(out); assert flat(pre)==flat(out)
nocode=re.sub(r'<code>.*?</code>|<a href.*?</a>','',out,flags=re.S); print('left-over _ ^ in the typeset version:',re.findall(r'.{12}[_^].{6}',re.sub(r'<[^>]+>','',nocode)))
nav='<nav><b>Contents</b>'+''.join(f'<div style="margin-left:{(l-2)*1.5}em"><a href="#{i}">{t}</a></div>' for l,i,t in toc)+'</nav>\n'
out=out.replace('</h1>','</h1>\n'+nav,1)
css=('nav{font-size:.92em;border:1px solid #ccc;padding:.6em 1em;margin:1em 0}body{max-width:62em;margin:2em auto;padding:0 1em;font-family:"DejaVu Serif","STIX Two Text",Georgia,serif;line-height:1.5}'
 'sub,sup{font-size:.72em;line-height:0}table{border-collapse:collapse}td,th{border:1px solid #999;padding:.25em .5em;vertical-align:top}code{background:#f3f3f3}'
 'blockquote{border-left:4px solid #888;margin-left:0;padding-left:1em}img{max-width:100%}')
open(os.path.join(here,'solution.html'),'w',encoding='utf-8').write('<!doctype html><html lang="en"><head><meta charset="utf-8">'
 '<title>PC-014983: a topological modulus for local families</title><style>'+css+'</style></head><body>\n'+out+'\n</body></html>\n')
# self-check: no underscore is lost, every literal star survives
plain=html.unescape(re.sub(r'<[^>]+>','',pre))
srcp=re.sub(r'!\[[^\]]*\]\([^)]*\)','',src)
print('underscores source/rendered:',srcp.count('_'),plain.count('_'))
print('literal stars rendered:',plain.count('*'),' escaped in md:',txt.count('\\*'))
