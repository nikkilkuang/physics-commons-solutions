# dependency graph of B8 (tables + sentence) and of 11.6: is there a cycle? order respected?
order=['data','delta','M','eps2_0','eps2','h','T','R1','R3','R','ja','gamma','eps1','kappa']
pos={'data':0,'delta':1,'M':1,'eps2':2,'h':1.5,'T':3,'R1':4,'R3':4,'R':4,'ja':5,'gamma':6,'eps1':7,'kappa':7}
dep={ # constant: set of what it may depend on (B8 table 2)
 'eps2_0':['data','delta','M'],'t*':['data','delta','M'],'Phi0':['data','delta','M'],'A0':['data','delta','M'],
 'C12':['data'],'T0':['data','delta','M','C12','h'],'C13':['data','delta','M'],'C14':['data','delta','M','C12','h'],
 'R*':['data','T','M','delta','eps2'],'C10n':['data','T','M','delta','R'],'R5':['data','delta','T'],
 'crudeC':['data'],'ja_tube':['data','R'],'ja_crude':['data','R','delta','M'],'ja_Aax':['data','R','delta','M','h'],
 'gamma0':['M','delta','R','ja'],'C62ii':['R','T','M','data'],
 # parameters: lower/upper bounds used in their choice (table 1)
 'eps2':['eps2_0','delta'],'T':['T0'],'R1':['R*','C10n','h','eps2','T','delta','M','data','R5'],'R3':['R1','C10n','h'],'R':['R3','eps2'],
 'ja':['ja_tube','ja_crude','ja_Aax'],'gamma':['gamma0','delta'],'eps1':['C62ii','h','R','T'],'kappa':['eps1','T'],'h':['data','delta'],'delta':[],'M':['delta']}
import sys
state={}; 
def dfs(v,path):
    if state.get(v)==2: return
    if state.get(v)==1: print('CYCLE',path+[v]); sys.exit()
    state[v]=1
    for u in dep.get(v,[]): dfs(u,path+[v])
    state[v]=2
for v in dep: dfs(v,[])
def allpar(v,seen=None):
    seen=set() if seen is None else seen
    for u in dep.get(v,[]):
        if u not in seen: seen.add(u); allpar(u,seen)
    return seen
ok=True
for p in pos:
    for u in allpar(p):
        if u in pos and pos[u]>pos[p]: ok=False; print('order violated:',p,'uses',u)
print('no cycle; order delta,M;eps2;T;R1,R3,R;ja;gamma;eps1 respected:',ok)
