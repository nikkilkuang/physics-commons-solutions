"""Check the physical orientations separately in the marked shortest-line height test."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path

from flint import arb, ctx

from audit_quotient_heat import Replay
from quotient_heat import MarkedSection, OUT
from quotient_heat_loss import PackingProof

BASE = OUT / "local_height"
RESULTS = BASE / "oriented"
DUAL_WITNESS = BASE / "section_1_73_64" / "10_5_6_7_2_0.065_0.13_2.0_68.3_witness.json"
PRIMAL_WITNESS = BASE / "section_0_145_128" / "10_5_6_7_2_0.07_0.1_4.0_68.3_witness.json"


def read(path):
    return json.loads(path.read_text())


def dyadic(value):
    value = Fraction(value)
    assert Fraction.from_float(float(value)) == value
    return float(value)


def get_witness(side, upper, fit, area, slack, step, degree, other, epsilon):
    source = DUAL_WITNESS if side else PRIMAL_WITNESS
    witness = read(source)
    spec = witness['parameters'].copy()
    if side:
        assert (Fraction(spec['lo']), Fraction(spec['hi']), Fraction(spec['other'])) == (
            Fraction(73, 64), Fraction(37, 32), Fraction(73, 64))
    else:
        assert Fraction(73,64)<upper<=Fraction(37,32)
        spec.update(lo=dyadic('73/64'), hi=dyadic(upper), other=dyadic(other))
    assert spec['objective'] == 'E3' and spec['orientation'] == side
    assert spec['local_ceiling'] and not spec['fibres']
    assert spec.get('local_energy', -1) == -1
    if fit:
        spec.update(step=step, margin=epsilon, goal=-68.82+slack)
        if degree==2:
            spec.update(heat=11,order=6,mixed=7,section=7)
        elif degree==0:
            spec.update(heat=9,order=4,mixed=5,section=6)
        m=MarkedSection('E3',side,spec['lo'],spec['hi'],spec['other'],spec['heat'],
                        spec['order'],spec['mixed'],spec['section'],spec['scales'],local_ceiling=True)
        m.polar.areas=m.polar.areas.clip(min=float(area))
        witness=m.fit(spec['step'],spec['sub'],spec['margin'],spec['goal'])
    return dict(witness,parameters=spec), source


def run(args):
    ctx.prec=184
    side=int(args.mode=='reciprocal')
    high=Fraction(37,32) if side else Fraction(args.upper)
    floor=Fraction(1) if side else Fraction(17,16)
    other=Fraction(73,64) if side else Fraction(37,32)
    cap=68.3 if side else 68.82
    w,src=get_witness(side,high,args.fit,floor,args.slack,args.step,args.degree,other,args.margin)
    if args.extend_previous:
        assert not side and not args.fit and args.reduced
        old=read(PRIMAL_WITNESS)['parameters']
        w['parameters']['lo']=old['lo']
        w['parameters']['other']=old['other']
        floor=Fraction(1);other=Fraction(old['other'])
    RESULTS.mkdir(exist_ok=True)
    tag=args.mode if side else f'primal_{high.numerator}_{high.denominator}_'+(
        f'fit_{args.degree}_{args.step}_{args.margin}_{args.slack}' if args.fit else 'transfer')
    if args.extend_previous:
        tag+='_adjacent'
    if args.reduced:
        tag+='_reduced'
    if args.depth!=10:
        tag+=f'_d{args.depth}'
    info=dict(source=str(src.relative_to(BASE)), source_sha256=sha256(src.read_bytes()).hexdigest(),
              parameters=w['parameters'], area_floor=str(floor), cap=cap, other_floor=str(other),
              fitted=args.fit)
    if args.fit:
        (RESULTS / (tag+'_witness.json')).write_text(json.dumps(w)+'\n')
        print('fit',tag,w.get('error',w.get('sampled_minimum')),flush=True)
    if 'error' in w or args.fit_only:
        return
    if args.reduced:
        from local_section_counts import ReducedPacking
        from audit_local_section_counts import CountReplay
        methods=[('primary',ReducedPacking),('second',CountReplay)]
    else:
        methods=[('primary',PackingProof),('second',Replay)]
    info['reduced_counts']=args.reduced
    for name, cls in methods:
        proof=cls(w)
        polar=proof if name=='primary' else proof.b
        assert polar.o==side and polar.qL==arb(w['parameters']['lo']) and polar.qH==arb(high.numerator)/high.denominator
        assert polar.flo[1-side]==arb(other.numerator)/other.denominator
        polar.ar=[max(q,arb(floor.numerator)/floor.denominator) for q in polar.ar]
        try:
            if args.extend_previous:
                result=(proof.run_losses(-cap,.000055,11) if name=='primary'
                        else proof.run(-cap,.000045,10,False))
            else:
                result=(proof.run_losses(-cap,.000045 if args.depth==10 else .00002,args.depth) if name=='primary'
                        else proof.run(-cap,.000045 if args.depth==10 else .000014,args.depth+1,False))
        except (ArithmeticError,AssertionError) as err:
            info[name]={'obstruction':repr(err)}
        else:
            info[name]=result
        print(name,tag,info[name].get('lower'),info[name].get('obstruction'),flush=True)
        if 'lower' not in info[name]:
            break
    info['closed']=all(k in info and 'lower' in info[k] and arb(info[k]['lower'])>-arb(str(cap))
                       for k in ('primary','second'))
    (RESULTS / (tag+'.json')).write_text(json.dumps(info,separators=(',',':'))+'\n')


if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('mode',choices=['reciprocal','primal'])
    ap.add_argument('--upper',default='585/512')
    ap.add_argument('--fit',action='store_true')
    ap.add_argument('--fit-only',action='store_true')
    ap.add_argument('--reduced',action='store_true')
    ap.add_argument('--extend-previous',action='store_true')
    ap.add_argument('--slack',type=float,default=.4)
    ap.add_argument('--step',type=float,default=.09)
    ap.add_argument('--degree',type=int,choices=[0,1,2],default=1)
    ap.add_argument('--margin',type=float,default=.07)
    ap.add_argument('--depth',type=int,default=10)
    run(ap.parse_args())
