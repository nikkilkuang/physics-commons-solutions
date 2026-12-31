W={'d':64,'h':96,'top':[256,128]};C='A1,A2,A3,O2,O3,S,K'
D=lambda s:(f'D1v6-w-s{s}',{'steps':8000,'kw':W,'classes':C+',V','family':'D','seed':s});Cc=lambda s:(f'C1v6-w-s{s}',{'steps':8000,'kw':W,'classes':C,'family':'C','seed':s})
L=lambda c,g='v6':(f'LOCO6-{c}' if g=='v6' else f'LOCO5-{c}',{'_prog':'loco.py','cat':c,'gen':g})
JOBS=[D(1000),D(1001),D(1002),('B-V6',{'steps':8000,'kw':W,'classes':'V','family':'B'}),L('ZALL'),Cc(1000),Cc(1001),Cc(1002),L('ZALL','v5'),L('COLL'),L('EMU'),L('3L'),L('6J'),L('Z'),L('HMET'),L('HLEP'),L('HHT')]
