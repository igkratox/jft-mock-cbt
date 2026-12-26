#!/usr/bin/env bash
set -euo pipefail

# Sync 1.1 GB media (audio, audio_explain, images) to Cloudflare R2 bucket.
# Usage: R2_BUCKET=jft-mock-media R2_REMOTE=r2 ./upload_r2.sh
R2_REMOTE="${R2_REMOTE:-r2}"
R2_BUCKET="${R2_BUCKET:-jft-mock-media}"

if ! command -v rclone >/dev/null 2>&1; then
  echo "rclone not found. Install rclone and configure remote '${R2_REMOTE}' for Cloudflare R2."
  exit 1
fi

for dir in audio audio_explain audio_expr_guide audio_fresh audio_guide audio_vocab images; do
  echo "Syncing ${dir}/ -> ${R2_REMOTE}:${R2_BUCKET}/${dir}/"
  rclone copy "${dir}" "${R2_REMOTE}:${R2_BUCKET}/${dir}" --transfers=16 --checkers=16 --fast-list --progress
done

echo "Done! Next run: python3 build_dist.py --media-base https://<your-r2-public-domain> && npx wrangler deploy"
