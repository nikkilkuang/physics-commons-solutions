W={'d':64,'h':96,'top':[256,128]};C='A1,A2,A3,O2,O3,S,K'
JOBS=[('B-V3',{'steps':8000,'kw':W,'classes':'V','family':'B','fitkw':{'pool':700000}}),
      ('C1v3-chain',{'steps':8000,'kw':W,'classes':C+',O2>A2,O2>K,O2>S,S>A2,S>K,A2>K','fitkw':{'pool':300000}})]
