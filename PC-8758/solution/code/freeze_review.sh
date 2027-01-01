#!/bin/bash
# frozen copy of the texts, tables and programs for a referee, in a NEW directory. usage: freeze_review.sh reviews/NAME   (stops if the directory exists; nothing is deleted or overwritten)
cd .; D=$1; [ -z "$D" ] && { echo "directory?"; exit 1; }; [ -e "$D" ] && { echo "$D exists"; exit 1; }
mkdir -p "$D"/code "$D"/tables "$D"/an && cp -p solution/solution.md solution/appendix.md README.md status.json plan.md log.md "$D"/ && cp -p solution/*.png "$D"/ && cp -rp solution/tables/. "$D"/tables/ && cp -p src/*.py src/*.c src/*.sh src/*.md src/*.txt "$D"/code/ 2>/dev/null
cp -p data/an/pred_* data/jobs.log "$D"/an/ 2>/dev/null
date -u +"frozen %Y-%m-%d %H:%M:%S UTC" | tee "$D"/FROZEN.txt; find "$D" -type f | wc -l; du -sh "$D"
