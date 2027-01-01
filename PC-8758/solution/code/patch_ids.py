# one-off: let ana.py, aniso.py, ratios.py, blockexp.py accept string model ids such as 1p3
import re
p='./src/'
def sub(f,a,b):
    s=open(p+f).read(); assert a in s,(f,a); open(p+f,'w').write(s.replace(a,b))
sub('ana.py',"D,m=int(sys.argv[1]),int(sys.argv[2])","D,m=int(sys.argv[1]),sys.argv[2]")
sub('aniso.py',"D,m=int(sys.argv[1]),int(sys.argv[2])","D,m=int(sys.argv[1]),sys.argv[2]")
sub('ratios.py',"ms=[int(x) for x in sys.argv[2].split(',')]","ms=sys.argv[2].split(',')")
sub('blockexp.py',"ms=[int(x) for x in sys.argv[2].split(',')]","ms=sys.argv[2].split(',')")
