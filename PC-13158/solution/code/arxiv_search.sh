#!/bin/bash
# usage: arxiv_search.sh "<query>" outfile max ; keeps >=4 s spacing between requests (arXiv rule: 3 s)
curl -sG -m 60 "https://export.arxiv.org/api/query" --data-urlencode "search_query=$1" -d "start=0&max_results=$3&sortBy=submittedDate&sortOrder=descending" -o "$2" -w "HTTP %{http_code}\n"
python3 -I - "$2" <<'P'
import sys,re
t=open(sys.argv[1],encoding='utf8').read()
print('==',sys.argv[1],'total',re.findall(r'totalResults[^>]*>(\d+)',t))
for e in re.findall(r'<entry>(.*?)</entry>',t,re.S):
    i=re.search(r'<id>(.*?)</id>',e).group(1); ti=re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1)); p=re.search(r'<published>(.*?)</published>',e).group(1)[:10]
    print(p,i.replace('http://arxiv.org/abs/',''),ti)
P
sleep 4
