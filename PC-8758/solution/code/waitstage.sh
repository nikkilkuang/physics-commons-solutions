#!/bin/bash
# waitstage.sh PREFIX : returns when every queued job whose tag starts with PREFIX is done, when a job fails, or when the queue runner is gone
J=./data/jobs.txt; G=./data/jobs.log; n0=$(grep -c "DONE .* rc=[1-9-]" $G)
while true; do
  want=$(grep -v '^#' $J | awk -F'|' '{gsub(/ /,"",$2); print $2}' | grep -c "^$1"); have=$(grep " DONE $1" $G | awk '{print $4}' | sort -u | wc -l)
  bad=$(grep -c "DONE .* rc=[1-9-]" $G)
  if [ "$bad" -gt "$n0" ]; then echo "FAILURE"; grep "DONE .* rc=[1-9-]" $G | tail -3; exit 1; fi
  if ! pgrep -f jobq.py >/dev/null; then echo "queue runner not running"; exit 1; fi
  if [ "$have" -ge "$want" ]; then echo "$1: $have of $want done"; date -u; exit 0; fi
  sleep 5
done
