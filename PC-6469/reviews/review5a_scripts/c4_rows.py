import json,numpy as np
D='scratch/review5/solution/data/'
R=json.load(open(D+'rows_rings.json')); print(type(R), (list(R)[:5] if isinstance(R,dict) else len(R)))
def show(x,n=0):
    if isinstance(x,dict): print({k:(v if not isinstance(v,(list,dict)) else type(v).__name__+str(len(v))) for k,v in list(x.items())[:30]})
    elif isinstance(x,list): print('list',len(x)); show(x[0]) if x else None
    else: print(x)
if isinstance(R,dict):
    for k in list(R)[:3]: print(k); show(R[k])
else: show(R[0])
Sx=json.load(open(D+'rows_saturns.json')); print(type(Sx), (list(Sx)[:5] if isinstance(Sx,dict) else len(Sx)))
if isinstance(Sx,dict):
    for k in list(Sx)[:3]: print(k); show(Sx[k])
else: show(Sx[0])
