#!/bin/bash
# one request every 5 s; sources of the Dec 2026 companion papers, for a check of "static"
cd sources
for id in 2612.45148 2612.45232 2610.10425 2610.18219 2610.29882; do
  mkdir -p src_$id x_$id
  curl -sSL --max-time 60 -A "research-agent/1.0" "https://export.arxiv.org/e-print/$id" -o src_$id/src.bin -w "$id %{http_code} %{size_download}\n"
  if tar -tzf src_$id/src.bin >/dev/null 2>&1; then tar -xzf src_$id/src.bin -C x_$id --no-same-owner; else gunzip -c < src_$id/src.bin > x_$id/main.tex 2>/dev/null; fi
  sleep 5
done; echo DONE
