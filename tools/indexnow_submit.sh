#!/usr/bin/env bash
# Submits every URL in sitemap.xml to IndexNow (api.indexnow.org and Bing). Logs responses to tools/indexnow-log.txt.
set -uo pipefail
cd "$(dirname "$0")/.."
KEY=$(cat tools/indexnow_key.txt)
HOST=work-all-companies.github.io
BASE=https://$HOST/simple-owner-tools
URLS=$(grep -o '<loc>[^<]*' sitemap.xml | sed 's/<loc>//' | python3 -c 'import sys,json;print(json.dumps([l.strip() for l in sys.stdin if l.strip()]))')
BODY=$(printf '{"host":"%s","key":"%s","keyLocation":"%s/%s.txt","urlList":%s}' "$HOST" "$KEY" "$BASE" "$KEY" "$URLS")
for EP in https://api.indexnow.org/indexnow https://www.bing.com/indexnow; do
  RESP=$(curl -s -o /tmp/indexnow-resp.txt -w '%{http_code}' -X POST "$EP" -H 'Content-Type: application/json; charset=utf-8' -d "$BODY")
  LINE="$(date '+%Y-%m-%d %H:%M %Z') POST $EP -> HTTP $RESP ($(echo "$URLS" | python3 -c 'import sys,json;print(len(json.load(sys.stdin)))') URLs) $(head -c 300 /tmp/indexnow-resp.txt | tr '\n' ' ')"
  echo "$LINE"; echo "$LINE" >> tools/indexnow-log.txt
done
