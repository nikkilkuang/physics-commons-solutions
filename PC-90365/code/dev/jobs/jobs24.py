import runpy
T='D1v5-w-s1000+D1v5-w-s1001+D1v5-w-s1002'
JOBS=[('S10k5-i-logo',{'_prog':'distill_dev.py','teacher':T,'kw':{'d':16,'h':28,'top':[36,24],'use':'ljp'},'fitkw':{'steps':20000,'rounds':5},'logo':1,'note':'chosen student on v5, with the four leave-one-group-out students'})]+[j for j in runpy.run_path('jobs22.py')['JOBS'] if j[0].endswith('s1002')]
