#!/usr/bin/env python3
"""
Generate 15 Dedicated JFT-Basic A2 Reading Mocks (r01..r15) covering ALL 30 JFT Reading Topics:
- Keeps CPN_001..CPN_010 from c01.json (Batch 1 already generated!) as first 10 cards of r01
- Generates remaining 170 unique cards (RD_011..RD_180) across all 30 real JFT-Basic topics
- 2 Easy (r01-r02), 7 Medium (r03-r09), 6 Hard (r10-r15)
- 12 unique cards x 2 questions = 24 questions per mock (360 questions total)
- Outputs data/reading_bank/r01.json..r15.json, index.json, and GEMINI_READING_PROMPTS.md (10-by-10 batches)
"""

import argparse
import json
import os
import time
import urllib.request
from pathlib import Path

ROOT = Path("/data/data/com.termux/files/home/jft-mock-cbt")
OUT_DIR = ROOT / "data" / "reading_bank"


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

TOPICS_30 = [
    ("COUPON", "Coupon (クーポン): expiry date, day/time limit, yen/percent off, minimum spend, exclusions 対象外"),
    ("STORE_SALE", "Store Discount / Sale Poster (セール): 半額, 2割引, タイムセール, 会員割引, 2つ買うと1つ無料"),
    ("MENU", "Restaurant / Cafe Menu (メニュー): set contents, 税込 price, 大盛り, lunch time, allergy/meat info, 売り切れ"),
    ("STORE_NOTICE", "Store Notice (お知らせ): 定休日, 営業時間, 臨時休業, 改装工事, 移転 address change"),
    ("OFFICE_FACTORY", "Office / Factory Notice: meeting time/place, shift, 休み, safety rules, 立入禁止"),
    ("SCHOOL_NOTICE", "School Notice: class/room change, exam schedule, what to bring, submission deadline"),
    ("APARTMENT_NOTICE", "Apartment Notice: ゴミ出し day & sorting rules, 断水 water cut, 停電 power outage, noise rules"),
    ("STATION_BUS", "Station / Bus Info: 時刻表 timetable, platform/のりば, 遅延 delay, 運休 suspension, fare"),
    ("EVENT_POSTER", "Event Poster: date, venue, fee, 予約 booking rule, rain plan 雨天中止/室内"),
    ("HOSPITAL_CLINIC", "Hospital / Clinic: hours, 受付 reception cutoff, 休診日, medicine dosage (1日3回 食後)"),
    ("LIBRARY_PUBLIC", "Library / Public Place: card needed, max books & days, 禁煙, photo/food prohibited"),
    ("DELIVERY_SLIP", "Delivery Slip (不在票): redelivery time slots, tracking/phone number, storage deadline"),
    ("MESSAGE_EMAIL", "Message / Email / Memo: sender, requested action, when, where"),
    ("JOB_AD", "Part-Time Job Ad (アルバイト募集): 時給 hourly wage, work days/hours, requirements, transport fee"),
    ("PRODUCT_LABEL", "Product / Food Label: 賞味期限/消費期限, storage method (要冷蔵), microwave watts & minutes"),
    ("RESERVATION", "Restaurant Reservation Confirmation: party size, date/time, cancellation fee/deadline"),
    ("TICKET", "Ticket (チケット): 大人/子供 price, seat number, gate/entrance, 当日券 vs 前売券"),
    ("RECEIPT", "Receipt (レシート): total 合計, お釣り change, items bought, tax 8%/10%"),
    ("PRICE_TABLE", "Price Table (料金表): hourly/weekend rates for karaoke, gym, or parking"),
    ("FLOOR_GUIDE", "Map / Floor Guide (フロアガイド): what is on each floor (1F-5F, B1F), toilet, 出口, 非常口"),
    ("SIGN_BOARD", "Sign / Door Notice (看板・張り紙): 押す/引く, 故障中 out of order, 使用中, 土足厳禁"),
    ("ATM_MACHINE", "ATM / Ticket Machine Screen: which button to press, step order, fee/PIN notice"),
    ("APPLIANCE_GUIDE", "Use Instruction: washing machine, rice cooker, or aircon remote buttons/modes"),
    ("RECIPE", "Simple Recipe (レシピ): ingredients, quantities, step-by-step cooking order"),
    ("WEATHER", "Weather Forecast (天気予報): sunny/rain/wind, high/low temp, umbrella/laundry advice"),
    ("DISASTER_NOTICE", "Disaster / Safety Notice: 地震/台風 preparation, 避難場所 evacuation shelter, emergency kit"),
    ("COURSE_AD", "Class / Japanese Course Ad: schedule days, fee, level, enrollment deadline"),
    ("LOST_ITEM", "Lost Item Notice (忘れ物のお知らせ): what was found, where, pickup location/contact"),
    ("VOLUNTEER_CIRCLE", "Volunteer / Community Circle Recruit: who can join, when, where, how to apply"),
    ("BANK_CITY_OFFICE", "Bank / Post Office / City Office: open hours, required documents (在留カード/印鑑), fee"),
    ("SNS_LINE_CHAT", "SNS / LINE Group Chat: meetup time/place change, who is bringing what, reply deadline"),
    ("UTILITY_BILL", "Utility Bill / Payment Slip (公共料金・振込用紙): gas/water/electricity amount, 支払期限 due date, konbini pay"),
    ("POINT_STAMP_CARD", "Stamp / Point Card (スタンプカード): stamps needed for reward, expiry, ポイント2倍 day"),
    ("HOTEL_STAY_GUIDE", "Hotel / Ryokan Guide (宿泊案内): check-in/out time, breakfast hours, key/Wi-Fi rules"),
    ("HEALTH_CHECKUP", "Health Checkup Notice (健康診断): fasting rule 食事制限, urine sample, date/time, items to bring"),
    ("GARBAGE_CALENDAR", "Garbage & Recycling Calendar (ゴミ収集カレンダー): 燃える/燃えない/資源ゴミ days, 8:00 AM cutoff"),
    ("MOBILE_SIM_FLYER", "Mobile / SIM Plan Flyer (携帯プラン): monthly GB, yen/month, campaign condition, contract rule"),
    ("CLEANING_CARE_TAG", "Cleaning Slip / Care Tag (クリーニング伝票・洗濯表示): pickup date, dry-clean only, coin laundry"),
    ("BICYCLE_PARKING", "Bicycle / Parking Notice (駐輪場・駐車場): 1-day vs monthly fee, sticker rule, 撤去 towing notice"),
    ("POST_PACKAGE_FORM", "Post / Parcel Form (ゆうパック伝票): delivery date/time slot 午前中/18-20時, ワレモノ fragile, COD"),
    ("CAMPAIGN_LOTTERY", "Campaign / Lottery (抽選キャンペーン): who can enter, minimum spend, entry deadline, prize"),
    ("SECOND_HAND_FREE", "Second-hand / Free Item Board (あげます・ゆずります): item condition, price/free, pickup place/time"),
    ("ROOM_RENT_AD", "Room / Apartment Rent Ad (賃貸・部屋情報): 家賃 monthly rent, 管理費, walking minutes from station, deposit"),
    ("SALARY_TIMESHEET", "Salary Slip / Time Sheet (給与明細・シフト表): hours worked, hourly wage, overtime, net pay"),
    ("POOL_ONSEN_RULE", "Swimming Pool / Onsen Rules (プール・温泉の注意): swim cap, no tattoos, shower first, no phones"),
    ("APP_WEB_SCREEN", "App / Website Screen (予約・注文画面): which button to tap for booking, changing, or canceling"),
]

