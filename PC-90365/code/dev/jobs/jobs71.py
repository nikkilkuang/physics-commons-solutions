W={'d':64,'h':96,'top':[256,128]};C='A1,A2,A3,O2,O3,S,K'
T='D1v7-w-s1000+D1v7-w-s1001+D1v7-w-s1002'
JOBS=[('S10k7-i-logo',{'_prog':'distill_dev.py','teacher':T,'kw':{'d':16,'h':28,'top':[36,24],'use':'ljp'},'fitkw':{'steps':20000,'rounds':5},'weights':'group','logo':1,'note':'chosen student on v7 (group-equal weights), with the four leave-one-group-out students'})]
JOBS+=[(f'D1v7-fresh-s{s}',{'steps':8000,'kw':W,'classes':C+',V','family':'D-check','seed':s,'fresh':1,'note':'rotated split (fit h<65, held out 65-94): check of the selected recipe, no choice depends on it'}) for s in (1000,1001,1002)]
