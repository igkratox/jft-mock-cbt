# -*- coding: utf-8 -*-
import base64
import glob
import importlib
import json
import os
import re
import time
import urllib.error
import urllib.request

ROOT = "/data/data/com.termux/files/home/jft-mock-cbt"
OUT_DIR = os.path.join(ROOT, "images", "listen_scenes")
os.makedirs(OUT_DIR, exist_ok=True)

STYLE = (
    "Clean flat 2D textbook vector illustration, soft warm pastel palette, "
    "consistent studio lighting, crisp outlines, friendly everyday characters, "
    "no text, no letters, no numbers, no signs, no watermark, "
)


def role_desc(roles):
    has_f = any(r.endswith("_f") for r in roles)
    has_m = any(r.endswith("_m") for r in roles)
    if has_f and has_m:
        return "a woman and a man"
    if has_f:
        return "two women"
    return "two men"


def prompt_for_clip(it):
    roles = sorted(set(r for r, _ in it["turns"]))
    people = role_desc(roles)
    pr = it["qs"][0][0].lower()
    # Extract setting from prompt
    if "convenience store" in pr:
        setting = "at a bright convenience store counter"
    elif "restaurant kitchen" in pr:
        setting = "in a clean restaurant kitchen"
    elif "thai restaurant" in pr or "restaurant" in pr:
        setting = "at a cozy restaurant"
    elif "bakery" in pr:
        setting = "at a bakery counter with bread displays"
    elif "bento shop" in pr:
        setting = "at a bento takeout counter"
    elif "cafe" in pr:
        setting = "at a cozy coffee shop"
    elif "clothing store" in pr or "department store" in pr:
        setting = "in a clean clothing retail store"
    elif "appliance store" in pr:
        setting = "in an electronics appliance store"
    elif "vegetable shop" in pr:
        setting = "at a fresh produce vegetable shop"
    elif "supermarket" in pr:
        setting = "in a bright supermarket aisle"
    elif "shop" in pr or "store" in pr or "register" in pr:
        setting = "at a retail shop counter"
    elif "station" in pr:
        setting = "at a train station ticket gate area"
    elif "museum" in pr:
        setting = "in a bright art museum lobby"
    elif "hot spring" in pr:
        setting = "at a traditional hot spring inn reception"
    elif "temple" in pr:
        setting = "near a peaceful wooden temple entrance"
    elif "bicycle rental" in pr:
        setting = "at a bicycle rental shop with bicycles"
    elif "doctor" in pr:
        setting = "in a bright clinic consultation room"
    elif "library" in pr:
        setting = "at a quiet library desk with bookshelves"
    elif "gym" in pr:
        setting = "at a clean fitness gym reception"
    elif "bento factory" in pr or "food factory" in pr or "factory" in pr:
        setting = "in a clean modern food workshop"
    elif "caregiver" in pr:
        setting = "in a bright senior care facility hallway"
    elif "office" in pr or "workplace" in pr or "manager" in pr or "work" in pr:
        setting = "in a bright modern office or workplace"
    elif "street" in pr:
        setting = "on a clean city sidewalk"
    else:
        setting = "in a bright everyday indoor setting"
    return f"{people} having a friendly conversation {setting}"


def collect_96():
    cands = []
    for i in range(1, 13):
        m = importlib.import_module(f"pools_listening_fresh_{i}")
        for it in getattr(m, f"FRESH_LISTEN_{i}"):
            if it.get("opt_type") == "text" and not any("announcer" in r for r, _ in it["turns"]) and it.get("sfx") != "phone":
                roles = sorted(set(r for r, _ in it["turns"]))
                if len(roles) >= 2:
                    cands.append((it["id"], prompt_for_clip(it)))
    return cands[:96]


def load_cf_accounts():
    accounts = []
    # Prioritize cloudflare_4.env first!
    paths = sorted(glob.glob(os.path.expanduser("~/.config/jft_ai/cloudflare*.env")), reverse=True)
    for path in paths:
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


def main():
    accounts = load_cf_accounts()
    if not accounts:
        raise RuntimeError("No Cloudflare credentials found")
    acc_idx = 0
    acc_name, acc, tok = accounts[acc_idx]
    url = f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-1-schnell"

    jobs = collect_96()
    todo = [
        (cid, STYLE + pr)
        for cid, pr in jobs
        if not (os.path.exists(os.path.join(OUT_DIR, f"{cid}_scene.jpg")) and os.path.getsize(os.path.join(OUT_DIR, f"{cid}_scene.jpg")) > 10000)
    ]
    already = len(jobs) - len(todo)
    print(f"Batch 2 Scenes: {len(jobs)} | Already done: {already} | To generate: {len(todo)} | Starting account: {acc_name}", flush=True)

    done_now = 0
    t0 = time.time()
    for cid, prompt in todo:
        fn = f"{cid}_scene.jpg"
        out_path = os.path.join(OUT_DIR, fn)
        ok = False
        attempt = 0
        while attempt < 2:
            body = json.dumps({"prompt": prompt, "steps": 4}).encode("utf-8")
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
                    print(f"STOPPED at quota limit ({e.code}) on {acc_name} after {done_now} new scenes", flush=True)
                    return
                if attempt == 1:
                    print(f"SKIP {fn}: HTTP {e.code} {msg[:120]}", flush=True)
            except Exception as e:
                if attempt == 1:
                    print(f"SKIP {fn}: {e}", flush=True)
            attempt += 1
        if ok and (done_now <= 5 or done_now % 15 == 0 or done_now == len(todo)):
            tot_done = already + done_now
            print(f"[{tot_done}/{len(jobs)}] {tot_done/len(jobs)*100:5.1f}% | {fn} | {time.time()-t0:.0f}s", flush=True)

    print(f"COMPLETE! {already + done_now}/{len(jobs)} scenes ready in {time.time()-t0:.0f}s.", flush=True)


if __name__ == "__main__":
    main()
