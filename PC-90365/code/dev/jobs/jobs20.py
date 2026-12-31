W={'d':64,'h':96,'top':[256,128]};C='A1,A2,A3,O2,O3,S,K'
D=lambda s:(f'D1v5-w-s{s}',{'steps':8000,'kw':W,'classes':C+',V','family':'D','seed':s});Cc=lambda s:(f'C1v5-w-s{s}',{'steps':8000,'kw':W,'classes':C,'family':'C','seed':s})
JOBS=[D(1000),D(1001),D(1002),Cc(1000),Cc(1001),Cc(1002),('B-V5',{'steps':8000,'kw':W,'classes':'V','family':'B'})]
