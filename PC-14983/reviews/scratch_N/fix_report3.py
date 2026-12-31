import subprocess,re
p='reviews/R15_complete_v11.md'
s=open(p,encoding='utf-8').read()
now=subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()
a="Referee: a model different from the author and from the earlier referees. "
assert s.count(a)==1
s=s.replace(a,"Referee: Claude Opus 5.6. According to the brief, the author and all earlier referees were instances of one other model; I cannot check this. ")
b="sections 1 to 6.2 of the text were read twice."
assert s.count(b)==1
s=s.replace(b,"sections 1 to 6.2 of the text were read twice (both times by me, so the second reading is not an independent check).")
s,k=re.subn(r'04:27-\d\d:\d\d UTC',f'04:27-{now} UTC',s); assert k==1
open(p,'w',encoding='utf-8').write(s)
