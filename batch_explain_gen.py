#!/usr/bin/env python3
"""
Batch generate 2-tier Bangla explanations (normal + full_script + tts_text + visual_cues)
via OmniRoute (http://localhost:20128/v1) using 0% Antigravity tokens.
Supports auto-resume (skips already-generated question IDs).
"""

import argparse
import json
import os
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path("/data/data/com.termux/files/home/jft-mock-cbt")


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

SYSTEM_PROMPT = """You are an expert, friendly Bangladeshi Japanese-language (JFT-Basic A2) teacher.
Write in natural, everyday Bangladeshi Bangla (use common words like চেয়ার, অপশন, কুপন, ফ্রি, ডিসকাউন্ট naturally — NEVER stiff archaic words like কেদারা, and NEVER full English sentences).
Given a JFT mock question JSON, return ONLY valid JSON with these keys:
- "type": one of "kanji", "photo_vocab", "vocab", "grammar", "expression", "listening", "reading_coupon", "reading"
- "normal": 1-2 line short Bangla explanation (clear, direct, accurate to "ans" index).
- "full_script": (null for "kanji" and "photo_vocab") Detailed, warm "তুমি / দেখো / শোনো" tutor-style Bangla explanation for display (can include Japanese words). Explain: (1) what the question asks, (2) the core rule or trap, (3) why the correct option ("ans" index, 0-based) is right, and (4) why the wrong options are wrong.
- CRITICAL OPTION NUMBERING: Options shown to the student are ALWAYS 1-based! Index 0 = অপশন ১ (অপশন এক), index 1 = অপশন ২ (অপশন দুই), index 2 = অপশন ৩ (অপশন তিন), index 3 = অপশন ৪ (অপশন চার). NEVER say "অপশন শূন্য", "অপশন ০", or "Option 0"!
- "tts_text": (null for "kanji" and "photo_vocab") Same warm "তুমি / দেখো / শোনো" teaching flow as full_script, BUT:
  1. Write EVERY Japanese word and common English word (like অপশন, ফ্রি, পেইড, ডিসকাউন্ট) in natural Bangla script (ZERO Japanese Kanji/Hiragana/Katakana, ZERO A-Z English letters).
  2. Small tsu (っ / ッ, sokuon) MUST double the following consonant in Bangla — NEVER write "ৎসু" for small っ/ッ (e.g., きって = কিত্তে NOT কিৎসুতে, まって = মাত্তে, いっぱい = ইপ্পাই, ゆっくり = ইউক্কুরি, きっぷ = কিপ্পু, ざっし = জাশ্শি). Only full-size つ/ツ is ৎসু (e.g., なつ = নাৎসু, くつ = কুৎসু).
  3. NO quotes (" ' ‘ ’), NO markdown (* #), NO em-dash/en-dash (— – ‑). Use commas and Bangla dari (।) for natural pauses.
  4. 250 to 650 characters long, crystal-clear so a Bangladeshi student understands immediately on first listen.
- "visual_cues": object with optional "formula" (short string), "trap_chips" (list of short natural Bangla/Japanese strings), and "wrong_reasons" (list of natural Bangla reasons matching opts length, null at the exact "ans" index — NEVER write full English sentences).
- "q_bn": (null if cat is "Kanji Reading" or "Kanji Usage") Natural, everyday Bangladeshi Bangla translation of "jp" (keep （　　） blanks intact; if "jp" is empty, translate "prompt").
- "opts_bn": (null if cat is "Kanji Reading" or "Kanji Usage") List of natural Bangladeshi Bangla translations matching "opts" length.
"""

JP_RE = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")
DEV_RE = re.compile(r"[\u0900-\u0963\u0966-\u097f]")


