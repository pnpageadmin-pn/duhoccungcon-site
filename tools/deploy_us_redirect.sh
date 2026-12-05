#!/usr/bin/env bash
# Rebuild the `hostinger` branch as a permanent redirect of every
# duhoccungcon.us / www.duhoccungcon.us URL to https://www.duhoccungcon.com
# (same path and query). Appends a regular commit on top of the existing
# `hostinger` history so Hostinger's git pull keeps working — never force-pushes
# an orphan branch, and never republishes the old .us site.
#
#   ./tools/deploy_us_redirect.sh
#
# The production site is https://www.duhoccungcon.com (./tools/deploy_com.sh).
# Do not cancel or delete the .us domain, the .us Hostinger website, or its DNS.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"

BRANCH="${DEPLOY_BRANCH:-hostinger}"
REMOTE="${REMOTE:-origin}"
TARGET="${REDIRECT_TARGET:-https://www.duhoccungcon.com}"
SRC="$ROOT/tools/us-redirect"

test -f "$SRC/htaccess" || { echo "Missing $SRC/htaccess" >&2; exit 1; }
test -f "$SRC/index.html" || { echo "Missing $SRC/index.html" >&2; exit 1; }

REMOTE_URL=$(git -C "$ROOT" remote get-url "$REMOTE")
if [[ "$REMOTE_URL" == git@github.com:* ]]; then
  REMOTE_URL="https://github.com/${REMOTE_URL#git@github.com:}"
fi

GIT_DIR=$(mktemp -d)
cleanup() { rm -rf "$GIT_DIR"; }
trap cleanup EXIT

git clone -q --branch "$BRANCH" --single-branch "$REMOTE_URL" "$GIT_DIR"
# Wipe the working tree (keep .git) and drop in the redirect files only.
find "$GIT_DIR" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp "$SRC/htaccess" "$GIT_DIR/.htaccess"
cp "$SRC/index.html" "$GIT_DIR/index.html"

git -C "$GIT_DIR" config user.name "$(git -C "$ROOT" config user.name || echo 'duhoccungcon build')"
git -C "$GIT_DIR" config user.email "$(git -C "$ROOT" config user.email || echo 'site-build@duhoccungcon.local')"
git -C "$GIT_DIR" add -A
if git -C "$GIT_DIR" diff --cached --quiet; then
  echo "No changes to push: branch '${BRANCH}' already has the redirect files."
  git -C "$GIT_DIR" log -1 --format='commit %H%n%s'
  exit 0
fi
git -C "$GIT_DIR" commit -q -m "Retire .us: permanent 301 of every URL to ${TARGET} (same path and query)"
git -C "$GIT_DIR" push origin "HEAD:refs/heads/${BRANCH}"

echo
echo "Pushed branch '${BRANCH}' to ${REMOTE_URL}"
git -C "$GIT_DIR" log -1 --format='commit %H%n%s'
echo
echo "Hostinger should auto-deploy this redirect on duhoccungcon.us (~45s)."
echo "If it does not, press Deploy in hPanel for the .us website (branch ${BRANCH})."
