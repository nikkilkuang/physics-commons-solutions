import subprocess,re
p='reviews/review8_firstlaw.md'; s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
R("With S, J₁, J₂ fixed, Φ of the record ring would have to be too large by 73 % before S>S*; every other ring needs more, and for no Saturn is S>S* even with Φ=0.","With S, J₁, J₂ fixed, S>S* would need a true Φ below 0.27 of the value used at the record ring, and a still smaller one at every other ring; for no Saturn is S>S* even with Φ=0.")
R("with S, J₁, J₂ fixed, S would exceed S*_K only if Φ were too large by 73 % or more for the rings (73 % at the record ring), and for no Saturn even with Φ=0.\"","with S, J₁, J₂ fixed, S would exceed S*_K only if the true Φ were less than 0.27 of the value used (record ring; for all other rings the factor is smaller still), and for no Saturn even with Φ=0.\"")
R("I solved S*(E−(1−x)Φ, J₁, J₂)=S for x for all 2371 solutions,","I solved S*(E−(1−x)Φ, J₁, J₂)=S for x (x = true Φ divided by the value used) for all 2371 solutions,")
R("so the 4·10⁻³ are mostly interpolation.","so part of the 4·10⁻³ is interpolation error. I cannot separate the rest: the solutions of (1.12,1.25) between κ=0.8 and 1.2 have z=0.01–0.02, and an error of S of some 0.1–1 % there would have a similar effect.")
R("Estimated error of S/S* from Φ on all these lines: below 0.001, against a margin of 0.5.","The change of S/S* that corresponds to these defects is below 0.001, against a margin of 0.5.")
s=re.sub(r"end 2027-01-01 \d\d:\d\d:\d\d UTC","end "+subprocess.run(['date','-u','+%Y-%m-%d %H:%M:%S'],capture_output=True,text=True).stdout.strip()+" UTC",s,count=1)
open(p,'w').write(s)
