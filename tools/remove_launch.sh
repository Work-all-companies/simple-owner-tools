#!/usr/bin/env bash
# Ends the LAUNCH25 promo: turns off the banner and the ?code= links, rebuilds, tests, commits and pushes.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 - <<'PY'
import json; p='tools/site_config.json'; c=json.load(open(p)); c['launch_active']=False
json.dump(c, open(p,'w'), indent=2); print('launch_active -> false')
PY
python3 tools/gen.py
node tests/test-math.js > tests/RESULTS.txt
if grep -q "LAUNCH25" ./*.html; then echo "LAUNCH25 still in pages, stopping"; exit 1; fi
git add -A
git -c user.name="Simple Owner Tools" -c user.email="Work-all-companies@users.noreply.github.com" commit -m "End LAUNCH25 launch promo"
git push
