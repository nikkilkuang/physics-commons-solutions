"""Search the sources that were added at the end of the review for configurations with finite symmetry, more than two holes,
absence of Killing fields, multi-black-hole statements. Data only."""
import re,sys,pathlib
pat=re.compile(r'(polygon|polyhedr|platonic|dihedral|finite (symmetry )?group|non-?axi-?symmetric|without (any )?(axial |rotational )?symmetr|no Killing|Killing (vector )?fields?[^.]{0,60}(only|no other)|multiple black hole|multi-black|more than (one|two) (black|horizon|component|boundary)|several black holes|central configuration|equilibri)',re.I)
for p in sys.argv[1:]:
    t=pathlib.Path(p).read_text(encoding='utf-8',errors='replace')
    print('##',p.split('/sources/')[-1])
    last=-9
    for m in pat.finditer(t):
        l=t.count('\n',0,m.start())+1
        if l-last<3: continue
        last=l; print('  l.%d: %s'%(l,re.sub(r'\s+',' ',t[max(0,m.start()-110):m.end()+170])))
