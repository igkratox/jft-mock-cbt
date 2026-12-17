#!/usr/bin/env python3
"""Generate 15 Dedicated Expression Bank mocks (e01-e15, 20 Qs each = 300 Qs) from JFT expression PDFs."""

import json
import re
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path("/data/data/com.termux/files/home/jft-mock-cbt")
JP_RE = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")

TOPICS = [
    ("e01", "Greetings & Daily Polite Phrases", "easy"),
    ("e02", "Classroom & Self-Introduction", "easy"),
    ("e03", "Shopping & Convenience Store", "easy"),
    ("e04", "Restaurant & Ordering Food", "easy"),
    ("e05", "Polite Keigo: Customer & Shop Staff", "medium"),
    ("e06", "Requests, Permission & Asking Help", "medium"),
    ("e07", "Apologies, Thanks & Excuses", "medium"),
    ("e08", "Workplace & Arubaito Expressions", "medium"),
    ("e09", "Visiting Someone & Hospitality", "medium"),
    ("e10", "Phone Calls & Appointments", "medium"),
    ("e11", "Train, Bus & Asking Directions", "medium"),
    ("e12", "Hospital, Pharmacy & Feeling Sick", "hard"),
    ("e13", "Invitations, Accepting & Refusing Politely", "hard"),
    ("e14", "Weather, Seasons & Small Talk", "hard"),
    ("e15", "Mixed JFT A2 Mastery: Polite & Situational", "hard"),
]

SYSTEM_PROMPT = """You are an expert Bangladeshi Japanese-language (JFT-Basic A2) exam writer.
Create realistic JFT Conversation & Expression questions based on the provided target expressions and topic.
Return ONLY valid JSON: {"questions": [...]} with exact count matching the input expressions.
Each item MUST have:
- "cat": "Expression"
- "diff": "easy" | "medium" | "hard"
- "prompt": short English situation prompt (e.g. "Choose the best expression for the situation.")
- "jp": natural 1-2 line Japanese dialogue or situation with （　　） blank where the target expression fits (e.g. "A: 「お先に 失礼します。」 B: 「（　　）。」").
- "opts": list of 3 natural Japanese options (1 correct, 2 plausible distractors).
- "ans": 0, 1, or 2 (index of correct option).
- "exp": 1-2 line concise Bangladeshi Bangla explanation.
- "q_bn": natural Bangladeshi Bangla translation of "jp" (keep （　　） blank).
- "opts_bn": list of 3 natural Bangladeshi Bangla translations matching "opts".
- "full_script": warm tutor-style Bangla explanation ("তুমি / দেখো...") explaining: (1) the Japanese situation, (2) the correct option (1-based: অপশন ১/২/৩) with its meaning & why it fits here, and (3) each wrong option's meaning & when it IS used.
- "tts_text": MUST follow this exact 4-part Bangla voice teaching flow (ZERO Japanese/English letters — write every Japanese word in Bangla script; double consonant for small っ/ッ like きって=কিত্তে, NEVER ৎসু; NO quotes/markdown/dashes; 250-600 chars):
  1. First explain the Japanese dialogue/situation in Bangla (এই জাপানিজ কথাটার মানে হলো...).
  2. State the correct answer in Bangla script + its Bangla meaning + why it fits this situation (যেমন: এখানে সঠিক উত্তর অপশন এক, ওসাকিনি শিৎসুরেই শিমাছু, যার অর্থ আমি আগে যাচ্ছি, যেহেতু সে অফিস থেকে আগে বের হচ্ছে তাই এটা বসেছে।).
  3. Explain the remaining 2 options: state each option in Bangla script, its Bangla meaning, AND when/where it IS actually used (আর অপশন দুই ... এর অর্থ ... এটা সাধারণত ... সময় বলে। অপশন তিন ... এর অর্থ ... এটা ... ক্ষেত্রে ব্যবহৃত হয়।).
- "visual_cues": {"formula": short rule string, "trap_chips": [short strings], "wrong_reasons": [3 items, null at ans index]}
"""


def load_gemini_keys() -> list[str]:
    env_file = ROOT / ".env.local"
    keys = []
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("GEMINI_API_KEY_") and "=" in line:
                v = line.split("=", 1)[1].strip().strip("\"'")
                if v:
                    keys.append(v)
    return keys


BASIC_SKIP = (
    "おはよう", "こんにちは", "こんばんは", "おやすみ", "ありがとう", "すみません",
    "さようなら", "じゃあ", "はい", "いいえ", "はじめまして", "よろしく", "げんき",
    "わかりま", "そうですか", "いいですね", "おいしい", "すごい", "かわいい", "きれい",
    "だいじょうぶ", "ほんとう", "ごめん", "おねがい", "もしもし", "いただきます",
    "ごちそうさま", "いってきます", "いってらっしゃい", "ただいま", "おかえり",
)


def is_basic(jp: str) -> bool:
    clean = re.sub(r"[（）\(\)・\s。？！!?\~～]", "", jp)
    if len(clean) < 4:
        return True
    return any(clean.startswith(b) for b in BASIC_SKIP)


def extract_expressions() -> list[tuple[str, str]]:
    pairs = []
    seen = set()
    for pdf in ["/sdcard/jfp/polite expression.pdf", "/sdcard/jfp/JFT expression.pdf"]:
        txt = subprocess.check_output(["pdftotext", pdf, "-"], text=True, stderr=subprocess.DEVNULL)
        lines = [l.strip() for l in txt.splitlines() if l.strip()]
        cur_jp = None
        for l in lines:
            if JP_RE.search(l):
                if cur_jp and cur_jp not in seen and not is_basic(cur_jp):
                    seen.add(cur_jp)
                    pairs.append((cur_jp, ""))
                cur_jp = l
            else:
                if cur_jp and not l.startswith(("Lesson ", "Expression ", "Polite Expression ")):
                    if cur_jp not in seen and not is_basic(cur_jp):
                        seen.add(cur_jp)
                        pairs.append((cur_jp, l))
                    cur_jp = None
        if cur_jp and cur_jp not in seen and not is_basic(cur_jp):
            seen.add(cur_jp)
            pairs.append((cur_jp, ""))
    return pairs


