#!/usr/bin/env bash
# Downloads the page images of ../data/advertisements_read_on_page_images.csv from the Internet Archive into pages/.
# One request at a time with a pause; stops at the first refusal.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p pages
python3 - <<'P' | while read -r id leaf; do
import csv
for r in csv.DictReader(open("../data/advertisements_read_on_page_images.csv", encoding="utf-8")):
    print(r["ia_identifier"], r["scan_leaf"].lstrip("n"))
P
  f="pages/${id}_n${leaf}.jpg"
  [ -s "$f" ] && continue
  curl -sSfL -m 180 -o "$f" "https://archive.org/download/${id}/page/n${leaf}_w3000.jpg" && echo "$f"
  sleep 4
done
