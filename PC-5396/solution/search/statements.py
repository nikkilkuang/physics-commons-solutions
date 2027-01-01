"""Finds an exact certificate for each of the six inequalities and for every relation displayed in the proofs of ../solution.md, sections 5.2-5.4.
The formulas are read from solution.md (`code font`) with the small parser below, which translates them to Python expressions; ../verify.py reads
the same formulas with a different parser and re-checks every certificate.  Writes ../data/inequalities.json and ../data/handproofs.json.
usage: python3 statements.py [processes]"""
import json,os,re,sys
from multiprocessing import Pool
from copyproof import prove,mk,bits
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(HERE,'..','data'); ABC='ABCDE'
class E(dict):
    """linear expression in the entropies: {mask: coefficient}"""
    def __add__(s,o): return E({k:v for k in {*s,*o} if (v:=s.get(k,0)+o.get(k,0))})
    def __mul__(s,c): return E({k:v*c for k,v in s.items() if v*c})
    __rmul__=__mul__
    def __neg__(s): return s*-1
    def __sub__(s,o): return s+(-o)
class Env:
    def __init__(s,letters): s.set={c:[i+1] for i,c in enumerate(letters)}; s.name={}; s.steps=[]; s.n=len(letters); s.gen=set()
    def st(s,t,j):
        out=[]
        for x in re.findall('[A-Z][₁-₅]?',t or ''): out+=s.set[x+'·₁₂'[j] if x in s.gen else x]
        return mk(out)
    def atom(s,t,j):
        X,Y,Z=re.fullmatch(r'.\((.*?)(?:;(.*?))?(?:\|(.*))?\)',t).groups(); X,Z=s.st(X,j),s.st(Z,j); h=lambda m:E({m:1} if m else {})
        return h(X|Z)-h(Z) if Y is None else h(X|Z)+h(s.st(Y,j)|Z)-h(X|s.st(Y,j)|Z)-h(Z)
    def value(s,t,j=0):
        names='|'.join(sorted(map(re.escape,s.name),key=len,reverse=True)) or '$^'; code=''; prev=''
        for x in re.findall(r'[Ih]\([^()]*\)|%s|\d+|j|[()\[\]+−]'%names,t):
            kind='a' if x[0] in 'Ih' and len(x)>3 and x not in s.name else 'n' if x in s.name else x if x in '()[]+−' else 'c'
            if kind in 'an([' and prev and prev in 'c)]': code+='*'
            code+={'a':'A(%r)'%x,'n':'N(%r)'%x,'[':'(',']':')','−':'-','c':x}.get(kind,kind); prev=kind
        v=eval(code,{'A':lambda x:s.atom(x,j),'N':lambda x:s.value(s.name[x]),'j':j}); assert v==0 or isinstance(v,E); return v or E()
    def define(s,x,y):
        new=[z.strip() for z in x.split(',')]; m=re.fullmatch(r'(?:copy|i\.i\.d\. copies) of (\S+) over (\S+)',y)
        if m:
            s.steps.append({'A':bits(s.st(m[1],0)),'D':bits(s.st(m[2],0)),'k':len(new)})
            for z in new: s.n+=1; s.set[z]=[s.n]
        elif y==x+'_j': s.gen.add(x)
        elif y[:2] in ('I(','h('): s.name[x]=y
        else: s.set[x]=bits(s.st(y,0))
def spans(body): return [' '.join(x.split()) for x in re.findall('`([^`]+)`',body)]
def relations(env,f):
    """[(text, j, REL, expression that must be >= 0 or = 0)]"""
    f=f.replace(' ',''); p=re.split('([≤≥=])',f); g=f
    for x in env.name: g=g.replace(x,'')
    js=(1,2) if 'j' in g or any(re.search(x+'(?![₁-₅])',g) for x in env.gen) else (0,); out=[]
    for j in js:
        for k in range(0,len(p)-2,2): L,R=env.value(p[k],j),env.value(p[k+2],j); out.append((p[k]+p[k+1]+p[k+2],j,p[k+1],L-R if p[k+1]=='≥' else R-L))
    return out
def job(t):
    n0,steps,(text,j,rel,d)=t
    if not d: return {'relation':text,'j':j,'identity':True}
    c=prove(d,steps,n0,shannon=rel!='=')
    return None if c is None else {'relation':text,'j':j,**{k:c[k] for k in ('scale','shannon','iso','ind')}}
if __name__=='__main__':
    md=open(os.path.join(HERE,'..','solution.md'),encoding='utf-8').read(); sec=lambda k:re.search(r'^### %s .*?(?=^##)'%re.escape(k),md,re.S|re.M)[0]; ineq=[]; hand={}
    env=Env('ABCD'); body=sec('5.1')
    for x in spans(body):
        if x.startswith('Ing :='): env.define(*x.split(' := '))
    main=[(n,re.search(r'\*\*%s\*\*: `([^`]+)`'%n,body)[1],4,steps) for n,steps in (('ZY',[{'A':[1],'D':[2,3],'k':1}]),('E1',[{'A':[1],'D':[2,3],'k':2}]),('E2',[{'A':[3],'D':[1,2],'k':2}]))]
    main=[(n,t,k,s,relations(env,t)[0][3]) for n,t,k,s in main]; todo=[]; where=[]
    for name,k in (('J','5.2'),('F','5.3'),('C','5.4')):
        env=Env(ABC); body=sec(k); F=spans(body)
        for x in F:
            if ':=' in x: env.define(*x.split(' := '))
        R=[r for x in F if ':=' not in x for r in relations(env,x)]; main.append((name,re.search(r'\*\*%s\.\*\* `([^`]+)`'%name,body)[1],5,env.steps,R[0][3])); hand[name]={'copy_steps':env.steps,'total_variables':env.n,'relations':[]}
        for r in {(r[0],r[1]):r for r in R}.values(): todo.append((5,env.steps,r)); where.append(name)
        print('%s: %d displayed relations (counted for j=1 and j=2), %d of them identities'%(name,len(R),sum(not r[3] for r in R)))
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 8) as P: res=P.map(job,todo,chunksize=2)
    bad=[(w,t[2][0],t[2][1]) for w,t,c in zip(where,todo,res) if c is None]
    if bad: raise SystemExit('NOT PROVED: %s'%bad)
    for w,c in zip(where,res): hand[w]['relations'].append(c)
    for n,t,k,s,d in main:
        c=prove(d,s,k); assert c and max(d)<1<<k; ineq.append({'name':n,'text':t,'variables':k,'coefficients':[[bits(S),v] for S,v in sorted(d.items(),key=lambda t:(len(bits(t[0])),bits(t[0])))],**c})
        print('%-3s %d terms, %d Shannon terms (sum %d), %d copy equalities'%(n,len(d),len(c['shannon']),sum(t[3] for t in c['shannon']),len(c['iso'])+len(c['ind'])))
    json.dump(ineq,open(os.path.join(DATA,'inequalities.json'),'w'),indent=1); json.dump(hand,open(os.path.join(DATA,'handproofs.json'),'w'),indent=0); print('%d different relations written, %d of them identities'%(len(res),sum('identity' in c for c in res)))
