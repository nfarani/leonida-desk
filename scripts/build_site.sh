#!/usr/bin/env bash
# Build the production site (PUBLISHED articles only) with its real address, and refuse a build that
# is not fit to deploy. Used by scripts/deploy_site.sh and by Cloudflare Workers Builds on every push
# to main (build command: bash scripts/build_site.sh; deploy command: cd site && npx wrangler deploy).
set -euo pipefail
cd "$(dirname "$0")/.."
SITE_URL="$(grep -E '^\s*site_url:' config/publishing.yaml | head -1 | sed -E 's/.*site_url:[[:space:]]*"?([^"#[:space:]]+)"?.*/\1/')"
case "$SITE_URL" in https://*) ;; *) echo "Set publication.site_url in config/publishing.yaml to the live https address first."; exit 1;; esac
[ -d "$HOME/.nvm/versions/node" ] && N="$(ls -d "$HOME"/.nvm/versions/node/v22* 2>/dev/null | sort -V | tail -1)" && [ -n "${N:-}" ] && export PATH="$N/bin:$PATH"
export SITE_URL
unset PREVIEW
cd site
[ -d node_modules ] || npm ci
npm run build
HOME_PAGE="dist/client/index.html"; [ -f "$HOME_PAGE" ] || HOME_PAGE="dist/index.html"
[ -f "$HOME_PAGE" ] || { echo "The build produced no home page. Not deploying."; exit 1; }
if grep -q "noindex" "$HOME_PAGE"; then echo "This build is marked noindex (a preview build). Not deploying."; exit 1; fi
# Share images of unpublished articles would leak draft headlines: ship only the published ones.
for f in dist/client/covers/*.png dist/covers/*.png; do
  [ -f "$f" ] || continue
  grep -q '^status: PUBLISHED' "src/content/articles/$(basename "$f" .png).md" 2>/dev/null || rm "$f"
done
echo "Built for $SITE_URL"
