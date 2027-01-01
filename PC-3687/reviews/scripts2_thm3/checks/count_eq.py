import re,sys
tex=open('review_pack2/gj/S-Matrix_AG.tex').read()
tex=re.sub(r'(?<!\\)%.*','',tex)
body=tex[tex.index(r'\begin{document}'):]
# walk through the text
pat=re.compile(r'\\section\{(?P<sec>[^}]*)\}|\\subsection\{(?P<sub>[^}]*)\}|\\begin\{(?P<env>align|equation|eqnarray|gather)\}(?P<body>.*?)\\end\{(?P=env)\}|\\begin\{(?P<rem>remark|definition|lemma|prop|conj|thm|restatable|figure)\}|\\setcounter\{(?P<sc>\w+)\}\{(?P<sv>\d+)\}',re.S)
sec=sub=eq=0; cnt={}
def rows(b):
    # split at top level \\ (ignoring those inside \begin{array}..\end{array})
    out=[];depth=0;cur='';i=0
    while i<len(b):
        if b.startswith(r'\begin{',i): depth+=1
        if b.startswith(r'\end{',i): depth-=1
        if b.startswith(r'\\',i) and depth==0: out.append(cur);cur='';i+=2;continue
        cur+=b[i]; i+=1
    out.append(cur); return [r for r in out if r.strip()]
for m in pat.finditer(body):
    if m['sec'] is not None: sec+=1;sub=0;eq=0;print("=== Section",sec,m['sec'])
    elif m['sub'] is not None: sub+=1;print("  --",f"{sec}.{sub}",m['sub'])
    elif m['env']:
        for r in rows(m['body']):
            if 'notag' in r or 'nonumber' in r: continue
            eq+=1
            if sec==6 or 'label' in r: print(f"     ({sec}.{eq})",re.sub(r'\s+',' ',r.strip())[:110])
    elif m['rem']:
        k=m['rem']; k='thm' if k=='restatable' else k; cnt[k]=cnt.get(k,0)+1
        print(f"     {k} {cnt[k]}  (Sec {sec}.{sub})", re.sub(r'\s+',' ',body[m.end():m.end()+90]))
    elif m['sc']: cnt[m['sc']]=int(m['sv'])
