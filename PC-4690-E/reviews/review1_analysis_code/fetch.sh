#!/bin/bash
cd scratch/review_v1/A/downloads/arxiv
for id in 1801.09806 1704.00029 1705.02432 0909.4107 2506.07660 1801.04325; do
  for kind in abs pdf; do
    out="${id}.${kind}"
    code=$(curl -sS -L -A "research-agent" -o "$out" -w "%{http_code}" "https://arxiv.org/${kind}/${id}")
    echo "$(date -u +%H:%M:%S) $kind $id $code $(stat -c %s "$out")"
    if [ "$code" = "429" ]; then sleep 65; else sleep 4; fi
  done
done
