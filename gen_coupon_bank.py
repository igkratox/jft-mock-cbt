#!/usr/bin/env python3
"""
Generate 15 Dedicated JFT-Basic A2 Coupon Mocks (c01..c15):
- 2 Easy (c01-c02), 7 Medium (c03-c09), 6 Hard (c10-c15)
- 12 Unique Coupons per mock = 180 Coupons total
- 2 Questions per coupon = 24 Questions per mock = 360 Questions total
- Outputs data/coupons/c01.json..c15.json, data/coupons/index.json,
  and GEMINI_COUPON_PROMPTS.md for exact Japanese coupon image generation.
Uses OmniRoute (http://localhost:20128/v1) with auto-resume.
"""

import argparse
import json
import os
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path("/data/data/com.termux/files/home/jft-mock-cbt")
OUT_DIR = ROOT / "data" / "coupons"


def _load_env_key(name: str, default: str = "") -> str:
    if os.environ.get(name):
        return os.environ[name]
    env_file = ROOT / ".env.local"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == name:
                return v.strip().strip("\"'")
    return default


OMNIROUTE_URL = "http://localhost:20128/v1/chat/completions"
API_KEY = _load_env_key("OMNIROUTE_API_KEY", "omniroute")
MODEL = "jft-free-combo"

MOCK_SPECS = [
    ("c01", "Coupon Mock #01 · Cafe & Bakery Basics", "easy", "Cafe, bakery, coffee & drink coupons (single condition: date or min spend)"),
    ("c02", "Coupon Mock #02 · Konbini & Daily Shops", "easy", "Convenience store, bento & snack coupons (single condition)"),
    ("c03", "Coupon Mock #03 · Restaurant & Lunch Deals", "medium", "Teishoku, ramen & family restaurant coupons (weekday-only + time window)"),
    ("c04", "Coupon Mock #04 · Supermarket & Drugstore", "medium", "Grocery & drugstore coupons (excluded items 対象外 + min spend)"),
    ("c05", "Coupon Mock #05 · App & QR Member Coupons", "medium", "Smartphone app coupons (1-time use, screen presentation, member-only)"),
    ("c06", "Coupon Mock #06 · Cinema, Museum & Leisure", "medium", "Movie theater, zoo, museum & karaoke coupons (student/senior/holiday rules)"),
    ("c07", "Coupon Mock #07 · Fashion & Shopping Mall", "medium", "Clothing, shoes & department store coupons (sale items excluded, point bonus)"),
    ("c08", "Coupon Mock #08 · Transport, Bus & Rental", "medium", "Train pass, airport bus, bicycle & luggage storage coupons"),
    ("c09", "Coupon Mock #09 · Takeout vs Eat-in Traps", "medium", "Fast food & cafe coupons with eat-in vs takeout & set-menu exclusions"),
    ("c10", "Coupon Mock #10 · Multi-Condition Dining", "hard", "Izakaya & buffet coupons (group limits, reservation required, last-order cutoff)"),
    ("c11", "Coupon Mock #11 · Holiday & Calendar Traps", "hard", "Coupons with 土日祝除く, お盆/年末年始 exclusions, and exact date-range math"),
    ("c12", "Coupon Mock #12 · Combination & Stack Traps", "hard", "他の割引と併用不可, stamp cards, and percentage vs yen-off calculation"),
    ("c13", "Coupon Mock #13 · Delivery & Online Orders", "hard", "Food delivery & online shop coupons (delivery fee excluded, first-order only)"),
    ("c14", "Coupon Mock #14 · Service, Salon & Clinic", "hard", "Haircut, laundry, gym & dental coupons (first-time/booking/gender/day rules)"),
    ("c15", "Coupon Mock #15 · Final Boss Mixed Traps", "hard", "Hardest JFT-Basic A2 multi-trap coupons combining dates, exclusions & math"),
]

THEMES_BY_SLOT = [
    "Coffee Shop / Bakery",
    "Ramen / Curry / Gyudon Restaurant",
    "Supermarket / Grocery Store",
    "Drugstore / Pharmacy",
    "Convenience Store (Konbini)",
    "Fast Food / Burger / Pizza",
    "Clothing / Shoe Store",
    "Movie Theater / Karaoke / Bowling",
    "Bookstore / Stationery / 100-yen Shop",
    "Museum / Aquarium / Onsen",
    "Delivery / Takeout Bento Shop",
    "Hair Salon / Coin Laundry / Bicycle Shop",
]

