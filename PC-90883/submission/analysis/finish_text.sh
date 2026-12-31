#!/bin/bash
# finish_text.sh: the last part of finish.sh, also used alone when only texts or the log have changed: statement, README, copies into the submission folder, commit there.
set -e; export PYTHONDONTWRITEBYTECODE=1
cd /workspace/code; O=${O:-/workspace/submission}
python put_statement.py "$O"
python build_readme.py "$@"
cp /workspace/README.md "$O/README.md"; cp /workspace/figures/*.png "$O/figures/"; cp /workspace/trials.jsonl /workspace/log.md "$O/"
for f in $(cd "$O/analysis"; find . -name '*.py'); do cp "$f" "$O/analysis/$f"; done; cp gpu_hours.py put_statement.py record.py assemble.py finish.sh finish_text.sh "$O/analysis/"          # the programs as they were used at the end
cd "$O"; [ -d .git ] || git init -q .
find . -name __pycache__ -type d -not -path './.git/*' -prune -exec rm -r {} +; echo __pycache__/ > .gitignore          # compiled copies of the programs
git add -A; git -c user.name='submission' -c user.email='submission@localhost' commit -q -m "${M:-Submission: code, networks, validation predictions and reports}

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>" || echo "nothing new to commit"
git log --oneline | head -3; du -sh --exclude=.git .
