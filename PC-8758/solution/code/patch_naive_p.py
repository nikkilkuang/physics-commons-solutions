# one-off: naive.c gets an optional 9th argument = growth probability in eighths for scheme 0 (default 4/8)
s=open('./src/naive.c').read()
a="uint64_t sd=strtoull(v[8],0,10);"; assert a in s; s=s.replace(a,a+"int pe=c>9?atoi(v[9]):4;",1)
a="if(!left){r=nx();left=64;}int b=r&1;r>>=1;left--;if(!b)continue;"; assert a in s
s=s.replace(a,"if(!left){r=nx();left=21;}int b=(int)(r&7)<pe;r>>=3;left--;if(!b)continue;",1)
a='printf("naive D=%d m=%d L=%d scheme=%d n=%ld'; assert a in s; s=s.replace(a,'printf("naive p=%d/8 D=%d m=%d L=%d scheme=%d n=%ld',1).replace('v=%.6f\\n",D,m,L,sc,k,','v=%.6f\\n",pe,D,m,L,sc,k,',1)
open('./src/naive_p.c','w').write(s)
