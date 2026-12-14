# -*- coding: utf-8 -*-
import base64
import glob
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = "/data/data/com.termux/files/home/jft-mock-cbt"
sys.path.insert(0, ROOT)

OUT_DIR = os.path.join(ROOT, "images", "listen_cf")
os.makedirs(OUT_DIR, exist_ok=True)

STYLE = (
    "Clean flat 2D textbook vector illustration, soft cream pastel background, "
    "consistent studio angle and lighting, crisp outlines, blank background, "
    "no text, no letters, no signs, no watermark, "
)


def load_cf_accounts():
    accounts = []
    if os.environ.get("CLOUDFLARE_ACCOUNT_ID") and os.environ.get("CLOUDFLARE_API_TOKEN"):
        accounts.append(("env", os.environ["CLOUDFLARE_ACCOUNT_ID"], os.environ["CLOUDFLARE_API_TOKEN"]))
    for path in sorted(glob.glob(os.path.expanduser("~/.config/jft_ai/cloudflare*.env"))):
        env = {}
        with open(path) as f:
            for line in f:
                if "=" in line:
                    k, v = line.strip().split("=", 1)
                    env[k] = v
        acc, tok = env.get("CLOUDFLARE_ACCOUNT_ID"), env.get("CLOUDFLARE_API_TOKEN")
        if acc and tok and not any(a == acc for _, a, _ in accounts):
            accounts.append((os.path.basename(path), acc, tok))
    return accounts


def collect_jobs():
    jobs = []
    for i in range(1, 13):
        mod = __import__(f"pools_listening_fresh_{i}")
        for item in getattr(mod, f"FRESH_LISTEN_{i}"):
            if item.get("opt_type") == "photo":
                cid = item["id"]
                for idx, pr in enumerate(item.get("photo_prompts", [])):
                    fname = f"{cid}_{chr(97 + idx)}.jpg"
                    clean_pr = re.sub(r"\bJapanese\b", "", pr, flags=re.IGNORECASE).strip()
                    jobs.append((fname, STYLE + clean_pr))
    return jobs


def main():
    accounts = load_cf_accounts()
    if not accounts:
        raise RuntimeError("No Cloudflare credentials found in env or ~/.config/jft_ai/cloudflare*.env")
    acc_idx = 0
    acc_name, acc, tok = accounts[acc_idx]
    url = f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-1-schnell"
    jobs = collect_jobs()
    todo = [
        (fn, pr)
        for fn, pr in jobs
        if not (os.path.exists(os.path.join(OUT_DIR, fn)) and os.path.getsize(os.path.join(OUT_DIR, fn)) > 10000)
    ]
    already = len(jobs) - len(todo)
    print(f"Total photos: {len(jobs)} | Already done: {already} | To generate: {len(todo)} | Accounts: {len(accounts)}", flush=True)

    done_now = 0
    t0 = time.time()
    for fn, prompt in todo:
        out_path = os.path.join(OUT_DIR, fn)
        ok = False
        attempt = 0
        while attempt < 2:
            p_send = prompt if attempt == 0 else re.sub(r"\bbun\b", "steamed pastry", prompt, flags=re.IGNORECASE) + ", simple everyday object"
            body = json.dumps({"prompt": p_send, "steps": 4}).encode("utf-8")
            req = urllib.request.Request(
                url,
                data=body,
                headers={
                    "Authorization": f"Bearer {tok}",
                    "Content-Type": "application/json",
                    "User-Agent": "curl/8.0",
                },
            )
            try:
                with urllib.request.urlopen(req, timeout=60) as resp:
                    res = json.loads(resp.read().decode())
                    img_bytes = base64.b64decode(res["result"]["image"])
                    with open(out_path, "wb") as f:
                        f.write(img_bytes)
                    done_now += 1
                    ok = True
                    break
            except urllib.error.HTTPError as e:
                msg = e.read().decode(errors="ignore")
                if e.code in (402, 429) or "limit" in msg.lower() or "quota" in msg.lower() or "exceeded" in msg.lower():
                    if acc_idx + 1 < len(accounts):
                        acc_idx += 1
                        acc_name, acc, tok = accounts[acc_idx]
                        url = f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-1-schnell"
                        print(f"Quota hit -> auto-switching to {acc_name}", flush=True)
                        continue
                    print(f"STOPPED at quota/rate limit ({e.code}) on {acc_name}: {msg[:180]}", flush=True)
                    print(f"Summary: {already + done_now}/{len(jobs)} total photos ready.", flush=True)
                    return
                if attempt == 1:
                    print(f"SKIP {fn}: HTTP {e.code} {msg[:120]}", flush=True)
            except Exception as e:
                if attempt == 1:
                    print(f"SKIP {fn}: {e}", flush=True)
            attempt += 1
        if ok and (done_now <= 5 or done_now % 15 == 0 or done_now == len(todo)):
            tot_done = already + done_now
            elapsed = time.time() - t0
            print(f"[{tot_done}/{len(jobs)}] {tot_done/len(jobs)*100:5.1f}% | {fn} | {elapsed:.0f}s elapsed", flush=True)

    print(f"COMPLETE! {already + done_now}/{len(jobs)} photos ready in {time.time()-t0:.0f}s.", flush=True)


if __name__ == "__main__":
    main()
