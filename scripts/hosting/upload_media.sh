#!/bin/sh
# Copies this repo's images and animations to the CDN, where the portfolio serves them from. Run it after adding one.
#
#   sh scripts/hosting/upload_media.sh [--dryrun]
#
# A key is permanent (the CDN holds it for a year), so give a changed image a new name. Nothing is deleted there.
set -eu
cd "$(git rev-parse --show-toplevel)"
site=$(basename "$(git remote get-url origin)" .git)
aws s3 sync assets "s3://portfolio/media/sites/$site/assets" \
  --exclude '*' --include '*.webp' --include '*.png' --include '*.jpg' --include '*.jpeg' --include '*.svg' --include '*.lottie' \
  --cache-control 'public, max-age=31536000' --size-only --only-show-errors "$@" \
  --endpoint-url https://17f4ab52f79f8d24931df7044fcc7aa2.r2.cloudflarestorage.com --profile r2
echo "$site: the CDN has every image"