SYSTEM_PROMPT = """You are an expert JFT-Basic (A2) exam author creating authentic Japanese coupon reading questions for Bangladeshi students.
Given a mock theme, difficulty tier ("easy", "medium", or "hard"), slot index, and a list of already-used store names to avoid, generate ONE unique Japanese coupon and TWO distinct JFT-Basic A2 comprehension questions about it.

Return ONLY valid JSON with this exact schema:
{
  "store_name": "Japanese store name (e.g., さくらベーカリー)",
  "card": {
    "type": "coupon",
    "badge": "COUPON / 割引券 / アプリ限定 etc.",
    "title": "Short Japanese title on coupon (e.g., 全品 20% OFF)",
    "body": "Exact Japanese coupon text (4-7 short lines separated by \\n: discount offer, 有効期限, 利用条件, 対象外, 注意事項). Use natural A2 Japanese with spaces between words where helpful, or clean standard Japanese."
  },
  "gemini_image_prompt": "Detailed English prompt for Gemini image generator to render a clean, realistic Japanese retail coupon card showing the EXACT Japanese text from card.title and card.body clearly and legibly, flat-lay/UI coupon card style, high contrast, no gibberish.",
  "q1": {
    "prompt": "Read the coupon and answer.",
    "jp": "Natural A2 Japanese scenario + question (e.g., 土曜日に 500円の パンを 買います。この クーポンは 使えますか。)",
    "opts": ["3 natural Japanese options (NO A/B/C prefix)"],
    "ans": 0,
    "exp": "Clear 1-2 line Bangladeshi Bangla explanation referencing the exact coupon rule."
  },
  "q2": {
    "prompt": "Read the coupon and answer.",
    "jp": "A SECOND DIFFERENT Japanese question testing another detail/condition/math on the SAME coupon.",
    "opts": ["3 natural Japanese options (NO A/B/C prefix)"],
    "ans": 1,
    "exp": "Clear 1-2 line Bangladeshi Bangla explanation for Q2."
  }
}

Rules:
- easy: 1 clear condition (e.g., valid dates OR min spend).
- medium: 2 conditions (e.g., weekday-only + excluded item 対象外, or time window + 1-per-person).
- hard: 2-3 interacting traps (e.g., 土日祝除く + 他の割引と併用不可 + price calculation or eat-in vs takeout).
- All Japanese text in card.body MUST be 100% consistent with q1 and q2 answers! Double-check math and dates.
- "ans" must be integer 0, 1, or 2. "opts" must have exactly 3 distinct strings.
"""


def call_omniroute(payload_info: dict) -> dict:
    payload = json.dumps(
        {
            "model": MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps(payload_info, ensure_ascii=False)},
            ],
            "temperature": 0.45,
            "response_format": {"type": "json_object"},
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        OMNIROUTE_URL,
        data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {API_KEY}"},
    )
    with urllib.request.urlopen(req, timeout=70) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return json.loads(data["choices"][0]["message"]["content"])


def validate_coupon(res: dict) -> list[str]:
    errs = []
    if not isinstance(res, dict):
        return ["not a dict"]
    if not res.get("store_name"):
        errs.append("missing store_name")
    card = res.get("card") or {}
    if not card.get("title") or not card.get("body"):
        errs.append("missing card title/body")
    if not res.get("gemini_image_prompt"):
        errs.append("missing gemini_image_prompt")
    for qk in ("q1", "q2"):
        q = res.get(qk)
        if not isinstance(q, dict):
            errs.append(f"missing {qk}")
            continue
        opts = q.get("opts")
        ans = q.get("ans")
        if not q.get("jp") or not q.get("exp"):
            errs.append(f"{qk} missing jp/exp")
        if not isinstance(opts, list) or len(opts) != 3 or len(set(opts)) != 3:
            errs.append(f"{qk} opts must be 3 unique strings")
        if not isinstance(ans, int) or ans not in (0, 1, 2):
            errs.append(f"{qk} ans must be 0, 1, or 2")
    return errs


