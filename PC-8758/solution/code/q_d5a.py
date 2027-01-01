# d=5 production part A: alias-free L=24 (M=24) and L=32 (M=32), single-thread jobs, models m=1 and m=0
z=1.785; out=['16 | bench_c | python3 src/bench_lay.py c']; sd=20001
def job(m,L,s,M,K,n2,tmax,tag,every,extra=''):
    global sd; b=int(5*L**z); e=max(1,int(every*L**z)); out.append(f'1 | {tag} | bin3/rsos_d5m{m} -L {L} -s {s} -T 1 -M {M} -K {K} -n2 {n2} -burn {b} -n 100000000 -every {e} -seed {sd} -tmax {tmax} {extra} -o data/d5/{tag}.bin'); sd+=1
for i in range(16): job(1,32,'4,8,8,2,1',32,4,16,1150,f'd5m1_L32_b{i}',0.8,'-tb 4 -tw 8')
for i in range(16): job(0,32,'4,8,8,2,1',32,4,16,760,f'd5m0_L32_b{i}',0.8,'-tb 4 -tw 8')
for i in range(8): job(1,24,'2,4,4,4,4',24,4,16,880,f'd5m1_L24_b{i}',0.8)
for i in range(8): job(0,24,'2,4,4,4,4',24,4,16,880,f'd5m0_L24_b{i}',0.8)
print('\n'.join(out))