def load_cerebras_keys() -> list[str]:
    env_file = ROOT / ".env.local"
    keys = []
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("CEREBRAS_API_KEY_") and "=" in line:
                v = line.split("=", 1)[1].strip().strip("\"'")
                if v:
                    keys.append(v)
    return keys


def call_cerebras(api_key: str, topic_title: str, diff: str, exprs: list[tuple[str, str]]) -> list[dict]:
    user_msg = json.dumps({"topic": topic_title, "diff": diff, "target_expressions": [{"jp": j, "hint": m} for j, m in exprs]}, ensure_ascii=False)
    payload = {
        "model": "gpt-oss-120b",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT + "\nReturn ONLY raw JSON."},
            {"role": "user", "content": user_msg},
        ],
        "temperature": 0.35,
        "response_format": {"type": "json_object"},
    }
    req = urllib.request.Request(
        "https://api.cerebras.ai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}", "User-Agent": "curl/8.0"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    raw = data["choices"][0]["message"]["content"].strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw)
    return json.loads(raw).get("questions", [])


def main():
    keys = load_cerebras_keys()
    if not keys:
        raise SystemExit("No CEREBRAS_API_KEY_* in .env.local")

    exprs = extract_expressions()
    print(f"Filtered JFT A2 expressions: {len(exprs)} unique items (Cerebras keys: {len(keys)})", flush=True)

    bank_dir = ROOT / "data" / "expression_bank"
    exp_dir = ROOT / "data" / "exp"
    bank_dir.mkdir(parents=True, exist_ok=True)
    exp_dir.mkdir(parents=True, exist_ok=True)

    index_list = []
    # Spread 300 expressions across 15 mocks (20 each)
    for mi, (mid, title, tier) in enumerate(TOPICS):
        out_mock = bank_dir / f"{mid}.json"
        out_exp = exp_dir / f"{mid}.json"
        if out_mock.exists() and out_exp.exists():
            m_data = json.loads(out_mock.read_text(encoding="utf-8"))
            q_cnt = sum(len(s["questions"]) for s in m_data["sections"])
            if q_cnt >= 20:
                index_list.append({"id": mid, "title": f"Expression Bank #{mi+1:02d} · {title}", "subtitle": f"{q_cnt} Questions · {tier.title()} Tier", "tier": tier, "totalQ": q_cnt, "timeMin": 12})
                continue

        chunk = exprs[(mi * 20) % len(exprs) : (mi * 20) % len(exprs) + 20]
        if len(chunk) < 20:
            chunk = chunk + exprs[: 20 - len(chunk)]

        qs_all = []
        # 2 batches of 10
        for bi in range(2):
            sub = chunk[bi * 10 : (bi + 1) * 10]
            for attempt in range(5):
                key = keys[(mi * 2 + bi + attempt) % len(keys)]
                try:
                    res = call_cerebras(key, title, tier, sub)
                    if len(res) >= 8:
                        qs_all.extend(res[:10])
                        break
                except Exception as e:
                    wait = 25 if "429" in str(e) else 3 * (attempt + 1)
                    print(f"[{mid} b{bi}] retry {attempt+1}: {e}", flush=True)
                    time.sleep(wait)
            time.sleep(2.0)

        mock_qs = []
        exp_map = {}
        for qi, item in enumerate(qs_all):
            qid = f"{mid}_q{qi+1:02d}"
            mock_qs.append({
                "id": qid,
                "cat": "Expression",
                "diff": item.get("diff", tier),
                "prompt": item.get("prompt", "Choose the best expression for the situation."),
                "jp": item.get("jp", ""),
                "opts": item.get("opts", [])[:3],
                "ans": int(item.get("ans", 0)),
                "exp": item.get("exp", ""),
            })
            exp_map[qid] = {
                "type": "expression",
                "normal": item.get("exp", ""),
                "full_script": item.get("full_script", ""),
                "tts_text": item.get("tts_text", ""),
                "visual_cues": item.get("visual_cues", {}),
                "q_bn": item.get("q_bn", ""),
                "opts_bn": item.get("opts_bn", []),
            }

        mock_obj = {
            "id": mid,
            "title": f"Expression Bank #{mi+1:02d} · {title}",
            "tier": tier,
            "subtitle": f"Situational & Polite Expressions · {len(mock_qs)} Questions · {tier.title()} Tier",
            "timeMin": 12,
            "sections": [{"name": "Conversation and Expression", "timeMin": 12, "questions": mock_qs}],
        }
        out_mock.write_text(json.dumps(mock_obj, ensure_ascii=False, indent=2), encoding="utf-8")
        out_exp.write_text(json.dumps({"mockId": mid, "questions": exp_map}, ensure_ascii=False, indent=2), encoding="utf-8")
        index_list.append({"id": mid, "title": mock_obj["title"], "subtitle": f"{len(mock_qs)} Questions · {tier.title()} Tier", "tier": tier, "totalQ": len(mock_qs), "timeMin": 12})
        print(f"Generated {mid}: {len(mock_qs)} questions", flush=True)
        time.sleep(0.5)

    (bank_dir / "index.json").write_text(json.dumps(index_list, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Done! Saved {len(index_list)} expression mocks to {bank_dir}", flush=True)


if __name__ == "__main__":
    main()
