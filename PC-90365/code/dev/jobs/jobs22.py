W={'d':64,'h':96,'top':[256,128]};C='A1,A2,A3,O2,O3,S,K'
JOBS=[(f'D1v5-fresh-s{s}',{'steps':8000,'kw':W,'classes':C+',V','family':'D-check','seed':s,'fresh':1,'note':'rotated split (fit h<65, held out 65-94): unbiased check of the selected recipe, no choice depends on it'}) for s in (1000,1001,1002)]
