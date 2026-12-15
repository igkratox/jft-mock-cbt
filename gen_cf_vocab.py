# -*- coding: utf-8 -*-
import base64
import glob
import json
import os
import time
import urllib.error
import urllib.request

ROOT = "/data/data/com.termux/files/home/jft-mock-cbt"
OUT_DIR = os.path.join(ROOT, "images", "vocab_cf")
os.makedirs(OUT_DIR, exist_ok=True)

STYLE = (
    "Clean realistic editorial photography, bright natural studio lighting, "
    "clear single focal subject, sharp focus, modern everyday life in Asia, "
    "no text, no letters, no numbers, no signs with words, no watermark, "
)

PROMPTS = {
    "airplane": "a commercial passenger airplane flying smoothly in a bright blue sky with soft white clouds",
    "apple": "a fresh shiny red apple with a green leaf on a clean white wooden table",
    "bag": "a neat everyday canvas backpack and tote bag sitting on a clean wooden bench",
    "banana": "a bunch of ripe yellow bananas on a clean kitchen counter",
    "bank": "a modern clean bank building entrance with ATM vestibule and glass doors in daylight",
    "bed": "a tidy cozy bedroom bed with crisp white sheets and soft pillows in morning light",
    "beer": "a cold glass mug of golden beer with white foam on a wooden bar table",
    "bicycle": "a classic commuter bicycle parked neatly on a clean paved city sidewalk",
    "bicycle_park": "an organized outdoor covered bicycle parking rack filled with commuter bicycles",
    "book": "a stack of colorful hardcover books and an open book on a library desk",
    "bread": "freshly baked golden sliced loaf bread and croissants on a bakery wooden board",
    "bus": "a clean modern city transit bus stopped at a tidy bus stop in daylight",
    "buy": "a young woman at a supermarket checkout counter paying for groceries in a basket",
    "cake": "a strawberry shortcake with whipped cream and candles on a white ceramic plate",
    "camera": "a sleek black mirrorless digital camera resting on a wooden travel desk",
    "car": "a shiny red compact sedan car driving on a clean coastal road in bright daylight",
    "cat": "a cute fluffy ginger and white cat sitting calmly on a sunlit windowsill",
    "chair": "a clean modern wooden dining chair isolated in a bright minimalist room",
    "clean": "a young man sweeping and vacuuming a bright tidy living room floor",
    "clock": "a round minimalist analog wall clock with clear hour and minute hands on a white wall",
    "coffee": "a steaming white ceramic cup of hot black coffee on a saucer on a cafe table",
    "cold": "a person wearing a thick winter coat, knitted scarf, and gloves shivering in snowy cold weather",
    "computer": "a modern silver laptop computer open on a clean office desk with a mouse",
    "cooking": "a young woman in an apron cooking vegetables in a frying pan on a kitchen stove",
    "cut": "two hands using stainless steel scissors to neatly cut a sheet of white paper",
    "desk": "a clean wooden study desk with a lamp and notebook in a bright room",
    "dog": "a friendly brown shiba dog walking on a leash beside a person in a green park",
    "door": "a clean modern wooden entrance door with a metal handle slightly ajar",
    "drink": "a young man drinking iced orange juice through a straw from a clear glass",
    "eat": "a young woman sitting at a dining table eating rice with chopsticks from a bowl",
    "egg": "fresh brown eggs and a sunny-side-up fried egg cooking in a frying pan",
    "fever": "a sick person resting in bed with a cooling patch on forehead and holding a thermometer",
    "fire": "bright orange flames and smoke rising from a burning house window with a red fire truck nearby",
    "fish": "fresh whole silver fish arranged on ice at a clean seafood market counter",
    "flower": "colorful blooming spring flowers in a sunny garden bed",
    "garbage": "tied plastic trash bags placed neatly at a clean neighborhood garbage collection spot",
    "gift": "a neatly wrapped present box with a red satin ribbon bow on a table",
    "glasses": "a pair of clean black-framed eyeglasses resting on an open book",
    "hat": "a person wearing a wide-brimmed straw sun hat outdoors on a bright sunny day",
    "hospital": "a clean modern white hospital building exterior with a red medical cross emblem",
    "hot": "a man wiping sweat off his forehead under a bright blazing summer sun",
    "key": "a shiny brass house key with a small wooden keychain resting on a table",
    "laugh": "three happy young friends laughing joyfully together outdoors",
    "letter": "a sealed white paper envelope with a postage stamp and a fountain pen on a desk",
    "listen": "a young woman wearing over-ear headphones smiling while listening to music",
    "map": "an open folded paper city street map spread out on a wooden table with a compass",
    "meat": "fresh sliced raw beef and pork cuts packaged neatly on a tray at a supermarket",
    "medicine": "white medicine tablets and capsules next to a glass of water on a table",
    "milk": "a cold glass of fresh white milk beside a milk carton on a breakfast table",
    "moon": "a bright glowing full moon and stars in a clear dark night sky",
    "mountain": "a scenic majestic snow-capped mountain peak under a clear blue sky",
    "newspaper": "a folded printed broadsheet newspaper lying next to a coffee cup on a morning table",
    "no_smoking": "a clear circular red prohibition no-smoking icon sign with a crossed-out cigarette on a white wall",
    "notebook": "an open spiral-bound lined paper notebook with a ballpoint pen on a desk",
    "orange": "fresh ripe orange mandarin fruits with leaves in a small woven basket",
    "park": "a peaceful green city park with walking paths, trees, and wooden benches in sunlight",
    "pay": "a customer handing cash yen bills to a smiling cashier at a shop register",
    "pen": "a wooden yellow graphite pencil and a pen resting on white paper",
    "phone": "a person holding a modern black smartphone in hand making a phone call",
    "post_office": "a clean neighborhood post office building with a classic red mailbox outside",
    "pray": "a person standing respectfully with palms pressed together praying in front of a wooden shrine gate",
    "rain": "heavy rain falling on a city street with wet pavement and rain puddles",
    "read": "a young woman sitting quietly in a cozy chair reading an open hardcover book",
    "rice": "a steaming white ceramic bowl of cooked white rice with wooden chopsticks",
    "river": "a clear blue river flowing gently between green grass banks with a person fishing",
    "run": "a young man in athletic sportswear jogging along a sunlit park path",
    "sakura": "pink cherry blossom sakura trees in full bloom along a sunny spring walkway",
    "school": "a clean two-story school building with large windows and a courtyard in daylight",
    "sea": "a bright blue ocean beach with gentle white waves and golden sand in summer",
    "ship": "a large white passenger ferry boat sailing across calm blue ocean water",
    "shirt": "a neat crisp blue button-up collared shirt on a wooden hanger",
    "shoes": "a pair of clean modern running sneakers placed neatly on an entryway floor",
    "shopping": "a smiling young woman carrying colorful paper shopping bags in a bright mall",
    "sing": "a young woman holding a microphone singing happily on a brightly lit stage",
    "sleep": "a young man sleeping peacefully under a blanket on a bed with eyes closed",
    "snow": "white snow falling gently over houses and pine trees in winter",
    "speak": "two friendly young coworkers talking and gesturing naturally face-to-face",
    "stairs": "a clean indoor building staircase with wooden handrails going up to the next floor",
    "straight": "a clear green road arrow pointing straight ahead on a clean paved street",
    "study": "a young student sitting at a desk studying with an open textbook and pencil",
    "sun": "a bright golden sun shining in a clear blue sky over a green meadow",
    "supermarket": "a bright clean supermarket grocery store interior aisle with fresh produce shelves",
    "swim": "a swimmer swimming freestyle in a clear blue indoor swimming pool",
    "taxi": "a clean yellow-and-black city taxi cab waiting along the curb in daylight",
    "tea": "a traditional ceramic teapot pouring hot green tea into a small teacup",
    "ticket": "two printed paper movie or train admission tickets held in hand",
    "train": "a sleek silver commuter train arriving at an outdoor railway station platform",
    "tree": "a tall lush green leafy tree standing in a sunny park lawn",
    "turn_left": "a clean circular blue traffic sign with a bold white arrow curving left at an intersection",
    "turn_right": "a clean circular blue traffic sign with a bold white arrow curving right at an intersection",
    "tv": "a family sitting on a living room sofa watching a flat-screen television",
    "umbrella": "a person walking in the rain holding an open blue umbrella",
    "v_bow": "a polite store clerk in uniform bowing respectfully at a 30-degree angle to greet a customer",
    "v_brush": "a young man standing in front of a bathroom mirror brushing his teeth with a toothbrush",
    "v_carry": "a worker lifting and carrying a large brown cardboard moving box with both arms",
    "v_climb": "a young woman walking upward step by step up a bright indoor staircase",
    "v_close": "a person's hand firmly sliding and closing a wooden room door shut",
    "v_cross": "pedestrians walking across a white striped zebra crosswalk on a city street",
    "v_cry": "a sad young woman wiping tears from her eyes with a tissue",
    "v_dance": "a joyful young woman dancing energetically with arms raised to music",
    "v_drop": "a person looking surprised as a leather wallet slips from their hand and falls toward the floor",
    "v_handwash": "two hands washing thoroughly with white soap foam under running tap water at a sink",
    "v_lineup": "several customers standing patiently in a neat single-file line outside a shop entrance",
    "v_open": "a person gripping a silver door handle and swinging a wooden room door wide open",
    "v_pickup": "a young man bending down on a sidewalk to pick up a dropped leather wallet from the ground",
    "v_pull": "a young woman leaning back slightly and pulling a heavy glass door open toward herself by the handle",
    "v_push": "a young man leaning forward and pushing hard with both hands against a heavy wooden door",
    "v_scold": "a stern office manager pointing and scolding an apologetic young employee at a desk",
    "v_takeoff": "a person sitting at a wooden home entryway bending down to take off their leather shoes",
    "v_takephoto": "a smiling tourist holding up a camera to take a photo of scenic mountains",
    "v_think": "a young man sitting at a desk resting his chin on his hand thinking deeply over a paper",
    "v_throw": "a person dropping a crumpled paper and plastic bottle into a recycling trash bin",
    "v_turnoff": "a hand pressing a wall light switch off in a dimly lit bedroom at night",
    "v_turnon": "a hand pressing a wall light switch on illuminating a bright warm living room",
    "v_wake": "a young man sitting up in bed stretching his arms awake next to a morning bedside clock",
    "v_wear": "a young man putting on a crisp clean white collared dress shirt",
    "v_yawn": "a sleepy young office worker covering his mouth while yawning tiredly",
    "wait": "a young woman standing calmly beside a bus stop pole waiting for a bus",
    "walk": "a young man with a backpack walking briskly along a sunny sidewalk toward a station",
    "wallet": "a neat brown leather bifold wallet resting on a clean wooden desk",
    "wash": "two hands rinsing soap suds under clean running water from a bathroom faucet",
    "water": "a crystal clear glass filled with cold fresh water and ice cubes on a table",
    "window": "a person sliding open a bright glass apartment window letting fresh air in",
    "write": "a close-up of a hand holding a black pen writing neatly in an open notebook",
}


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

    items = sorted(PROMPTS.items())
    todo = [
        (k, STYLE + pr)
        for k, pr in items
        if not (os.path.exists(os.path.join(OUT_DIR, f"{k}.jpg")) and os.path.getsize(os.path.join(OUT_DIR, f"{k}.jpg")) > 8000)
    ]
    already = len(items) - len(todo)
    print(f"Total vocab images: {len(items)} | Already done: {already} | To generate: {len(todo)} | Accounts: {len(accounts)}", flush=True)

    done_now = 0
    t0 = time.time()
    for k, prompt in todo:
        fn = f"{k}.jpg"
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
        if ok and (done_now <= 3 or done_now % 10 == 0 or done_now == len(todo)):
            tot_done = already + done_now
            print(f"[{tot_done}/{len(items)}] {tot_done/len(items)*100:5.1f}% | {fn} | {time.time()-t0:.0f}s", flush=True)

    print(f"COMPLETE! {already + done_now}/{len(items)} vocab images ready in {time.time()-t0:.0f}s.", flush=True)


if __name__ == "__main__":
    main()
