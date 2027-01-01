import json, sys
d = json.load(open(sys.argv[1]))
if isinstance(d, dict):
    print(d.get('title')); print(d.get('user',{}).get('login'), d.get('created_at'), d.get('state')); print([l['name'] for l in d.get('labels',[])]); print(d.get('body'))
else:
    for c in d: print('-----', c['user']['login'], c['created_at']); print(c['body'][:6000])