def validate_exp(q: dict, res: dict) -> list[str]:
    errs = []
    if not isinstance(res, dict):
        return ["response is not a dict"]
    if not res.get("normal") or not isinstance(res.get("normal"), str):
        errs.append("missing normal")

    all_text = " ".join([
        str(res.get("normal") or ""),
        str(res.get("full_script") or ""),
        str(res.get("tts_text") or ""),
    ])
    for bad_opt in ("অপশন শূন্য", "অপশন ০", "অপশন 0", "শূন্য নম্বর", "০ নম্বর"):
        if bad_opt in all_text:
            errs.append(f"0-based option phrasing {bad_opt!r}")
    if DEV_RE.search(all_text):
        errs.append("contains non-Bangla Devanagari characters")

    cat = str(q.get("cat", ""))
    is_kp = cat in ("Kanji Reading", "Kanji Usage", "Word Meaning") or res.get("type") in ("kanji", "photo_vocab")
    if not is_kp:
        tts = res.get("tts_text") or ""
        if not isinstance(tts, str) or len(tts.strip()) < 180:
            errs.append(f"tts_text too short ({len(tts.strip())})")
        if len(tts) > 850:
            errs.append(f"tts_text too long ({len(tts)})")
        if JP_RE.search(tts):
            errs.append("tts_text contains Japanese Kanji/Kana")
        for bad in ['"', "'", "—", "–", "*", "#"]:
            if bad in tts:
                errs.append(f"tts_text contains forbidden char {bad!r}")

    vc = res.get("visual_cues") or {}
    wr = vc.get("wrong_reasons")
    opts = q.get("opts") or []
    ans = q.get("ans")
    if isinstance(wr, list) and len(wr) != len(opts):
        errs.append(f"wrong_reasons len {len(wr)} != opts len {len(opts)}")
    elif isinstance(wr, list) and isinstance(ans, int) and 0 <= ans < len(wr) and wr[ans] is not None:
        errs.append("wrong_reasons[ans] must be null")
    return errs


def call_omniroute(q: dict, model: str, url: str, api_key: str) -> dict:
    user_msg = json.dumps(
        {
            "id": q["id"],
            "cat": q.get("cat"),
            "prompt": q.get("prompt"),
            "jp": q.get("jp"),
            "opts": q.get("opts"),
            "ans": q.get("ans"),
            "transcript": q.get("transcript"),
            "card": q.get("card"),
            "existing_exp": q.get("exp"),
        },
        ensure_ascii=False,
    )
    payload = json.dumps(
        {
            "model": model,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_msg},
            ],
            "temperature": 0.3,
            "response_format": {"type": "json_object"},
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        url,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    content = data["choices"][0]["message"]["content"]
    return json.loads(content)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mock", nargs="+", required=True, help="Mock IDs like m05 m07 ...")
    ap.add_argument("--model", default=MODEL, help="OmniRoute model or combo name")
    ap.add_argument("--url", default=OMNIROUTE_URL, help="OpenAI-compatible endpoint URL")
    ap.add_argument("--key", default=API_KEY, help="API key")
    args = ap.parse_args()

    out_dir = ROOT / "data" / "exp"
    out_dir.mkdir(parents=True, exist_ok=True)

    for mock_id in args.mock:
        mock_path = ROOT / "data" / f"{mock_id}.json"
        if not mock_path.exists():
            mock_path = ROOT / "data" / "reading_bank" / f"{mock_id}.json"
        mock = json.loads(mock_path.read_text(encoding="utf-8"))
        out_path = out_dir / f"{mock_id}.json"

        if out_path.exists():
            out_data = json.loads(out_path.read_text(encoding="utf-8"))
        else:
            out_data = {"mockId": mock_id, "questions": {}}

        all_qs = [q for s in mock["sections"] for q in s["questions"]]
        print(f"Processing {mock_id}: {len(all_qs)} questions (already done: {len(out_data['questions'])})", flush=True)

        for idx, q in enumerate(all_qs, 1):
            qid = q["id"]
            if qid in out_data["questions"]:
                continue
            for attempt in range(1, 5):
                try:
                    res = call_omniroute(q, args.model, args.url, args.key)
                    errs = validate_exp(q, res)
                    if errs:
                        raise ValueError(f"Validation failed: {'; '.join(errs)}")
                    out_data["questions"][qid] = res
                    out_path.write_text(json.dumps(out_data, ensure_ascii=False, indent=2), encoding="utf-8")
                    print(f"  [{mock_id} {idx}/{len(all_qs)}] {qid} OK", flush=True)
                    time.sleep(0.3)
                    break
                except Exception as e:
                    print(f"  [{mock_id} {idx}/{len(all_qs)}] {qid} retry {attempt}/4: {e}", flush=True)
                    time.sleep(2 * attempt)


if __name__ == "__main__":
    main()
