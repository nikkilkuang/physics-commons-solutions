# usage: mutate.py batch   -- applies one textual mutation at a time to a scratch copy, runs it, reports whether it stops with an error
import sys,os,subprocess,time
D='reviews/repro/scratch/mut'
M={
'alg1':[
 ('check_algebra.py','(1.1) sign of F',"F = -2*L*sp.prod([c-C[j] for j in range(3)])","F = 2*L*sp.prod([c-C[j] for j in range(3)])"),
 ('check_algebra.py','(2.5) sign in E_i',"(S(C[i])+d*C[i]*G.subs(c,C[i])))\nok(\"(2.5)","(S(C[i])-d*C[i]*G.subs(c,C[i])))\nok(\"(2.5)"),
 ('check_algebra.py','(2.7) sign of dH in S_q',"zero((S(c)+d*H-d*c*G)","zero((S(c)-d*H-d*c*G)"),
 ('check_algebra.py','(2.10) S_e: -F/2 -> +F/2',"Se=sp.expand(ec-c*G-F/2)","Se=sp.expand(ec-c*G+F/2)"),
 ('check_algebra.py','(2.11) X-1/2 -> X+1/2',"-((X-R(1,2))*F+ec))","-((X+R(1,2))*F+ec))"),
],
'alg2':[
 ('check_algebra.py','Lemma 6 sign',"+g0*(X*(1-X))**(k-1))/(X*(1-X))**(k-1))","-g0*(X*(1-X))**(k-1))/(X*(1-X))**(k-1))"),
 ('check_algebra.py','Lemma 8 l_iK_i+l_jK_j -> -',"Ki.subs(so)*Ls[i]+Kj.subs(so)*Ls[j]","Ki.subs(so)*Ls[i]-Kj.subs(so)*Ls[j]"),
 ('check_algebra.py','Lemma 10 minor: l1+l3 -> l1+l2',"(Ls[0]+Ls[2])*(Ls[1]+Ls[2])*L**3/","(Ls[0]+Ls[1])*(Ls[1]+Ls[2])*L**3/"),
 ('check_algebra.py','(3.2) line of incoming at S1: 3->2',"inc={'I':2,'S1':3,","inc={'I':2,'S1':2,"),
 ('check_algebra.py','(4.4) l3/l2 -> l3/l1',"((1-ka)*(l3/l2-1)*et","((1-ka)*(l3/l1-1)*et"),
],
'gap':[  # suspected blind spots
 ('check_algebra.py','GAP? Lemma 1 discriminant p1^2-4Lp2 -> p1^2+4Lp2',"disc=sp.expand(p1**2-4*L*p2)","disc=sp.expand(p1**2+4*L*p2)"),
 ('check_algebra.py','GAP? N_1..N_12: other complementary monomials possible (det value not asserted)',"if degs==[1,2,2] and W[:,list(cols)].det()!=0: sel=cols; break","if degs==[1,2,2] and W[:,list(cols)].det()!=0: sel=cols"),
],
'other':[
 ('check_example.py','(6.3) y-shift -18/19 -> +18/19',"k=sp.Rational(-18,19)*D","k=sp.Rational(18,19)*D"),
 ('check_example.py','(6.3) coefficient 26xy^2 -> 24xy^2',"Q=26*x*y**2","Q=24*x*y**2"),
 ('check_example.py','residue 3 -> 2 in the claim',"l=(3,1,4); L=8","l=(2,1,4); L=8"),
 ('check_three_parabolas.py','exchange names S1 and I',"X={(1,2,0):'M',(1,3,0):'S1',(2,3,0):'I'","X={(1,2,0):'M',(1,3,0):'I',(2,3,0):'S1'"),
 ('check_three_parabolas.py','exponent l_in/l_out inverted',"sp.simplify(-ev[inc]*l[out-1]-ev[out]*l[inc-1])","sp.simplify(-ev[inc]*l[inc-1]-ev[out]*l[out-1])"),
 ('check_T_combos.py','sign rule at p',"gt=(-s*(1 if i in(1,3) else -1))>0","gt=(s*(1 if i in(1,3) else -1))>0"),
 ('check_T_combos.py','sign rule at q',"gt=(s*(1 if i in(1,3) else -1))>0                            # N(1,c)","gt=(-s*(1 if i in(1,3) else -1))>0                            # N(1,c)"),
 ('check_T_combos.py','cyclic order at q reversed',"trip2=[tuple(ccw2[(a-k)%6]","trip2=[tuple(ccw2[(a+k)%6]"),
 ('check_melnikov.py','Lemma 6 sign of k_i',"pred=-4**k*Bf(k,k)","pred=4**k*Bf(k,k)"),
 ('check_melnikov.py','Lemma 6 exponent L/l_i -> L/l_i -1 in B',"Bf(k,k)/np","Bf(k-1,k-1)/np"),
 ('check_dulac.py','(4.1) proof: sign of B\'',"Bprime=sp.cancel(-g.subs(x,0)","Bprime=sp.cancel(g.subs(x,0)"),
 ('check_dulac.py','(4.1) proof: 1/(lam(lam+g)) -> 1/(lam+g)',"/(y*lam*(lam+g.subs(x,0))))","/(y*(lam+g.subs(x,0))))"),
],
'graph':[
 ('check_graph.py','cyclic order at S1: exchange two entries',"TABLE={'S1':['from I','to M','free in',\"to I'\"]","TABLE={'S1':['from I','free in','to M',\"to I'\"]"),
 ('check_graph.py','corner at I named f1 -> f23',"('to S1','from M'):'f1'","('to S1','from M'):'f23'"),
 ('check_graph.py','line of S2->I\': 1 -> 3',"('S2',\"I'\"):1,('M','I'):2","('S2',\"I'\"):3,('M','I'):2"),
 ('check_graph.py','walk (4.2): M and S2 exchanged',"walk42=min(cyc(['I','S1','M','I','S2',\"I'\"]))","walk42=min(cyc(['I','S1','S2','I','M',\"I'\"]))"),
 ('check_graph.py','Prop 6 (1): a wrong corner (S1: from I, to M)',"(('S1','to M','free in'),('M'","(('S1','from I','to M'),('M'"),
 ('check_graph.py','time reversal S1<->S2 replaced by identity on S',"'S1':'S2','S2':'S1','M'","'S1':'S1','S2':'S2','M'"),
],
}
env=dict(os.environ,TMPDIR='reviews/repro/scratch/ptmp')
for f,name,a,b in M[sys.argv[1]]:
    src=open('reviews/repro/solution/code/'+f,encoding='utf-8').read(); n=src.count(a)
    if n!=1: print('PATTERN COUNT',n,f,name); continue
    p=os.path.join(D,'mut_'+f); open(p,'w',encoding='utf-8').write(src.replace(a,b)); t=time.time()
    r=subprocess.run([sys.executable,p],capture_output=True,text=True,env=env,cwd=D,timeout=110)
    last=[l for l in (r.stderr or r.stdout).strip().split('\n')][-1][:110]; where=[l.strip() for l in r.stderr.split('\n') if ', line ' in l][-1:]
    print('%-28s %-62s exit %d (%.1f s)  %s  %s'%(f,name,r.returncode,time.time()-t,'CAUGHT' if r.returncode else '*** NOT CAUGHT ***',(where[0].split(', ',1)[1] if where else '')+' '+last),flush=True)
