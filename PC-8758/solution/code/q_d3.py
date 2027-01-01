# d=3 validation of the whole chain (code + fit) against published alpha(3) = 0.3135(15), 0.312(2)
z=1.687; out=[]; sd=51001
def job(m,L,s,K,n2,tmax,n,every,extra=''):
    global sd; b=int(5*L**z)+1; e=max(1,int(every*L**z))
    for i in range(n): out.append(f'1 | d3m{m}_L{L}_b{i} | bin3/rsos_d3m{m} -L {L} -s {s} -T 1 -M {L} -K {K} -n2 {n2} -burn {b} -n 100000000 -every {e} -seed {sd} -tmax {tmax} {extra} -o data/d3/d3m{m}_L{L}_b{i}.bin'); sd+=1
for m in (0,1):
    job(m,16,'2,2,2',3,12,100,2,1.5); job(m,24,'2,2,2',4,20,100,2,1.2); job(m,32,'4,4,4',5,30,100,4,1.0)
for m in (0,1): job(m,48,'4,4,4',7,64,150,8,0.8)
for m in (0,1): job(m,64,'4,4,4',9,100,210,16,0.7)
for m in (0,1): job(m,96,'8,8,4',12,200,300,16,0.6)
for m in (0,1): job(m,128,'8,8,8',16,300,540,16,0.6)
print('\n'.join(out))
