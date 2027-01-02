"""Integer pivot cover for both orientations of an all-height third-weight minimum."""
from fractions import Fraction as Q
import json
from pathlib import Path

from frame_length_bounds import D, check, hi, lo

OUT = Path(__file__).resolve().parent / 'data/local_frames'
FLOOR = Q(73, 64)
CEILING = Q(14523, 10000)
AREA = Q(17, 16)


def root():
    lower = [FLOOR*Q(3,4)**j for j in range(5)]
    upper = [min(CEILING,Q(4,3)**4/FLOOR)] + [Q(4,3)**(4-j)/FLOOR for j in range(1,5)]
    return ([lo(v.numerator,v.denominator) for v in lower],
            [hi(v.numerator,v.denominator) for v in upper])


def cover(caps):
    a = AREA**2
    thresholds = [(v.numerator,v.denominator) for v in caps]
    return check(specific=thresholds,root=root(),area_squared=(a.numerator,a.denominator))


if __name__ == '__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('caps',nargs='*',type=Q,default=[])
    p.add_argument('--save',action='store_true')
    args=p.parse_args()
    caps = args.caps or list(map(Q,['1.453','53/32','7/4','29/16','11/6']))
    assert len(caps) == 5 and all(v>0 for v in caps)
    z=cover(caps)
    print(z,flush=True)
    if args.save:
        assert not z.get('unresolved')
        OUT.mkdir(exist_ok=True)
        (OUT/'integer_lift.json').write_text(json.dumps(z,indent=2)+'\n')
