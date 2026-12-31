W={'d':64,'h':96,'top':[256,128]};C='A1,A2,A3,O2,O3,S,K'
JOBS=[('C1v2-comp',{'steps':8000,'kw':{**W,'view':'comp'}}),
      ('C1v2-chain',{'steps':8000,'kw':W,'classes':C+',O2>A2,O2>K,O2>S,S>A2,S>K,A2>K','fitkw':{'pool':400000}}),
      ('C1v2-noclean',{'steps':8000,'kw':{**W,'clean':False}}),
      ('C1v2-w-long',{'steps':20000,'kw':W,'fitkw':{'rounds':4,'pool':600000}})]
