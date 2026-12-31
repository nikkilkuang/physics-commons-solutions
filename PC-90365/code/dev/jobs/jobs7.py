W={'d':64,'h':96,'top':[256,128]};C='A1,A2,A3,O2,O3,S,K'
JOBS=[('C1v3-w',{'steps':8000,'kw':W}),('C1v3-noclean',{'steps':8000,'kw':{**W,'clean':False}}),
      ('D1v3-w',{'steps':8000,'kw':W,'classes':C+',V','family':'D'}),
      ('C1v3-w-long',{'steps':20000,'kw':W,'fitkw':{'rounds':4,'pool':600000}}),
      ('C2v3',{'net':'mp','steps':8000})]
