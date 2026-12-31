W={'d':64,'h':96,'top':[256,128]};C='A1,A2,A3,O2,O3,S,K'
JOBS=[('C1v2-w-s1001',{'steps':8000,'kw':W,'seed':1001}),('C1v2-w-s1002',{'steps':8000,'kw':W,'seed':1002}),
      ('D1v2-w',{'steps':8000,'kw':W,'classes':C+',V','family':'D'}),('B-V-w',{'steps':8000,'kw':W,'classes':'V','family':'B','fitkw':{'pool':1500000}})]