MOCK_SPECS = [
    ("r01", "Reading Bank #01 · Coupons & Store Sales", "easy"),
    ("r02", "Reading Bank #02 · Daily Menus, Notices & Labels", "easy"),
    ("r03", "Reading Bank #03 · Town Life: Shops, Apartments & Trash", "medium"),
    ("r04", "Reading Bank #04 · Transport, Tickets & Floor Guides", "medium"),
    ("r05", "Reading Bank #05 · Work, School & Email Memos", "medium"),
    ("r06", "Reading Bank #06 · Clinic, Library & Public Rules", "medium"),
    ("r07", "Reading Bank #07 · Delivery Slips, Receipts & Price Tables", "medium"),
    ("r08", "Reading Bank #08 · Machines, Appliances & Recipes", "medium"),
    ("r09", "Reading Bank #09 · Weather, Events & Courses", "medium"),
    ("r10", "Reading Bank #10 · Multi-Trap Notices & Schedules", "hard"),
    ("r11", "Reading Bank #11 · Timetable, Reservation & Math Traps", "hard"),
    ("r12", "Reading Bank #12 · City Office, Bank & Job Ad Traps", "hard"),
    ("r13", "Reading Bank #13 · Disaster, Hospital & Label Traps", "hard"),
    ("r14", "Reading Bank #14 · Apartment, Office & Machine Traps", "hard"),
    ("r15", "Reading Bank #15 · Final Boss All-30-Topics Challenge", "hard"),
]

