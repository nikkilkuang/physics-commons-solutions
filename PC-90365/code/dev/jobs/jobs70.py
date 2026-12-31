W={'d':64,'h':96,'top':[256,128]};C='A1,A2,A3,O2,O3,S,K'
D=lambda s:(f'D1v7-w-s{s}',{'steps':8000,'kw':W,'classes':C+',V','family':'D','seed':s});Cc=lambda s:(f'C1v7-w-s{s}',{'steps':8000,'kw':W,'classes':C,'family':'C','seed':s})
L=lambda c:(f'LOCO7-{c}',{'_prog':'loco.py','cat':c,'gen':'v7'})
JOBS=[D(1000),D(1001),D(1002),('B-V7',{'steps':8000,'kw':W,'classes':'V','family':'B'}),Cc(1000),Cc(1001),Cc(1002),L('ZALL'),L('EMU'),L('3L'),L('COLL'),L('Z'),L('6J'),L('HMET'),L('HLEP'),L('HHT')]
