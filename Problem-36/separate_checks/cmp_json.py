import json, sys
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
def walk(x, y, path=""):
    if isinstance(x, dict):
        ks = set(x) | set(y)
        for k in sorted(ks):
            if k not in x or k not in y:
                print("KEY MISSING", path + "/" + k); continue
            walk(x[k], y[k], path + "/" + k)
    elif isinstance(x, list):
        if len(x) != len(y): print("LEN", path); return
        for i, (u, v) in enumerate(zip(x, y)): walk(u, v, f"{path}[{i}]")
    else:
        if x != y: print("DIFF", path, repr(x), repr(y))
walk(a, b)
print("done")
