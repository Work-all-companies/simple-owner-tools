#!/usr/bin/env bash
# Run after the Dec 1 products are published. Checks each URL is live (200), then turns on their site links,
# rebuilds, tests, commits, pushes and resubmits to IndexNow.
set -euo pipefail
cd "$(dirname "$0")/.."
for s in job-bid-tracker-pro price-jobs-to-profit custom-spreadsheet-build auto-repair-forms-pack cleaning-business-forms-pack; do
  c=$(curl -s -o /dev/null -w '%{http_code}' "https://simpleownertools.gumroad.com/l/$s")
  echo "$c $s"; [ "$c" = 200 ] || { echo "Not live yet: $s. Stopping, nothing changed."; exit 1; }
done
python3 - <<'PY'
import json; p='tools/site_config.json'; c=json.load(open(p)); c['dec1_products_live']=True
json.dump(c, open(p,'w'), indent=2); print('dec1_products_live -> true')
PY
python3 tools/gen.py
node tests/test-math.js > tests/RESULTS.txt
git add -A
git -c user.name="Simple Owner Tools" -c user.email="Work-all-companies@users.noreply.github.com" commit -m "Turn on links to Dec 1 products"
git push
sleep 60
./tools/indexnow_submit.sh
