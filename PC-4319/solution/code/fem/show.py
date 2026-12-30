"""Table of the results written by lambda_test.py.  Usage: show.py file..."""
import sys, json
rows = []
for f in sys.argv[1:]:
    txt = open(f).read(); r = [l for l in txt.split('\n') if 'RESULT ' in l]
    if r: rows.append(json.loads(r[0].split('RESULT ')[1]))
    elif 'Error' in txt or 'Traceback' in txt: print('FAILED:', f, txt.strip().split('\n')[-1][:150])
print('config  p      m      s     ne    computed c_*lambda/(16 pi D), one value per hole     s-s^-2   -gamma/(A D)  difference  iterations  |u|max   |W|_L2')
for d in sorted(rows, key=lambda d: (d['config'], d['order'], -d['m'], d['s'])):
    L = d['L']; print(f"{d['config']:7s} {d['order']} {d['m']:.0e} {d['s']:5.2f} {d['ne']:6d}   " + ' '.join(f'{v:+.4f}' for v in L) + ' '*(9*(3-len(L))) + f"                    {d['leading']:+.4f}   {d['gamma_form']:+.4f}     {sum(L)/len(L)-d['gamma_form']:+.4f}      {d['its']}       {d['u_max']:.1e}  {d['W']:.1e}")
