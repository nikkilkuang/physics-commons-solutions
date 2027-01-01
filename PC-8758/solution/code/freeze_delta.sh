#!/bin/bash
# frozen copy for the short second check: freeze_review.sh plus the differences from an earlier frozen copy and that review. usage: freeze_delta.sh reviews/NEW reviews/OLD
cd .; bash src/freeze_review.sh $1 || exit 1
for f in solution.md appendix.md README.md status.json; do diff -u $2/$f $1/$f > $1/changes_$f.diff; done
cp -p reviews/review_full_A.md reviews/review_full_B.md $1/ 2>/dev/null; wc -l $1/changes_*.diff
