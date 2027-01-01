"""conical defects of the last states of S9 (and S20 for comparison) with the authors' function axesS"""
import sys,os; W='reviews/review5b_scripts/work/solution/code'; sys.path.insert(0,W); os.chdir(W)
from saturnsolve import loadS,axesS
import json
D='scratch/review5/solution/data/'
for t in ('S9','S20'):
    r=loadS(D+'start/%s.npz'%t); print(t,'(%.4f,%.4f)'%(r.kap,r.O1),'axesS:',['%.1e'%v for v in axesS(r)])
    R=json.load(open(D+'rows_saturns.json'))['rows'][t]; print('   rows of this run:',[(round(q['kap'],3),round(q['O1'],4),round(q['ratio'],3),'axes' in q) for q in R])
