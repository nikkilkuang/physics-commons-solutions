# strict leave-one-group-out for family D: the network itself never sees the left-out group
W={'d':64,'h':96,'top':[256,128]};A='A1,A2,A3';O='O2,O3'
JOBS=[('D1v3-w-xADD',{'steps':8000,'kw':W,'classes':f'{O},S,K,V','family':'D','note':'strict LOGO: trained without ADD'}),
      ('D1v3-w-xOVERLAY',{'steps':8000,'kw':W,'classes':f'{A},S,K,V','family':'D','note':'strict LOGO: trained without OVERLAY'}),
      ('D1v3-w-xSWAP',{'steps':8000,'kw':W,'classes':f'{A},{O},K,V','family':'D','note':'strict LOGO: trained without SWAP'}),
      ('D1v3-w-xSCRAMBLE',{'steps':8000,'kw':W,'classes':f'{A},{O},S,V','family':'D','note':'strict LOGO: trained without SCRAMBLE'})]
