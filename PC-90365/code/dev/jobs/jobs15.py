T='D1v3-w+D1v3-w-s1001+D1v3-w-s1002'
q=lambda kw,**f:{'_prog':'distill_dev.py','teacher':T,'kw':kw,'fitkw':f}
JOBS=[('S10k-h',q({'d':16,'h':28,'top':[44],'use':'ljp'},steps=20000,rounds=5)),('S10k-i',q({'d':16,'h':28,'top':[36,24],'use':'ljp'},steps=20000,rounds=5))]
