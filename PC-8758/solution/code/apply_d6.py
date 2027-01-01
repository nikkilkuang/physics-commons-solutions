#!/usr/bin/env python3
"""puts the d = 6 result into the texts (after headline_d6.json, onepw row 6, bslopetab row 6 exist). usage: apply_d6.py prelim | reviewed
 prelim: numbers with the remark that no referee has seen them, claim for d = 6 still 'none yet'. every replacement must match exactly once, otherwise nothing is written"""
import sys,shutil,os
S='./solution/'; mode=sys.argv[1]; new={}
def edit(p,pairs):
    s=new.get(p) or open(p).read()
    for a,b in pairs:
        if s.count(a)!=1: raise SystemExit(f'{p}: {s.count(a)} matches for: {a[:80]}')
        s=s.replace(a,b)
    new[p]=s
if mode=='prelim':
    for q in ('main/m7_d6_new.md','main/m7_text.txt','s8_d6_new.md','main/readme6.txt','main/status6.txt','main/fig6.txt','main/point6.txt'):
        if 'CHECK' in open(S+q).read(): raise SystemExit(f'{q} still contains CHECK')
    row='| 6 | 0.1667 | 0.197(8) (two sources) | not finished | not finished | - (32) |'
    nrow='| 6 (not yet reviewed) | 0.1667 | 0.197(8) (two sources) | **@@N:d6.k05_03.alpha:3@@ +- @@N:d6.k05_03.err:3@@** | @@N:d6.protocol.alpha:3@@ +- @@N:d6.protocol.err:3@@ | L <= @@LMAX6@@ (32) |'
    edit(S+'statement.md',[(row,nrow),('6. **d = 6: no statement yet.**',open(S+'main/point6.txt').read().rstrip())])
    edit(S+'README_template.md',[(row,nrow),('- **The answer depends on the size of an isotropic correction that decays',open(S+'main/readme6.txt').read().rstrip()+'\n- **The answer depends on the size of an isotropic correction that decays')])
    edit(S+'status_template.json',[(' d=6: tonight.",',open(S+'main/status6.txt').read().rstrip()+'",')])
    edit(S+'main/m3_fit.md',[('- **All measured local exponents lie below 1/d.** They rise','- **At d = 4 and 5 all measured local exponents lie below 1/d.** They rise'),('- **A value of alpha above 1/d can therefore only come from the extrapolation to k = 0.**',open(S+'main/fig6.txt').read().rstrip()+'\n- **So at d = 4 and 5 a value of alpha above 1/d can only come from the extrapolation to k = 0.**'),('the tables of sections 5 and 6 contain rows','the tables of sections 5 to 7 contain rows')])
    new[S+'main/m7_d6.md']=open(S+'main/m7_d6_new.md').read(); new[S+'s8_d6.md']=open(S+'s8_d6_new.md').read()
    edit('./src/refresh.sh',[('python3 src/figure_local.py 4:24 5:16 &','python3 src/figure_local.py 4:24 5:16 6:12 &')])
elif mode=='reviewed': # after a fresh-context review has accepted the d = 6 section
    edit(S+'statement.md',[('**Claim: partial result for d = 4 and d = 5; none yet for d = 6.**','**Claim: partial result for d = 4, 5 and 6.**'),('| 6 (not yet reviewed) |','| 6 |'),('This is the weakest of the three cases, and no referee has seen it yet.**','This is the weakest of the three cases.**'),('**In short:** at d = 4 and d = 5 the stationary data','**In short:** at d = 4, 5 and 6 the stationary data'),('All local exponents measured directly between neighbouring sizes, averaged over directions, lie below 1/d (figure in section 3), so a value above 1/d can only come from the extrapolation to infinite size.','At d = 4 and 5 all local exponents measured directly between neighbouring sizes, averaged over directions, lie below 1/d (figure in section 3), so a value above 1/d can only come from the extrapolation to infinite size.')])
    edit(S+'README_template.md',[('Claim: partial result for d = 4 and d = 5; none yet for d = 6.**','Claim: partial result for d = 4, 5 and 6.**'),('| 6 (not yet reviewed) |','| 6 |'),('- **d = 6 (not yet reviewed, the weakest case):**','- **d = 6 (the weakest case):**')])
    edit(S+'status_template.json',[('Partial result for d=4 and d=5 (d=6: none yet);','Partial result for d=4, 5 and 6;'),(' d=6 (not yet reviewed, claim there: none yet): alpha(6)',' d=6 (the weakest case): alpha(6)')])
else: raise SystemExit('mode?')
b='./data/an/texts_apply_d6_'+os.popen('date -u +%H%M').read().strip(); os.makedirs(b,exist_ok=True)
for p,s in new.items():
    if os.path.exists(p): shutil.copy2(p,b+'/'+p.replace('./','').replace('/','__'))
    open(p,'w').write(s); print('written',p)
