#!/usr/bin/env bash
# Deploy web/ to Vercel as a static site, with a pinned CLI version.
# Node comes from the repo's Nix dev shell; the CLI is fetched by npx into npm's cache.
#   scripts/deploy.sh            production deploy
#   scripts/deploy.sh --preview  preview deploy (separate URL, production untouched)
# First time: run `nix develop -c npx --yes vercel@$VERCEL_VERSION login` and link the project (see README).
set -euo pipefail
VERCEL_VERSION=68.7.0
cd "$(dirname "$0")/.."
prod=--prod
[[ "${1:-}" == "--preview" ]] && prod=
[[ -e web/.env.local ]] && { echo "web/.env.local exists (Vercel token); delete it before deploying" >&2; exit 1; }
# Stamp the deploy with a hash of what is uploaded; open tabs compare it and reload when it changes (see index.html).
v=$(cd web && find . -type f ! -name version.json ! -name '.env*' ! -name .DS_Store ! -path './.vercel/*' | LC_ALL=C sort | xargs shasum | shasum | cut -c1-12)
echo "{\"v\":\"$v\"}" > web/version.json
exec nix develop -c npx --yes "vercel@${VERCEL_VERSION}" deploy --cwd web --yes $prod
