"""Render solution.md with markdown-it-py (CommonMark + tables, close to GitHub's renderer) and list every <em>/<strong> span,
to find math symbols (v*, alpha_*, ...) that are misread as emphasis.  Usage: render_check.py in.md [out.html]"""
import sys,re,html
from markdown_it import MarkdownIt
src=open(sys.argv[1],encoding='utf-8').read()
md=MarkdownIt('commonmark').enable('table')
out=md.render(src)
spans=re.findall(r'<(em|strong)>(.*?)</\1>',out,re.S)
from collections import Counter
c=Counter()
for t,s in spans:
    c[(t,re.sub(r'\s+',' ',s)[:90])]+=1
for (t,s),n in sorted(c.items()): print(n,t,'|',s)
if len(sys.argv)>2:
    css='body{max-width:60em;margin:2em auto;padding:0 1em;font-family:"DejaVu Serif",Georgia,serif;line-height:1.5}table{border-collapse:collapse}td,th{border:1px solid #999;padding:.25em .5em;vertical-align:top}code{background:#f3f3f3}blockquote{border-left:4px solid #888;margin-left:0;padding-left:1em}img{max-width:100%}'
    open(sys.argv[2],'w',encoding='utf-8').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>PC-014983 solution</title><style>'+css+'</style></head><body>\n'+out+'\n</body></html>\n')
