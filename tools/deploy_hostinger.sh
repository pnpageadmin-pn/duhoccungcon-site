#!/usr/bin/env bash
# Retired. duhoccungcon.us is no longer a published copy of the site.
# It is a permanent 301 to https://www.duhoccungcon.com (same path and query).
#
# Production:          ./tools/deploy_com.sh
# Refresh the .us 301: ./tools/deploy_us_redirect.sh
#
# Do not cancel or delete the .us domain, the .us Hostinger website, or its DNS.
set -euo pipefail
cat >&2 <<'MSG'
tools/deploy_hostinger.sh is retired.

duhoccungcon.us no longer serves the site. Every URL on .us (and www.duhoccungcon.us)
301s to the matching path on https://www.duhoccungcon.com.

  Production deploy (.com):     ./tools/deploy_com.sh
  Refresh the .us 301 branch:   ./tools/deploy_us_redirect.sh

deploy_hostinger.sh used to rebuild and force-push a full noindex copy of the
site to the `hostinger` branch. Running it now would publish that copy again
and undo the redirect. It therefore exits without doing anything.
MSG
exit 1
