#!/usr/bin/env python3
"""Build lightweight ./dist/ for Cloudflare Workers/Pages (excludes 1.1 GB media)."""

import argparse
import os
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"


def main():
    ap = argparse.ArgumentParser(description="Build ./dist/ for Cloudflare deploy")
    ap.add_argument("--media-base", default=os.environ.get("JFT_MEDIA_BASE", ""), help="R2 public base URL, e.g. https://media.example.com")
    args = ap.parse_args()

    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True, exist_ok=True)

    html = (ROOT / "index.html").read_text(encoding="utf-8")
    html = re.sub(r"<!--[\s\S]*?-->", "", html)
    media_base = args.media_base.strip().rstrip("/")
    if media_base:
        inject = f"<script>window.JFT_MEDIA_BASE={media_base!r};</script>\n<script>"
        html = html.replace("<script>", inject, 1)
    (DIST / "index.html").write_text(html, encoding="utf-8")

    shutil.copytree(ROOT / "data", DIST / "data")

    for static_name in ("404.html", "robots.txt", "sitemap.xml", "privacy.html", "terms.html", "favicon.png", "bkash-logo.png", "nagad-logo.png", "og-image.jpg"):
        src = ROOT / static_name
        if src.exists():
            shutil.copy2(src, DIST / static_name)

    logo_src = ROOT / "images" / "torago-logo.png"
    if logo_src.exists():
        (DIST / "images").mkdir(parents=True, exist_ok=True)
        shutil.copy2(logo_src, DIST / "images" / "torago-logo.png")

    (DIST / "_headers").write_text(
        "/*\n"
        "  X-Content-Type-Options: nosniff\n"
        "  X-Frame-Options: DENY\n"
        "  Referrer-Policy: strict-origin-when-cross-origin\n"
        "  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://challenges.cloudflare.com https://cdnjs.cloudflare.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https:; media-src 'self' https:; connect-src 'self' https://*.supabase.co wss://*.supabase.co https://challenges.cloudflare.com https://*; frame-src https://challenges.cloudflare.com;\n",
        encoding="utf-8",
    )

    files = [p for p in DIST.rglob("*") if p.is_file()]
    total_mb = sum(p.stat().st_size for p in files) / 1e6
    print(f"Built {DIST} -> {len(files)} files, {total_mb:.2f} MB (media_base={media_base or 'relative'})")


if __name__ == "__main__":
    main()