def export_prompts_and_index():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    index_items = []
    all_coupons = []
    for mid, title, tier, desc in MOCK_SPECS:
        p = OUT_DIR / f"{mid}.json"
        if not p.exists():
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        qs = data.get("questions", [])
        index_items.append(
            {
                "id": mid,
                "title": title,
                "subtitle": f"{len(qs)//2} Coupons · {len(qs)} Questions · {tier.title()} Tier",
                "tier": tier,
                "totalQ": len(qs),
                "couponCount": len(qs) // 2,
                "timeMin": 20,
            }
        )
        seen = set()
        for q in qs:
            cid = q.get("couponId")
            if not cid or cid in seen:
                continue
            seen.add(cid)
            all_coupons.append((cid, q.get("storeName", ""), q.get("card") or {}, q.get("geminiPrompt", "")))

    prompt_lines = [
        "# Gemini Sequential Image Prompts — All 180 JFT Coupon Cards (18 Batches of 10)",
        "",
        "Copy-paste **one whole Batch** at a time into Gemini (Nano Banana / Imagen). Each batch has the automation header at the top so Gemini generates all 10 images sequentially one by one in a single turn.",
        "",
        "Save each downloaded image inside `~/jft-mock-cbt/images/coupon_cards/` (or tell me the folder where you saved them and I'll auto-rename/OCR-verify/wire them).",
        "",
        "---",
        "",
    ]
    for b_start in range(0, len(all_coupons), 10):
        batch = all_coupons[b_start : b_start + 10]
        b_num = b_start // 10 + 1
        first_id, last_id = batch[0][0], batch[-1][0]
        prompt_lines.append(f"## BATCH {b_num} (Images {b_start+1}–{b_start+len(batch)}: {first_id} – {last_id})")
        prompt_lines.append("")
        prompt_lines.append("```text")
        prompt_lines.append("AUTOMATION INSTRUCTION:")
        prompt_lines.append(
            f"Generate the following {len(batch)} images ONE BY ONE sequentially in this single response "
            f"(Image 1 first, then Image 2 ... all the way through Image {len(batch)})."
        )
        prompt_lines.append(
            "Do NOT stop, ask for confirmation, or combine multiple items into one image. "
            "Generate each numbered item as its own separate, standalone 4:3 landscape image."
        )
        prompt_lines.append(
            "Style for ALL images: Clean, authentic Japanese retail coupon / app voucher / discount ticket. "
            "Crisp, 100% legible Japanese text with accurate kanji/kana/numbers, clean layout, high contrast, no watermarks, no extra gibberish text."
        )
        prompt_lines.append("")
        for idx, (cid, store, card, gprompt) in enumerate(batch, 1):
            prompt_lines.append(f"Image {idx} ({cid} - {store}):")
            prompt_lines.append(f"Header/Badge: 「{card.get('badge', 'COUPON')}」 | Title: 「{card.get('title', '')}」")
            prompt_lines.append("Exact Japanese Text to Display:")
            prompt_lines.append(card.get("body", ""))
            prompt_lines.append(f"Visual Style: {gprompt}")
            prompt_lines.append("")
        prompt_lines.append("```")
        prompt_lines.append("")

    (OUT_DIR / "index.json").write_text(json.dumps(index_items, ensure_ascii=False, indent=2), encoding="utf-8")
    (ROOT / "GEMINI_COUPON_PROMPTS.md").write_text("\n".join(prompt_lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mocks", nargs="*", help="Subset like c01 c02 (default: all c01..c15)")
    args = ap.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    target_ids = set(args.mocks) if args.mocks else {m[0] for m in MOCK_SPECS}
    used_stores = []

    for m_idx, (mid, title, tier, desc) in enumerate(MOCK_SPECS):
        out_path = OUT_DIR / f"{mid}.json"
        if out_path.exists():
            cur = json.loads(out_path.read_text(encoding="utf-8"))
            for q in cur.get("questions", []):
                if q.get("storeName") and q["storeName"] not in used_stores:
                    used_stores.append(q["storeName"])
        else:
            cur = {
                "id": mid,
                "title": title,
                "tier": tier,
                "subtitle": desc,
                "timeMin": 20,
                "sections": [{"name": "Coupon & Notice Reading", "timeMin": 20, "questions": []}],
                "questions": [],
            }

        if mid not in target_ids:
            continue

        qs = cur["questions"]
        done_coupons = len(qs) // 2
        print(f"Processing {mid} ({tier}): {done_coupons}/12 coupons done", flush=True)

        for slot in range(done_coupons, 12):
            cpn_num = m_idx * 12 + slot + 1
            cid = f"CPN_{cpn_num:03d}"
            req_info = {
                "mock_id": mid,
                "tier": tier,
                "mock_focus": desc,
                "slot_category": THEMES_BY_SLOT[slot],
                "coupon_id": cid,
                "avoid_store_names": used_stores[-40:],
            }
            for attempt in range(1, 5):
                try:
                    res = call_omniroute(req_info)
                    errs = validate_coupon(res)
                    if errs:
                        raise ValueError("; ".join(errs))
                    used_stores.append(res["store_name"])
                    for qi, qk in enumerate(("q1", "q2"), 1):
                        qobj = res[qk]
                        qs.append(
                            {
                                "id": f"{mid}_c{slot+1:02d}_q{qi}",
                                "couponId": cid,
                                "storeName": res["store_name"],
                                "cat": "Reading",
                                "diff": tier,
                                "prompt": qobj.get("prompt", "Read the coupon and answer."),
                                "jp": qobj["jp"],
                                "opts": qobj["opts"],
                                "ans": qobj["ans"],
                                "exp": qobj["exp"],
                                "cardImg": f"images/coupon_cards/{cid}.jpg",
                                "card": res["card"],
                                "geminiPrompt": res["gemini_image_prompt"],
                            }
                        )
                    cur["sections"][0]["questions"] = qs
                    out_path.write_text(json.dumps(cur, ensure_ascii=False, indent=2), encoding="utf-8")
                    print(f"  [{mid} {slot+1}/12] {cid} ({res['store_name']}) OK", flush=True)
                    time.sleep(0.3)
                    break
                except Exception as e:
                    print(f"  [{mid} {slot+1}/12] {cid} retry {attempt}/4: {e}", flush=True)
                    time.sleep(2 * attempt)

        export_prompts_and_index()

    export_prompts_and_index()
    print("Exported data/coupons/index.json and GEMINI_COUPON_PROMPTS.md", flush=True)


if __name__ == "__main__":
    main()
