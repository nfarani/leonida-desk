#!/usr/bin/env bash
# Move the research database between this checkout and private Cloudflare R2 storage.
# The cloud routine pulls before a run and pushes after it; the repo is public, so the database
# never goes into git.
#
#   scripts/db_sync.sh pull     # R2 -> data/gta6_intel.db (keeps a local copy if R2 has none yet)
#   scripts/db_sync.sh push     # data/gta6_intel.db -> R2
#
# Needs CLOUDFLARE_API_TOKEN (R2 edit on the bucket) and CLOUDFLARE_ACCOUNT_ID, or a wrangler login.
set -euo pipefail
cd "$(dirname "$0")/.."
BUCKET="${DB_BUCKET:-leonida-desk-data}"
KEY="gta6_intel.db.gz"
DB="data/gta6_intel.db"
[ -d "$HOME/.nvm/versions/node" ] && N="$(ls -d "$HOME"/.nvm/versions/node/v22* 2>/dev/null | sort -V | tail -1)" && [ -n "${N:-}" ] && export PATH="$N/bin:$PATH"
export WRANGLER_SEND_METRICS=false
W() { (cd site && npx --yes wrangler "$@"); }

case "${1:-}" in
  pull)
    tmp="$(mktemp)"
    if out="$(W r2 object get "$BUCKET/$KEY" --remote --file "$tmp" 2>&1)" && [ -s "$tmp" ]; then
      gunzip -c "$tmp" > "$DB.incoming"
      # never replace a database with one that is not a database
      python3 -c "import sqlite3,sys; sqlite3.connect(sys.argv[1]).execute('select count(*) from stories')" "$DB.incoming"
      mv "$DB.incoming" "$DB"
      echo "pulled $BUCKET/$KEY -> $DB ($(du -h "$DB" | cut -f1))"
    elif echo "$out" | grep -qiE "does not exist|not found|NoSuchKey"; then
      echo "no database in $BUCKET yet; keeping the local one (run init_db.py if there is none)"
    else
      # unreachable is not empty: a run on a fresh database would treat old stories as new
      echo "could not reach R2: $(echo "$out" | tail -3)"; rm -f "$tmp"; exit 1
    fi
    rm -f "$tmp" ;;
  push)
    [ -s "$DB" ] || { echo "no $DB to push"; exit 1; }
    python3 -c "import sqlite3,sys; sqlite3.connect(sys.argv[1]).execute('pragma wal_checkpoint(truncate)')" "$DB"
    gzip -c "$DB" > "$DB.gz"
    W r2 object put "$BUCKET/$KEY" --remote --file "../$DB.gz" --content-type application/gzip >/dev/null
    rm -f "$DB.gz"
    echo "pushed $DB -> $BUCKET/$KEY" ;;
  *) echo "usage: $0 pull|push"; exit 2 ;;
esac
