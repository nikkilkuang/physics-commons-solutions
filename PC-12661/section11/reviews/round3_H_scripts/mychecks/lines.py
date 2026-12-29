import re
p = open('/workspace/prior/package/proof.md').read().split('\n')
tag = {}
for i, l in enumerate(p, 1):
    for t in re.findall(r'\\tag\{([^}]*)\}', l): tag.setdefault(t, i)
for t in ('2.9','3.8','4.5','6.3','6.4','6.7','6.9','11.1','11.2','11.3','11.4','11.5','11.6','11.7','11.8','11.9','11.10','11.11','11.12','11.13','12.6','13.1','14.1'): print(t, tag.get(t))
m = open('/workspace/section11/map.md').read().split('\n')
n = len(p)
for i, l in enumerate(m, 1):
    for a in re.findall(r'l\. ([0-9][0-9, \-]*)', l):
        for x in re.findall(r'\d+', a):
            if not 1 <= int(x) <= n: print('out of range', i, x)
def show(k): print(k, p[k-1][:150])
for k in (808, 809, 1086, 1257, 1267, 1269, 1271, 1276, 1281, 1283, 1288, 1290, 1291, 1293, 1299, 1301, 1307, 1316, 1328, 1332, 1338, 1349, 1377, 1378, 1380, 1384, 1386, 1397, 1420, 1429, 1472, 1474, 1485, 1599): show(k)
