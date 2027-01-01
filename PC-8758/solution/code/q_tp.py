#!/usr/bin/env python3
"""polymers at T = 0, .04, .07, .10 (d=3) and 0, .05, .10, .15 (d=2) with common random numbers (Step T). seeds hashed in tpoly.c, all different"""
S={3:{16:(5,25,150,1),24:(6,36,600,1),32:(7,49,600,3),48:(8,64,900,4)},2:{16:(7,49,60,1),24:(10,100,60,1),32:(12,144,120,1),48:(12,144,300,1),64:(12,144,600,1)}}
A={3:('0,.04,.07,.10','t00,t04,t07,t10'),2:('0,.05,.10,.15','t00,t05,t10,t15')}; z={2:1.6131,3:1.695}; j=0
for D in (3,2):
    for L in sorted(S[D],reverse=True):
        K,n2,sec,n=S[D][L]; u=L**z[D]; ev=max(2,int(.12*u)); 
        for i in range(n): j+=1; print(f"1 | tp{D}_L{L}_b{i} | bin3/tp_d{D} -L {L} -T {A[D][0]} -tag {A[D][1]} -K {K} -n2 {n2} -burn {int(4*u)} -every {ev} -n 100000000 -tmax {sec} -seed {501000+j} -o data/tp/d{D}m%s_L{L}_b{i}.bin")
