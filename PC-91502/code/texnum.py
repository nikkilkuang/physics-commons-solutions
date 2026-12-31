# usage: python3 -I texnum.py file.tex ; prints theorem-like environments and equation labels with their numbers (section-wise counters read from the preamble)
import re,sys
t=open(sys.argv[1],encoding='utf8',errors='replace').read()
pre,body=t.split('\\begin{document}',1)
print('\n'.join(l for l in pre.split('\n') if 'newtheorem' in l or 'numberwithin' in l))
sec=sub=0; th=0; eq=0; out=[]
tok=re.compile(r'\\section\{|\\subsection\{|\\begin\{(theorem|lemma|proposition|corollary|definition|remark|assumption)\}|\\begin\{(equation|align|gather|multline)\}|\\end\{(equation|align|gather|multline)\}|\\label\{([^}]*)\}|\\notag|\\nonumber|\\\\')
inside=None; pend=None; lab={}; depth=0
i=0
for m in tok.finditer(body):
    s=m.group(0)
    if s.startswith('\\section{'): sec+=1; sub=0; th=0; eq=0; last=('sec',str(sec))
    elif s.startswith('\\subsection{'): sub+=1; last=('sub','%d.%d'%(sec,sub))
    elif m.group(1): th+=1; last=(m.group(1),'%d.%d'%(sec,th)); out.append((m.group(1),'%d.%d'%(sec,th),''))
    elif m.group(2): inside=m.group(2); eq+=1; last=('eq','%d.%d'%(sec,eq)); 
    elif m.group(3): inside=None
    elif m.group(4): lab[m.group(4)]=last if (inside or not last[0]=='eq') else last; out.append(('label',last[0]+' '+last[1],m.group(4)))
    elif s in ('\\notag','\\nonumber') and inside in('align','gather'): eq-=1
    elif s=='\\\\' and inside in('align','gather'): eq+=1; last=('eq','%d.%d'%(sec,eq))
for o in out: 
    if o[0]=='label': print(o)
