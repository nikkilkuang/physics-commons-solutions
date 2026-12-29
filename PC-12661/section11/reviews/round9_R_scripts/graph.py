# Dependency graph of all constants/thresholds, as extracted from the PROOFS (not from the tables of B8).
# edge X <- [things X depends on].  "data" is the root.
dep={
 "n0":["data"],
 "delta,M":["n0"],"h":["delta,M"],            # h_n<=n^-3, C h small for n>=n0(data)
 "lam1":["delta,M"],"E1":["data"],
 "cI":["data"],"C15":["data"],"C_errR":["data","C15"],"C_erreps":["data"],
 "C1":["data"],"C2":["data","delta,M","E1"],"C3":["C15"],
 "eps2_0":["cI","delta,M","C3","lam1"],
 "A0":["C1","C2","cI","delta,M","eps2_0"],"C4":["C1","C2","A0","delta,M"],"c5":["cI","delta,M","C4"],
 "t*":["A0","c5"],"Phi0":["C1","C2","A0"],
 "eps2":["eps2_0","delta,M"],
 "C_116":["data","C_errR"],                    # constants in (11.6), (6.4), 11.3, 6.2(ii) after smallness
 "C12":["data","C_116","n0"],
 "C13":["data","lam1","A0","delta,M","t*"],
 "eta":["data","h"],"C14":["C13","delta,M","C12","eta"],"h'":["eta","C14","h"],
 "M'":["C12","h'"],"T0":["M'","Phi0","t*","delta,M","h'"],
 "T":["T0"],
 "R*":["data","T","delta,M","lam1","eps2"],
 "C10n":["data","T","delta,M","E1"],
 "R1":["R*","C10n","h","eps2","T","delta,M","lam1","C15","C_errR"],
 "R3":["R1","C10n","h"],"R":["R3","eps2"],
 "C_62ii":["data","R","T","delta,M"],
 "eps1_thr":["C_62ii","h","C_erreps"],          # threshold, independent of j_a and gamma
 "tube":["data","R"],
 "crude":["R","lam1","eps1_thr"],               # E<=C(1+R) for j_a>=j_a(R,lam1), eps1<=eps1_thr
 "j_a":["R","lam1","h","crude","tube"],
 "gamma0":["delta,M","R","j_a"],"gamma":["gamma0","n0"],
 "eps1":["eps1_thr","gamma"],"kappa":["eps1","T"],
 "C*":["kappa","gamma","j_a","R","T"],"C(K0)":["C*"],"C_R":["R"],
 # optional
 "R5":["data","delta,M","T"],
}
order=[];state={}
def visit(x,st):
    if x=="data": return
    if state.get(x)==2: return
    if state.get(x)==1: raise SystemExit("CYCLE: "+" -> ".join(st+[x]))
    state[x]=1
    for y in dep[x]: visit(y,st+[x])
    state[x]=2; order.append(x)
for x in dep: visit(x,[])
print("acyclic; a linear extension:"); print("  "+" ; ".join(order))
stage={"delta,M":1,"eps2":2,"h":2.5,"T":3,"R1":4,"R3":4.1,"R":4.2,"j_a":5,"gamma":6,"eps1":7,"kappa":7.1}
def anc(x,seen=None):
    seen=set() if seen is None else seen
    for y in dep.get(x,[]):
        if y not in seen: seen.add(y); anc(y,seen)
    return seen
for x,s in stage.items():
    late=[y for y in anc(x) if y in stage and stage[y]>s]
    print("%-8s depends on parameters %s %s"%(x,sorted([y for y in anc(x) if y in stage],key=stage.get),"LATER: "+str(late) if late else "ok"))
for x in ["Phi0","A0","t*","C12","C13","C14","T0","R*","C10n","C_62ii","eps1_thr"]:
    print("%-8s <- %s"%(x,sorted([y for y in anc(x) if y in stage],key=stage.get)))
# negative control: if the eps1 threshold needed j_a
dep["eps1_thr"].append("j_a"); state.clear(); order.clear()
try:
    for x in dep: visit(x,[])
    print("control: no cycle?!")
except SystemExit as e: print("control:",e)
