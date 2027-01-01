# Count sections / remarks / equations in the GJ source, verify numbers used in solution.md
import re,sys
src=open('review_pack4/gj/S-Matrix_AG.tex').read()
# strip comments
src='\n'.join(re.sub(r'(?<!\\)%.*','',l) for l in src.split('\n'))
body=src[src.index(r'\begin{document}'):]
tok=re.compile(r'\\section\{|\\section\*\{|\\subsection\{|\\subsection\*\{|\\begin\{(align|equation|definition|remark|lemma|prop|conj|restatable|figure)\*?\}|\\setcounter\{definition\}\{(\d+)\}')
sec=0;sub=0;eq=0
cnt=dict(definition=0,remark=0,lemma=0,prop=0,conj=0,restatable=0,figure=0)
def label(txt):
    m=re.search(r'\\label\{([^}]*)\}',txt); return m.group(1) if m else ''
for m in tok.finditer(body):
    t=m.group(0); pos=m.end()
    if t.startswith(r'\section{'):
        sec+=1;sub=0;eq=0
        print(f'\n== Section {sec}: {body[pos:pos+60].splitlines()[0]}')
    elif t.startswith(r'\subsection{'):
        sub+=1
        print(f'  -- {sec}.{sub}: {body[pos:pos+70].splitlines()[0]}')
    elif t.startswith(r'\setcounter'):
        cnt['definition']=int(m.group(2))
    elif m.group(1) in('align','equation'):
        env=m.group(1); star='*' in t
        end=body.index('\\end{'+env+('*' if star else '')+'}',pos)
        chunk=body[pos:end]
        if star: continue
        # rows : split on \\ at top level (ignore those in inner environments such as array)
        inner=re.sub(r'\\begin\{array\}.*?\\end\{array\}','ARR',chunk,flags=re.S)
        rows=[r for r in re.split(r'\\\\(?:\[[^\]]*\])?',inner)]
        if rows and rows[-1].strip()=='' : rows=rows[:-1]
        nums=[]
        for r in rows:
            if r'\notag' in r or r'\nonumber' in r: continue
            eq+=1; nums.append(eq)
        if sec>=6: 
            first=' '.join(chunk.split())[:90]
            print(f'     eq ({sec}.{nums[0] if nums else "-"}..{nums[-1] if nums else "-"}) line {src[:src.index(r"\begin{document}")+m.start()].count(chr(10))+1} {label(chunk)} : {first}')
    elif m.group(1) in cnt:
        cnt[m.group(1)]+=1
        head=' '.join(body[pos:pos+140].split())
        print(f'     {m.group(1)} {cnt[m.group(1)]} : {head[:120]}')
