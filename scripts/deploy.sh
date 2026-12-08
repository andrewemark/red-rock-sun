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
exec nix develop -c npx --yes "vercel@${VERCEL_VERSION}" deploy --cwd web --yes $prod
