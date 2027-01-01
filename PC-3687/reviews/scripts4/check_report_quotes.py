# every "..." quotation in the report must occur verbatim (up to white space) in solution.md, task.md or the tex source
import re
norm=lambda x: re.sub(r'\s+',' ',x)
rep=open('reviews/review4_changes.md').read()
sol=norm(open('review_pack4/solution.md').read())
task=norm(open('review_pack4/task.md').read())
tex=norm(open('review_pack4/gj/S-Matrix_AG.tex').read())
plain=lambda x: norm(x.replace('*',''))
qs=re.findall(r'"([^"]+)"',rep)
for q in qs:
    qn=norm(q)
    where=[n for n,t in (('sol',sol),('task',task),('tex',tex)) if qn in t]
    if not where:
        where=[n+'~' for n,t in (('sol',sol),('task',task),('tex',tex)) if plain(qn) in plain(t)]
    print(where if where else 'NOT FOUND', '|', qn[:230])