SYSTEM_PROMPT = """You are an expert JFT-Basic (A2) exam author creating authentic Japanese reading comprehension cards and questions for Bangladeshi students.
Given a specific JFT-Basic document topic, difficulty tier ("easy", "medium", or "hard"), and card ID, generate ONE realistic Japanese document/sign/notice/receipt/timetable/etc. and TWO distinct JFT-Basic A2 comprehension questions about it.

Return ONLY valid JSON with this exact schema:
{
  "place_or_title": "Short Japanese title/place name (e.g., さくら市役所 / JR新宿駅時刻表 / ヤマダ電機レシート)",
  "card": {
    "type": "notice",
    "badge": "Short Japanese category badge (e.g., お知らせ / 時刻表 / レシート / 不在票 / メニュー / 求人)",
    "title": "Short Japanese header shown prominently on the document",
    "body": "Exact Japanese text on the document (5-8 crisp lines separated by \\n with realistic times, dates, prices, rules, or table rows)."
  },
  "gemini_image_prompt": "Detailed English prompt for Gemini image generator to render an authentic, realistic Japanese document/sign/screen/poster/receipt/label matching the topic, displaying the EXACT Japanese text from card.title and card.body clearly and legibly, high contrast, no gibberish.",
  "q1": {
    "prompt": "Read the document and answer.",
    "jp": "Natural A2 Japanese scenario + question about the document.",
    "opts": ["3 natural Japanese options (NO A/B/C prefix)"],
    "ans": 0,
    "exp": "Clear 1-2 line Bangladeshi Bangla explanation referencing the exact line in the document."
  },
  "q2": {
    "prompt": "Read the document and answer.",
    "jp": "A SECOND DIFFERENT Japanese question testing another detail, condition, or calculation on the SAME document.",
    "opts": ["3 natural Japanese options (NO A/B/C prefix)"],
    "ans": 1,
    "exp": "Clear 1-2 line Bangladeshi Bangla explanation for Q2."
  }
}

Rules:
- easy: 1 clear condition/fact to find.
- medium: 2 conditions or comparing two rows/times/prices.
- hard: 2-3 interacting conditions, exceptions (除く/対象外/場合のみ), or time/price math.
- All Japanese text in card.body MUST be 100% consistent with q1 and q2 answers!
- "ans" must be integer 0, 1, or 2. "opts" must have exactly 3 distinct strings.
"""


