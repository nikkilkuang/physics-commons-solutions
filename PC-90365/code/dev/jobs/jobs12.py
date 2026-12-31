T='D1v3-w+D1v3-w-s1001+D1v3-w-s1002'
q=lambda kw,**f:{'_prog':'distill_dev.py','teacher':T,'kw':kw,'fitkw':f}
JOBS=[('S10k-c',q({'d':12,'h':24,'top':[32,24]})),
      ('S10k-d',q({'d':16,'h':28,'top':[44],'use':'ljp'})),
      ('S10k-e',q({'d':10,'h':24,'top':[40,24]})),
      ('S10k-b',q({'d':16,'h':24,'top':[38]},steps=20000,rounds=5))]
