"""Fit with explicit adverse-mass slack for the first remaining local-minimum systole bin."""
import argparse
from fractions import Fraction
import json
from time import perf_counter

from flint import ctx

from audit_quotient_heat import Replay
from quotient_heat import MarkedSection, OUT
from quotient_heat_loss import PackingProof


def case(i, den, side, cap, proposals):
    lo, hi = (i/den, (i+1)/den)
    assert Fraction(i,den)>=Fraction(9,8) and Fraction(i+1,den)<=Fraction(91,64)
    base=OUT/'local_height'/f'section_{side}_{i}_{den}'
    base.mkdir(exist_ok=True)
    for heat, order, mixed, sec, ts, step, margin, slack in proposals:
        tag='_'.join(map(str,(heat,order,mixed,sec,len(ts),step,margin,slack,cap)))
        wfile=base/(tag+'_witness.json'); result=base/(tag+'_result.json')
        if result.exists():
            old=json.loads(result.read_text())
            if old['closed']:return old
            continue
        ctx.prec=184; start=perf_counter()
        trial=-cap+slack
        params=dict(objective='E3',orientation=side,lo=lo,hi=hi,other=lo,heat=heat,order=order,
                    mixed=mixed,section=sec,scales=ts,step=step,sub=4,margin=margin,goal=trial,
                    fibres=False,local_ceiling=True)
        if wfile.exists():w=json.loads(wfile.read_text())
        else:
            m=MarkedSection('E3',side,lo,hi,lo,heat,order,mixed,sec,ts,local_ceiling=True)
            w=m.fit(step,4,margin,trial)
            w['parameters']=params
            wfile.write_text(json.dumps(w)+'\n')
        assert w['parameters']==params
        r=dict(source=wfile.name,cap=cap,closed=False)
        print('proposal',tag,w.get('sampled_minimum'),w.get('error',''),flush=True)
        if 'error' not in w:
            try:
                a=PackingProof(w).run_losses(-cap,.000045,10)
                b=Replay(w).run(-cap,.000045,11,False)
                assert min(a['lower'],b['lower'])> -cap
                r.update(closed=True,primary=a,independent=b,upper=-min(a['lower'],b['lower']))
            except (ArithmeticError,AssertionError) as exc:r['obstruction']=repr(exc)
        else:r['obstruction']=w['error']
        r['seconds']=perf_counter()-start
        result.write_text(json.dumps(r,separators=(',',':'))+'\n')
        print('result',i,den,side,r['closed'],r.get('upper'),r.get('obstruction'),round(r['seconds'],1),flush=True)
        if r['closed']:return r
    return None


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('i',type=int);p.add_argument('den',type=int);p.add_argument('side',type=int,choices=(0,1))
    p.add_argument('--cap',type=float,default=68.30)
    args=p.parse_args()
    recipes=[
        (10,5,6,7,[1.,1.25],.070,.10,4.0),
        (11,6,7,7,[1.,1.25],.055,.30,2.3),
        (12,6,7,8,[1.,1.2,1.4],.05,.40,1.4),
    ]
    case(args.i,args.den,args.side,args.cap,recipes)