def call_omniroute(payload_info: dict, model: str = MODEL) -> dict:
    payload = json.dumps(
        {
            "model": model,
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


def validate_card(res: dict) -> list[str]:
    errs = []
    if not isinstance(res, dict):
        return ["not a dict"]
    if not res.get("place_or_title"):
        errs.append("missing place_or_title")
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


def seed_r01_from_c01():
    r01_path = OUT_DIR / "r01.json"
    c01_path = ROOT / "data" / "coupons" / "c01.json"
    if r01_path.exists() or not c01_path.exists():
        return
    c01 = json.loads(c01_path.read_text(encoding="utf-8"))
    qs = []
    for q in c01.get("questions", []):
        if q.get("couponId") in {f"CPN_{i:03d}" for i in range(1, 11)}:
            q2 = dict(q)
            q2["cardId"] = q["couponId"]
            q2["topic"] = "COUPON"
            qs.append(q2)
    r01 = {
        "id": "r01",
        "title": MOCK_SPECS[0][1],
        "tier": "easy",
        "subtitle": "Batch 1 Coupons (CPN_001-010) + Store Sales",
        "timeMin": 20,
        "sections": [{"name": "JFT Reading Topics", "timeMin": 20, "questions": qs}],
        "questions": qs,
    }
    r01_path.write_text(json.dumps(r01, ensure_ascii=False, indent=2), encoding="utf-8")


def export_prompts_and_index():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    index_items = []
    all_cards = []
    for mid, title, tier in MOCK_SPECS:
        p = OUT_DIR / f"{mid}.json"
        if not p.exists():
            continue
        data = json.loads(p.read_text(encoding="utf-8"))
        qs = data.get("questions", [])
        index_items.append(
            {
                "id": mid,
                "title": title,
                "subtitle": f"{len(qs)//2} Cards · {len(qs)} Questions · {tier.title()} Tier",
                "tier": tier,
                "totalQ": len(qs),
                "cardCount": len(qs) // 2,
                "timeMin": 20,
            }
        )
        seen = set()
        for q in qs:
            cid = q.get("cardId") or q.get("couponId")
            if not cid or cid in seen:
                continue
            seen.add(cid)
            all_cards.append((cid, q.get("topic", "COUPON"), q.get("storeName", ""), q.get("card") or {}, q.get("geminiPrompt", "")))

    prompt_lines = [
        "# Gemini Sequential Image Prompts — All 180 JFT Reading Cards (30 Topics · 18 Batches of 10)",
        "",
        "Copy-paste **one whole Batch** at a time into Gemini. Batch 1 (`CPN_001–CPN_010`) is already done!",
        "Save images inside `~/jft-mock-cbt/images/reading_cards/` (or `coupon_cards/` for Batch 1).",
        "",
        "---",
        "",
    ]
    for b_start in range(0, len(all_cards), 10):
        batch = all_cards[b_start : b_start + 10]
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
            "Style for ALL images: Authentic, realistic Japanese real-life document / signage / receipt / timetable / notice / app screen. "
            "Crisp, 100% legible Japanese text with accurate kanji/kana/numbers, clean layout, high contrast, no watermarks, no extra gibberish text."
        )
        prompt_lines.append("")
        for idx, (cid, topic, store, card, gprompt) in enumerate(batch, 1):
            prompt_lines.append(f"Image {idx} ({cid} [{topic}] - {store}):")
            prompt_lines.append(f"Header/Badge: 「{card.get('badge', 'お知らせ')}」 | Title: 「{card.get('title', '')}」")
            prompt_lines.append("Exact Japanese Text to Display:")
            prompt_lines.append(card.get("body", ""))
            prompt_lines.append(f"Visual Style: {gprompt}")
            prompt_lines.append("")
        prompt_lines.append("```")
        prompt_lines.append("")

    (OUT_DIR / "index.json").write_text(json.dumps(index_items, ensure_ascii=False, indent=2), encoding="utf-8")
    (ROOT / "GEMINI_READING_PROMPTS.md").write_text("\n".join(prompt_lines), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mocks", nargs="*", help="Subset like r01 r02 (default: all r01..r15)")
    ap.add_argument("--model", default="gh/gpt-4.1", help="OmniRoute model (default: gh/gpt-4.1)")
    args = ap.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    seed_r01_from_c01()
    target_ids = set(args.mocks) if args.mocks else {m[0] for m in MOCK_SPECS}
    used_titles = []

    for m_idx, (mid, title, tier) in enumerate(MOCK_SPECS):
        out_path = OUT_DIR / f"{mid}.json"
        if out_path.exists():
            cur = json.loads(out_path.read_text(encoding="utf-8"))
            for q in cur.get("questions", []):
                if q.get("storeName") and q["storeName"] not in used_titles:
                    used_titles.append(q["storeName"])
        else:
            cur = {
                "id": mid,
                "title": title,
                "tier": tier,
                "subtitle": f"12 Cards · 24 Questions · {tier.title()} Tier",
                "timeMin": 20,
                "sections": [{"name": "JFT Reading Topics", "timeMin": 20, "questions": []}],
                "questions": [],
            }

        if mid not in target_ids:
            continue

        qs = cur["questions"]
        done_cards = len(qs) // 2
        print(f"Processing {mid} ({tier}): {done_cards}/12 cards done", flush=True)

        for slot in range(done_cards, 12):
            card_num = m_idx * 12 + slot + 1
            cid = f"RD_{card_num:03d}"
            t_key, t_desc = TOPICS_30[(card_num - 1) % len(TOPICS_30)]
            req_info = {
                "mock_id": mid,
                "tier": tier,
                "topic_key": t_key,
                "topic_description": t_desc,
                "card_id": cid,
                "avoid_titles": used_titles[-40:],
            }
            for attempt in range(1, 5):
                try:
                    res = call_omniroute(req_info, args.model)
                    errs = validate_card(res)
                    if errs:
                        raise ValueError("; ".join(errs))
                    used_titles.append(res["place_or_title"])
                    for qi, qk in enumerate(("q1", "q2"), 1):
                        qobj = res[qk]
                        qs.append(
                            {
                                "id": f"{mid}_c{slot+1:02d}_q{qi}",
                                "cardId": cid,
                                "topic": t_key,
                                "storeName": res["place_or_title"],
                                "cat": "Reading",
                                "diff": tier,
                                "prompt": qobj.get("prompt", "Read the document and answer."),
                                "jp": qobj["jp"],
                                "opts": qobj["opts"],
                                "ans": qobj["ans"],
                                "exp": qobj["exp"],
                                "cardImg": f"images/reading_cards/{cid}.jpg",
                                "card": res["card"],
                                "geminiPrompt": res["gemini_image_prompt"],
                            }
                        )
                    cur["sections"][0]["questions"] = qs
                    out_path.write_text(json.dumps(cur, ensure_ascii=False, indent=2), encoding="utf-8")
                    print(f"  [{mid} {slot+1}/12] {cid} [{t_key}] ({res['place_or_title']}) OK", flush=True)
                    time.sleep(0.3)
                    break
                except Exception as e:
                    print(f"  [{mid} {slot+1}/12] {cid} retry {attempt}/4: {e}", flush=True)
                    time.sleep(2 * attempt)

        export_prompts_and_index()

    export_prompts_and_index()
    print("Exported data/reading_bank/index.json and GEMINI_READING_PROMPTS.md", flush=True)


if __name__ == "__main__":
    main()
