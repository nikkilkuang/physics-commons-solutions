from hp import *
import pickle, math
rule={'IS1':('S1M',"S1I'"),'IS2':("S2I'",None),"M'S2":(None,"S2I'"),'S1M':('MI',None),"I'M'":(None,"M'S2"),
      "I'I":('IS2','IS1'),'MI':('IS1','IS2'),"S2I'":("I'I","I'M'"),"S1I'":("I'M'","I'I")}
pred={}
for a,(L,Rr) in rule.items():
    for s,b in (('L',L),('R',Rr)):
        if b: pred.setdefault(b,[]).append(a)
def job2(args):
    name,l,al,start,sg,refs,n,eta=args
    p,q=field(l,al); a,y=start; out=[]; t0=time.time()
    line={'S1M':0,"S1I'":0,"S2I'":0,'MI':1,"I'I":1,"I'M'":1,'IS1':2,'IS2':2,"M'S2":2}
    for _ in range(n):
        if time.time()-t0>45: out.append('time'); break
        tg=[t for t in (rule[a] if sg==1 else pred[a]) if t]
        b,yy,k=follow(p,q,a,y,tg,sg)
        if b is None or b=='max': out.append((b,k)); break
        a,y=b,yy; dist=left(a)*(y-refs[a]); lev=-l[line[a]]*gmpy2.log(abs(dist))/eta
        out.append((a,'L' if dist>0 else 'R',round(float(lev),3)))
    return name,out
if __name__=='__main__':
    tag=sys.argv[1]; st=pickle.load(open('state_%s.pkl'%tag,'rb')); l=[mpfr(s) for s in st['l']]; al=[mpfr(s) for s in st['al']]; eta=mpfr(st['eta'])
    import hp_solve as hs
    with Pool(4) as pool:
        out,inn=hs.gaps(pool,l,al)
        # reference orbits: E on S2I', I'I, IS1 ; E1 ; E2 on MI, IS2 ; E3 on S1I', I'M' ; E4
        p,q=field(l,al); e1=follow(p,q,"S2I'",out["S2I'"],["I'I","I'M'"]); assert e1[0]=="I'I"
        e2=follow(p,q,"MI",out["MI"],["IS1","IS2"]); assert e2[0]=='IS2'
        e3=follow(p,q,"S1I'",out["S1I'"],["I'I","I'M'"]); assert e3[0]=="I'M'"
        refs={"S2I'":out["S2I'"],"I'I":e1[1],'IS1':inn['IS1'],'S1M':out['S1M'],'MI':out['MI'],'IS2':inn['IS2'],"S1I'":out["S1I'"],"I'M'":inn["I'M'"],"M'S2":out["M'S2"]}
        eE=follow(p,q,"I'I",e1[1],['IS1','IS2']); print("E lands on IS1:",eE[0],'miss %.2e'%float(eE[1]-inn['IS1']),' E2 miss %.2e'%float(e2[1]-inn['IS2']),' E3 miss %.2e'%float(e3[1]-inn["I'M'"]),' E1 miss %.2e'%float(out['S1M']-inn['S1M']),' E4 miss %.2e'%float(out["M'S2"]-inn["M'S2"]))
        n=int(sys.argv[2])
        J=[('w  (forward)',l,al,('IS1',out['IS1']),1,refs,n,eta),('w2 (forward)',l,al,('IS2',out['IS2']),1,refs,n,eta),
           ("w' (backward)",l,al,("S2I'",inn["S2I'"]),-1,refs,n,eta),("w2'(backward)",l,al,("S1I'",inn["S1I'"]),-1,refs,n,eta)]
        for name,o in pool.imap(job2,J): print(name,o)
