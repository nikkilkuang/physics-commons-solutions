import sys; sys.path.insert(0,'./src'); import forecast3; from forecast3 import forecast
forecast3.U[(6,0)][64]=1100.; forecast3.U[(4,0)][192]=27.; T='iw,i2,i4,cw,c4'.split(','); P={'iw':.1,'i4':.05,'c4':.3}
def pr(D,km,n,s): r=[tuple(float(y) if i==2 else int(y) for i,y in enumerate(x.split(':'))) for x in s.split(',')]; a,_=forecast(D,km,r,T,prior=P); print(f'd={D} k<={km} {n:34s} hours {sum(x[2] for x in r):.1f}  total error {a:.5f}',flush=True)
B6='0:12:.02,1:12:.02,0:16:.06,1:16:.06,0:24:.33,1:24:.42,0:32:1,1:32:1.4,0:48:3'
B5='0:16:.05,1:16:.05,0:24:.12,1:24:.12,0:32:.2,1:32:.3,0:48:.5,1:48:.5,0:64:1,1:64:1.2'
B4='0:24:.02,1:24:.02,0:32:.02,1:32:.02,0:48:.08,1:48:.08,0:64:.17,1:64:.2,0:96:.42,1:96:.5,0:128:1,1:128:1'
D=int(sys.argv[1])
if D==6:
    for km in (.8,1.0): pr(6,km,'plan',B6); pr(6,km,'+48 m1 3h',B6+',1:48:3'); pr(6,km,'+64 m0 4h',B6+',0:64:4'); pr(6,km,'+32 double',B6.replace('0:32:1,1:32:1.4','0:32:2,1:32:2.8'))
if D==5:
    for km in (.6,.8): pr(5,km,'plan',B5); pr(5,km,'+96 m0 2.5h',B5+',0:96:2.5'); pr(5,km,'+64 double',B5.replace('0:64:1,1:64:1.2','0:64:2,1:64:2.4')); pr(5,km,'+48 double',B5.replace('0:48:.5,1:48:.5','0:48:1,1:48:1'))
if D==4:
    for km in (.6,.8): pr(4,km,'plan',B4); pr(4,km,'+192 m0 2h',B4+',0:192:2'); pr(4,km,'+128 double',B4.replace('0:128:1,1:128:1','0:128:2,1:128:2')); pr(4,km,'96 double',B4.replace('0:96:.42,1:96:.5','0:96:.84,1:96:1'))
