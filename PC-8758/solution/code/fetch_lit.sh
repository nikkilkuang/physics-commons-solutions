#!/bin/bash
# gentle arXiv downloads: one request every 4 s
cd ./lit
for id in cond-mat/0005105 1405.0974 1603.08457 2212.03847 1707.05693 1012.5963 2404.19516 2603.02000 2607.28106; do
 f=$(echo $id | tr '/' '_'); [ -s $f.pdf ] || curl -sS -m 60 -L -A "research-script/1.0" -o $f.pdf https://arxiv.org/pdf/$id -w "$id %{http_code} %{size_download}\n"; sleep 4
 python3 -W ignore -I ./src/pdf2txt.py $f.pdf > $f.txt 2>/dev/null; done
