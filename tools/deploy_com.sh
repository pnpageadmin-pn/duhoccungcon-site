#!/usr/bin/env bash
# Production build for https://www.duhoccungcon.com (indexable, www canonical) and force-update
# the `hostinger-com` branch with only the deploy output (no source). Leaves `main`, `hostinger`
# (the .us staging deploy) and docs/ untouched.
#
#   ./tools/deploy_com.sh              build + verify + push branch hostinger-com
#   DRY_RUN=1 ./tools/deploy_com.sh    build + verify only (nothing pushed; output kept in $KEEP_DIR or printed path)
#
# Canonical host is www (matches the old Hostinger Website Builder URLs Google already indexed);
# the generated .htaccess forces https and 301s apex -> www, plus the legacy-URL 301 map.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"

export SITE_ORIGIN="${SITE_ORIGIN:-https://www.duhoccungcon.com}"
export NOINDEX=0
export WRITE_CNAME=0
export WRITE_HTACCESS=1
export HTACCESS_ONLY_ALL=1   # legacy redirects live only in .htaccess (no noindex stub pages)
export LEGACY_FALLBACK=1     # leftover legacy /vi/* URLs 301 to /tin-tuc/ instead of 404
BRANCH="${DEPLOY_BRANCH:-hostinger-com}"
REMOTE="${REMOTE:-origin}"
DRY_RUN="${DRY_RUN:-0}"
unset BASE_PATH || true

HOST=${SITE_ORIGIN#https://}
BUILD_DIR=$(mktemp -d)
GIT_DIR=$(mktemp -d)
cleanup() { rm -rf "$GIT_DIR"; [[ "$DRY_RUN" == 1 ]] || rm -rf "$BUILD_DIR"; }
trap cleanup EXIT

echo "Building $SITE_ORIGIN (NOINDEX=0) -> $BUILD_DIR"
OUT="$BUILD_DIR" python3 tools/build.py

echo "Link check..."
OUT="$BUILD_DIR" python3 tools/check_links.py

echo "SEO / OG image check..."
OUT="$BUILD_DIR" python3 tools/validate_seo.py

echo "Production verification..."
fail() { echo "VERIFY FAILED: $*" >&2; exit 1; }
test -f "$BUILD_DIR/index.html" || fail "no index.html"
test -f "$BUILD_DIR/.htaccess" || fail "no .htaccess"
test -d "$BUILD_DIR/assets" || fail "no assets"
test -d "$BUILD_DIR/en" || fail "no en/"
[[ ! -e "$BUILD_DIR/CNAME" ]] || fail "CNAME file present"
# no staging-domain URLs (the Facebook page handle facebook.com/duhoccungcon.us is the only allowed .us text)
if grep -rIhoE '(https?://|@)[A-Za-z0-9.-]*duhoccungcon\.us' "$BUILD_DIR" | grep -viE 'facebook\.com/duhoccungcon\.us' | grep -q .; then
  fail "staging domain duhoccungcon.us referenced in build"
fi
# every absolute own-domain URL must use the canonical host
if grep -rIhoE 'https?://(www\.)?duhoccungcon\.com' "$BUILD_DIR" | grep -vq "^${SITE_ORIGIN}\$"; then
  fail "non-canonical duhoccungcon.com host (apex or http) referenced in build"
fi
# no noindex on real pages (only the 404 and thank-you pages may carry it)
bad=$(grep -rIli 'name="robots"' "$BUILD_DIR" --include=*.html | grep -vE '/(404\.html|cam-on/index\.html|en/thank-you/index\.html)$' || true)
[[ -z "$bad" ]] || fail "noindex robots meta on: $bad"
grep -qi 'X-Robots-Tag' "$BUILD_DIR/.htaccess" && fail "X-Robots-Tag in .htaccess"
grep -q '^Disallow: /' "$BUILD_DIR/robots.txt" && fail "robots.txt disallows"
grep -q '^Allow: /' "$BUILD_DIR/robots.txt" || fail "robots.txt missing Allow"
grep -q "^Sitemap: ${SITE_ORIGIN}/sitemap.xml\$" "$BUILD_DIR/robots.txt" || fail "robots.txt Sitemap line wrong"
grep -q '<loc>' "$BUILD_DIR/sitemap.xml" || fail "empty sitemap"
grep -q 'rel="canonical" href="'"${SITE_ORIGIN}"'/' "$BUILD_DIR/index.html" || fail "home canonical not ${SITE_ORIGIN}"
# .htaccess sanity: https force, apex->www, redirect map present and valid
grep -q 'RewriteCond %{HTTPS} !=on' "$BUILD_DIR/.htaccess" || fail "no https redirect"
if [[ "$HOST" == www.* ]]; then
  grep -q "RewriteRule ^ https://${HOST}%{REQUEST_URI} \[L,R=301\]" "$BUILD_DIR/.htaccess" || fail "no apex->www rule"
fi
python3 tools/verify_com_redirects.py "$BUILD_DIR" || fail "redirect map invalid"
echo "Verification OK"

if [[ "$DRY_RUN" == 1 ]]; then
  echo "DRY_RUN=1: not pushing. Build kept at $BUILD_DIR"
  exit 0
fi

REMOTE_URL=$(git -C "$ROOT" remote get-url "$REMOTE")
if [[ "$REMOTE_URL" == git@github.com:* ]]; then
  REMOTE_URL="https://github.com/${REMOTE_URL#git@github.com:}"
fi

shopt -s dotglob
cp -a "$BUILD_DIR"/* "$GIT_DIR"/
shopt -u dotglob

git -C "$GIT_DIR" init -q
git -C "$GIT_DIR" checkout -q -b "$BRANCH"
git -C "$GIT_DIR" config user.name "$(git -C "$ROOT" config user.name || echo 'duhoccungcon build')"
git -C "$GIT_DIR" config user.email "$(git -C "$ROOT" config user.email || echo 'site-build@duhoccungcon.local')"
git -C "$GIT_DIR" add -A
git -C "$GIT_DIR" commit -q -m "Hostinger deploy: ${SITE_ORIGIN} (NOINDEX=0, www canonical)"
git -C "$GIT_DIR" remote add origin "$REMOTE_URL"
git -C "$GIT_DIR" push -f origin "HEAD:refs/heads/${BRANCH}"

echo
echo "Pushed branch '${BRANCH}' to ${REMOTE_URL}"
git -C "$GIT_DIR" log -1 --format='commit %H%n%s'
echo
echo "hPanel Git deploy (owner): repo ${REMOTE_URL}  branch ${BRANCH}  directory public_html"
