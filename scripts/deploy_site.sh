#!/usr/bin/env bash
# Build the production site (PUBLISHED articles only) with its real address and deploy it to Cloudflare.
# Run this after publishing: scripts/deploy_site.sh
# Pushes to main also deploy through Cloudflare Workers Builds, which runs the same build script.
# The address comes from config/publishing.yaml -> publication.site_url. Never deploys a preview build.
set -euo pipefail
cd "$(dirname "$0")/.."
bash scripts/build_site.sh
[ -d "$HOME/.nvm/versions/node" ] && N="$(ls -d "$HOME"/.nvm/versions/node/v22* 2>/dev/null | sort -V | tail -1)" && [ -n "${N:-}" ] && export PATH="$N/bin:$PATH"
cd site
npx wrangler deploy
echo "Deployed."
