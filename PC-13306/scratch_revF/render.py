# own rendering check: does the rendered Markdown show every symbol of the formulas?
import re,sys,html
from markdown_it import MarkdownIt
from collections import Counter
for f in ('solution/solution.md','README.md','notes_M1.md'):
    raw=open(f,encoding='utf8').read()
    md=MarkdownIt('commonmark').enable('table'); toks=md.parse(raw)
    vis=[]; emph=[]; links=[]
    def walk(ts):
        for t in ts:
            if t.type=='inline':
                st=[]
                for c in t.children:
                    if c.type in('text','code_inline'): vis.append(c.content); 
                    if c.type=='em_open': st.append(len(vis))
                    if c.type=='em_close': emph.append(''.join(vis[st.pop():]))
                    if c.type=='link_open': links.append(dict(c.attrs or {}).get('href'))
                    if c.type in('softbreak','hardbreak'): vis.append(' ')
                vis.append('\n')
            elif t.type in('fence','code_block'): vis.append(t.content+'\n')
    walk(toks); V=''.join(vis)
    und=re.sub(r'\\([_*\\|~`])',r'\1',raw)
    strip=lambda s:re.sub(r'[\s]','',s)
    cr,cv=Counter(strip(und)),Counter(strip(V)); d={k:(cr[k],cv[k]) for k in cr if cr[k]!=cv[k]}
    print(f.split('/')[-1],'| symbols whose count differs raw/rendered:',d)
    print('   backslashes left in rendered text:',V.count('\\'),' links:',len(links),[l for l in links if not l.startswith('http')][:5])
    print('   emphasised passages with formula characters:',[e for e in emph if re.search(r'[=∫∂_^{}|≤≥]',e)][:15])
