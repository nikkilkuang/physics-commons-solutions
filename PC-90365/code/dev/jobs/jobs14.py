T='D1v3-w+D1v3-w-s1001+D1v3-w-s1002'
q=lambda kw,**f:{'_prog':'distill_dev.py','teacher':T,'kw':kw,'fitkw':f}
JOBS=[('S10k-f',q({'d':12,'h':20,'top':[40,32]})),('S10k-g',q({'d':12,'h':24,'top':[32,20,16]}))]
