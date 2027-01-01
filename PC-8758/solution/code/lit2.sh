#!/bin/bash
# gentle literature queries (arXiv API: one request per 4+ s), output to lit/novelty2.txt
cd ./lit
{
timeout 100 python3 ./src/arxiv_q.py 12 'all:KPZ AND submittedDate:[202612010000 TO 202701020000]'
sleep 4
timeout 100 python3 ./src/arxiv_q.py 12 'all:"Kardar-Parisi-Zhang" AND submittedDate:[202612010000 TO 202701020000]'
sleep 4
timeout 100 python3 ./src/arxiv_q.py 10 'all:"kinetic roughening" AND submittedDate:[202609010000 TO 202701020000]'
sleep 4
timeout 100 python3 ./src/arxiv_q.py 10 'all:"surface growth" AND all:"higher dimensions" AND submittedDate:[202501010000 TO 202701020000]'
sleep 4
timeout 100 python3 ./src/arxiv_q.py 10 'au:Schwartz AND au:Perlsman'
sleep 4
timeout 100 python3 ./src/arxiv_q.py 10 'au:Odor AND all:"d-mer"'
sleep 4
timeout 100 python3 ./src/arxiv_q.py 10 'au:Halpin-Healy AND all:KPZ'
} > novelty2.txt 2>&1
for d in 10.1103/PhysRevE.88.034102 10.1088/1742-5468/ac0f6f 10.1103/PhysRevE.94.062149 10.1103/PhysRevE.81.031112; do
  curl -sS -m 40 "https://api.semanticscholar.org/graph/v1/paper/DOI:$d?fields=title,year,abstract,externalIds" ; echo; sleep 4
done > s2_abstracts.txt 2>&1
curl -sS -m 40 "https://api.semanticscholar.org/graph/v1/paper/arXiv:2611.26166/citations?fields=title,year,externalIds" > s2_citers.txt 2>&1
curl -sS -m 40 -L -A "Mozilla/5.0" -o kim19_iop.html -w "%{http_code} %{size_download}\n" "https://iopscience.iop.org/article/10.1088/1742-5468/ab4e8c" > kim19_iop.code 2>&1
