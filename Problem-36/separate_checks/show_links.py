import json, sys
import numpy as np
r = json.load(open(sys.argv[1])); L = r['link']; Lk = np.array(L['Lk_rounded'])
print('max deviation of Gauss integral from an integer', L['max_dev_from_integer'])
lab = ['g%dc%d' % (g, i + 1) for g in range(4) for i in range(4)]
print('      ' + ' '.join('%5s' % l for l in lab))
for a in range(16): print('%5s ' % lab[a] + ' '.join('%5d' % Lk[a, b] for b in range(16)))
giants = [g * 4 + i for g in range(4) for i in (0, 1)]
print('linked giant pairs', sum(1 for x in range(8) for y in range(x + 1, 8) if Lk[giants[x], giants[y]] != 0), 'of 28')
twins = [g * 4 + i for g in range(4) for i in (2, 3)]
print('sum |Lk| over rows of the twin coils', int(np.abs(Lk[twins]).sum()))
print('Gauss integral with the inner m=0 curve of the plasma', L['linked_with_plasma_inner_curve'])
print('winding number about the z axis', L['winding_about_z'])
