#!/bin/bash
# text/p*.md -> solution.md -> solution.pdf   (pdf: pip install --user pypandoc_binary typst)
cd "$(dirname "$0")"
python3 - <<'PY'
d='text/'; t="\n\n".join(open(d+p,encoding='utf8').read().strip() for p in ('p0.md','p2.md','p3.md','p4.md','p5.md','p6.md','p7.md'))+"\n"
bad=[i for i,l in enumerate(t.split('\n'),1) if l.replace('$$','').count('$')%2 or l.count('$$')%2 and False]
assert not bad and t.count('$$')%2==0,bad
open('solution.md','w',encoding='utf8').write(t); print('solution.md',len(t))
PY
python3 code/build_pdf.py solution.md solution.pdf
