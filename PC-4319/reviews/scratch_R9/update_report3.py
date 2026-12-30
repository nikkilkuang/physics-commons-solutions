import subprocess
P='reviews/R9_credits.md'
t=open(P,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
rep('The only relevant places are [McC, p. 3 and Remark 5.18] and Dias et al., tex l. 216.','The only relevant places are [McC, p. 3 and Remark 5.18], Dias et al., tex l. 216, and the remarks on the speculation of 1984 (F16, point 7).')
rep("about p_a is at most the right side, by Newton's theorem on spherical shells. Numerically","about p_a is at most the right side, by Newton's theorem on spherical shells, and if it is equal, W is not constant on this sphere. Numerically")
now=subprocess.run(['date','-u'],capture_output=True,text=True).stdout.strip()
rep('@@TIME@@ (report finished;',now+' (report finished;')
assert '@@' not in t
open(P,'w',encoding='utf-8').write(t); print(t.split('\n')[0])
