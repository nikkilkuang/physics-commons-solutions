import subprocess, sys
p='/workspace/reviews/round6_O.md'
s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
rep("the three reviewed files had not changed at 09:57.","the three reviewed files had not changed at 10:00.")
rep("**C2 (COSMETIC). Two details.**","**C2 (COSMETIC). Three details.**")
rep('Write "Lemmas B.1 and B.7; B5, Step 2".\n','Write "Lemmas B.1 and B.7; B5, Step 2".\n* *Hilbert\'s nineteenth problem*, for De Giorgi\'s theorem: the article calls the theorem an a priori estimate, but it states only that $u$ is Hölder continuous, not on what the constants depend. Proposition B.6′(d) (convergence of $v_j$) needs the uniform estimate. One clause would do.\n')
rep("each of them states what (a) says. The remarks","each of them states what (a) says (for De Giorgi's theorem see C2). The remarks")
t=subprocess.run(['date','-u','+%Y-%m-%d %H:%M UTC'],capture_output=True,text=True).stdout.strip()
s=s.rstrip('\n')+f"\n\nFinished {t}.\n\nEND OF REPORT\n"
open(p,'w',encoding='utf-8').write(s)
