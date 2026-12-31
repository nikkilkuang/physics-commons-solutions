W={'d':64,'h':96,'top':[256,128]};C='A1,A2,A3,O2,O3,S,K,V'
JOBS=[('D1v3-w-half',{'steps':8000,'kw':W,'classes':C,'family':'D','fitfrac':0.5,'note':'learning curve: random half of FIT'}),
      ('D1v3-w-nostrat',{'steps':8000,'kw':W,'classes':C,'family':'D','fitkw':{'strat':0.0},'note':'ablation: no importance sampling of rare multiplicities'}),
      ('D1v3-w-quarter',{'steps':8000,'kw':W,'classes':C,'family':'D','fitfrac':0.25,'note':'learning curve: random quarter of FIT'})]
