# zero-temperature directed polymer (noise uniform on 0..15), sizes of the published work (L<=32) and low modes: explains published values and third model for universality
out=[]; sd=61001
def job(d,L,s,M,K,n2,tmax,n,every=0.3):
    global sd; z={5:1.785,6:1.82}[d]; b=int(3*L**z)+1; e=max(1,int(every*L**z))
    for i in range(n): out.append(f'1 | dp{d}n0_L{L}_b{i} | bin2/dp_d{d} -L {L} -s {s} -T 1 -M {M} -K {K} -n2 {n2} -burn {b} -n 100000000 -every {e} -noise 0 -seed {sd} -tmax {tmax} -o data/d{d}/d{d}mdp0_L{L}_b{i}.bin'); sd+=1
job(5,8,'2,2,2,2,2',8,2,8,60,1); job(5,12,'2,2,2,2,2',12,3,12,150,1); job(5,16,'2,2,2,2,2',16,3,14,240,2); job(5,24,'2,2,2,2,2',24,4,16,420,4); job(5,32,'4,4,4,1,1',32,4,16,700,8)
job(6,8,'2,2,2,2,2,2',8,2,8,60,1); job(6,12,'2,2,2,2,2,2',12,2,8,240,2); job(6,16,'2,2,2,2,2,2',16,3,16,420,4); job(6,24,'2,2,2,2,2,2',12,2,24,900,10,0.4)
print('\n'.join(out))
