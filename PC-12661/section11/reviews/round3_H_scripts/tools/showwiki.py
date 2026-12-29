import json,sys
for f in sys.argv[1:]:
    d=json.load(open(f,encoding='utf8'))
    for k,p in d['query']['pages'].items():
        print('=====',p.get('title')); print(p.get('extract','(none)')[:4200])
