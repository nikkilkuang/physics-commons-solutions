import sys, os, time
sys.path.insert(0, os.path.dirname(__file__))
import iv_box as I
t = time.time()
c, aux, rej, kinds = I.load_centres(sys.argv[1], sys.argv[2])
print('input centres verified', len(c), 'rejected', rej, 'aux kinds', kinds, 'aux verified', len(aux), round(time.time() - t, 1))
from collections import Counter
print(Counter(x.kind for x in c), Counter(x.kind for x in aux))
