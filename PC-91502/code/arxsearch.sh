#!/bin/bash
# sequential arXiv API queries, 6 s apart (arXiv rule: at most one request every 3 s). On any status other than 200 the script waits 90 s before the next request and stops after the 3rd failure.
# usage: arxsearch.sh outdir   (queries that already have a non-empty answer in outdir are skipped)
out=$1; i=0; fail=0
base="https://export.arxiv.org/api/query?sortBy=submittedDate&sortOrder=descending&max_results=40&search_query="
for q in 'abs:%22inverse+scattering%22+AND+abs:%22plane+wave%22' 'abs:%22far-field+pattern%22' 'abs:nonuniqueness+AND+abs:scattering' 'abs:%22Schiffer%22' 'abs:%22non-scattering%22' 'abs:%22far-field%22+AND+abs:%22inclusions%22' 'abs:%22inverse+medium%22+AND+abs:scattering' 'abs:%22single+incident%22' 'abs:%22transmission+eigenvalue%22' 'au:%22Wu+Chengyu%22' 'au:%22Yang+Jiaqing%22' 'abs:%22far-field%22+AND+abs:%22three%22+AND+abs:%22domains%22'; do
  i=$((i+1)); if grep -qs "<feed" "$out/n$i.xml"; then continue; fi
  c=$(curl -s -A "arxiv-query-script" --max-time 40 -o "$out/n$i.xml" "$base$q" -w "%{http_code}"); echo "$(date -u +%H:%M:%S) n$i $c"
  if [ "$c" != 200 ]; then rm -f "$out/n$i.xml"; fail=$((fail+1)); if [ $fail -ge 3 ]; then echo "stopped after 3 failures"; exit 1; fi; sleep 90; else sleep 6; fi
done
