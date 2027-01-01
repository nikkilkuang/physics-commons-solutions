# third model (m=3) at d=3: size of the change of the isotropic correction between d=2 and d=3 for a model with larger steps. seeds: steps of 4099 (rule: independent runs differ by more than 512)
z=1.687; out=[]; sd=40000003
def job(m,L,s,K,n2,tmax,n,every):
    global sd; b=int(5*L**z)+1; e=max(1,int(every*L**z))
    for i in range(n): out.append(f'1 | d3m{m}_L{L}_b{i} | bin3/rsos_d3m{m} -L {L} -s {s} -T 1 -M {L} -K {K} -n2 {n2} -burn {b} -n 100000000 -every {e} -seed {sd} -tmax {tmax}  -o data/d3/d3m{m}_L{L}_b{i}.bin'); sd+=4099
job(3,24,'2,2,2',4,20,100,2,1.2); job(3,32,'4,4,4',5,30,100,4,1.0); job(3,48,'4,4,4',7,64,150,8,0.8); job(3,64,'4,4,4',9,100,180,16,0.7); job(3,96,'8,8,4',12,200,240,16,0.6)
print('\n'.join(out))
