# -*- coding: utf-8 -*-
import base64
import glob
import json
import os
import sys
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

SCENES = [
    ("L2002", "a female convenience store clerk behind a counter holding a bento box talking to a young male customer with a reusable tote bag"),
    ("L2004", "a male fruit shop clerk at a wooden produce stand talking to a young female customer looking at apples and bananas"),
    ("L2006", "a male bakery cafe clerk behind a pastry counter talking to a young female customer holding a smartphone"),
    ("L2007", "a female supermarket staff member in an apron pointing toward a shelf while talking to a young male customer"),
    ("L2031", "a female bus terminal staff member in uniform talking to a young male traveler with a backpack near a bus stop"),
    ("L2034", "a male taxi driver in the front seat looking back slightly while talking to a young male passenger in the back seat"),
    ("L2036", "a male train station ticket counter clerk talking across the counter to a young female traveler"),
    ("L2037", "a female hotel receptionist behind a front desk talking to a young male guest with a small suitcase"),
    ("L2051", "a male office manager pointing at a desk calendar while talking to a young male office worker"),
    ("L2054", "a female office worker standing next to an office copy machine talking to a young male coworker holding papers"),
    ("L2056", "a male warehouse supervisor talking to a young male worker next to stacked cardboard boxes and a handcart"),
    ("L2057", "a calm female care facility supervisor in a neat polo shirt talking to a young female caregiver in a bright hallway"),
    ("L2087", "a female pharmacist in a white coat at a pharmacy counter explaining medicine packets to a young female patient"),
    ("L2088", "a male bank clerk in a suit at a bank counter talking to a young male customer"),
    ("L2089", "a female post office clerk behind a counter weighing a parcel while talking to a young female customer"),
    ("L2090", "a male city hall clerk at a service desk holding a form while talking to a young male resident"),
    ("L2101", "a friendly woman neighbor talking to a young man carrying a bag of plastic bottles near an apartment entrance"),
    ("L2102", "a male real estate agent at a desk showing a floor plan to a young female client"),
    ("L2107", "a young woman and a young man standing outdoors casually chatting about weekend plans"),
    ("L2109", "a young woman and a young man sitting at a cafe table happily chatting about a holiday trip"),
    ("L2141", "a female electronics store clerk in a vest talking to a young male customer looking at home appliances"),
    ("L2143", "a female cake shop clerk behind a glass pastry display case talking to a young female customer"),
    ("L2146", "a male clothing store clerk holding a pair of trousers talking to a young male customer"),
    ("L2148", "a female bookstore clerk behind a counter holding a book talking to a young male customer"),
    ("L2161", "a female bus terminal staff member pointing toward boarding gates while talking to a young male traveler"),
    ("L2162", "a helpful man on a city sidewalk pointing down the street giving directions to a young female traveler"),
    ("L2163", "a female hotel receptionist at a front desk talking to a young male guest holding car keys"),
    ("L2166", "a male hotel clerk behind a front desk talking to a woman guest standing next to a rolling suitcase"),
    ("L2174", "a female coworker and a young male coworker talking in a workplace break room"),
    ("L2176", "a male farm supervisor in work clothes talking to a young male farm worker outdoors near crates"),
    ("L2180", "a male restaurant manager in an apron talking to a young female staff member in a clean restaurant dining area"),
    ("L2182", "a male logistics manager with a clipboard talking to a young male delivery driver next to stacked delivery boxes"),
    ("L2183", "a male factory supervisor in a work jacket talking to a young female worker in a clean workshop"),
    ("L2277", "a female clinic nurse at a reception desk talking to a young female patient"),
    ("L2280", "a male hospital nurse near a reception counter pointing toward a payment area while talking to a female patient"),
    ("L2281", "a male doctor in a white coat seated at a clinic desk talking to a young male patient"),
    ("L2284", "a female hospital receptionist behind a desk talking to a young male visitor"),
    ("L2285", "a male doctor in a white coat explaining care instructions to a young male patient in an exam room"),
    ("L2383", "a male real estate agent standing near an apartment bicycle parking area talking to a young male viewer"),
    ("L2384", "a female real estate agent at a desk talking to a young female client looking at apartment documents"),
    ("L2387", "a male real estate agent showing a bright empty apartment room to a young male viewer"),
    ("L2388", "two young women friends sitting together chatting over drinks"),
    ("L2391", "a female coworker and a young male coworker chatting near an office building entrance"),
    ("L2487", "a male shop clerk behind a retail counter talking to a young female customer"),
    ("L2490", "a male gift shop clerk wrapping a small gift box while talking to a young female customer"),
    ("L2493", "a female clothing store clerk holding a folded sweater talking to a young female customer"),
    ("L2495", "a young woman and a young man standing together in a dishware shop looking at ceramic plates on a shelf"),
    ("L2498", "a male clothing store clerk talking to a young male customer holding a receipt"),
]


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


def main():
    accounts = load_cf_accounts()
    if not accounts:
        raise RuntimeError("No Cloudflare credentials found")
    acc_idx = 0
    acc_name, acc, tok = accounts[acc_idx]
    url = f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-1-schnell"

    todo = [
        (cid, STYLE + pr)
        for cid, pr in SCENES
        if not (os.path.exists(os.path.join(OUT_DIR, f"{cid}_scene.jpg")) and os.path.getsize(os.path.join(OUT_DIR, f"{cid}_scene.jpg")) > 10000)
    ]
    already = len(SCENES) - len(todo)
    print(f"Total scenes: {len(SCENES)} | Already done: {already} | To generate: {len(todo)} | Accounts: {len(accounts)}", flush=True)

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
                    print(f"STOPPED at quota limit ({e.code}) on {acc_name}", flush=True)
                    return
                if attempt == 1:
                    print(f"SKIP {fn}: HTTP {e.code} {msg[:120]}", flush=True)
            except Exception as e:
                if attempt == 1:
                    print(f"SKIP {fn}: {e}", flush=True)
            attempt += 1
        if ok and (done_now <= 5 or done_now % 10 == 0 or done_now == len(todo)):
            tot_done = already + done_now
            print(f"[{tot_done}/{len(SCENES)}] {tot_done/len(SCENES)*100:5.1f}% | {fn} | {time.time()-t0:.0f}s", flush=True)

    print(f"COMPLETE! {already + done_now}/{len(SCENES)} scenes ready in {time.time()-t0:.0f}s.", flush=True)


if __name__ == "__main__":
    main()
