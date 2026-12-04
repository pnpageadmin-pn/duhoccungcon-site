#!/usr/bin/env bash
# Rebuild a root-path Hostinger package and force-update the `hostinger` branch
# with only the deploy output (no source). Leaves `main` and docs/ untouched.
#
# Default (current): https://duhoccungcon.us, noindex (old .com still live).
#   ./tools/deploy_hostinger.sh
#
# Later .com cutover with indexing on (apex):
#   NOINDEX=0 SITE_ORIGIN=https://duhoccungcon.com ./tools/deploy_hostinger.sh
# or www as canonical:
#   NOINDEX=0 SITE_ORIGIN=https://www.duhoccungcon.com ./tools/deploy_hostinger.sh
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"

SITE_ORIGIN="${SITE_ORIGIN:-https://duhoccungcon.us}"
NOINDEX="${NOINDEX:-1}"
WRITE_CNAME="${WRITE_CNAME:-0}"
WRITE_HTACCESS="${WRITE_HTACCESS:-1}"
BRANCH="${DEPLOY_BRANCH:-hostinger}"
REMOTE="${REMOTE:-origin}"

# Root-path Hostinger build — never inherit a leftover preview BASE_PATH.
unset BASE_PATH || true

BUILD_DIR=$(mktemp -d)
GIT_DIR=$(mktemp -d)
cleanup() { rm -rf "$BUILD_DIR" "$GIT_DIR"; }
trap cleanup EXIT

echo "Building $SITE_ORIGIN (NOINDEX=$NOINDEX WRITE_CNAME=$WRITE_CNAME) -> $BUILD_DIR"
OUT="$BUILD_DIR" NOINDEX="$NOINDEX" WRITE_CNAME="$WRITE_CNAME" WRITE_HTACCESS="$WRITE_HTACCESS" \
  SITE_ORIGIN="$SITE_ORIGIN" python3 tools/build.py

echo "Link check..."
OUT="$BUILD_DIR" python3 tools/check_links.py

test -f "$BUILD_DIR/index.html"
test -f "$BUILD_DIR/.htaccess"
test -d "$BUILD_DIR/assets"
test -d "$BUILD_DIR/en"
if [[ -e "$BUILD_DIR/CNAME" ]]; then
  echo "Refusing to publish: CNAME file present (Hostinger deploy must not include it)" >&2
  exit 1
fi

REMOTE_URL=$(git -C "$ROOT" remote get-url "$REMOTE")
# Prefer HTTPS so gh/git credentials already on the box work.
if [[ "$REMOTE_URL" == git@github.com:* ]]; then
  REMOTE_URL="https://github.com/${REMOTE_URL#git@github.com:}"
fi

# Output-only repo: copy built files, including dotfiles.
shopt -s dotglob
cp -a "$BUILD_DIR"/* "$GIT_DIR"/
shopt -u dotglob

git -C "$GIT_DIR" init -q
git -C "$GIT_DIR" checkout -q -b "$BRANCH"
git -C "$GIT_DIR" config user.name "$(git -C "$ROOT" config user.name || echo 'duhoccungcon build')"
git -C "$GIT_DIR" config user.email "$(git -C "$ROOT" config user.email || echo 'site-build@duhoccungcon.local')"
git -C "$GIT_DIR" add -A
git -C "$GIT_DIR" commit -q -m "Hostinger deploy: ${SITE_ORIGIN} (NOINDEX=${NOINDEX})"
git -C "$GIT_DIR" remote add origin "$REMOTE_URL"
git -C "$GIT_DIR" push -f origin "HEAD:refs/heads/${BRANCH}"

echo
echo "Pushed branch '${BRANCH}' to ${REMOTE_URL}"
git -C "$GIT_DIR" log -1 --format='commit %H%n%s'
echo
echo "hPanel Git deploy: repo ${REMOTE_URL}  branch ${BRANCH}  directory public_html (legacy install path: leave blank)"
