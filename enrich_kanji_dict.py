#!/usr/bin/env python3
"""Enrich data/kanji_dict.json with missing 2+ char kanji compounds from all 63 mocks via Groq."""

import json
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path("/data/data/com.termux/files/home/jft-mock-cbt")
COMP_RE = re.compile(r"[\u4e00-\u9fff]{2,}")

SYSTEM_PROMPT = """You are an expert Bangladeshi Japanese-language (JFT-Basic A2 / JLPT N5-N4) teacher.
Given a JSON list of Japanese Kanji compounds, return ONLY a JSON object:
{"entries": {"KANJI": {"r": "hiragana_reading", "p": "bangla_pronunciation", "m": "concise_bangla_meaning"}, ...}}
Rules:
1. "r": exact Hiragana reading (no kanji/katakana).
2. "p": natural Bangla pronunciation (for small っ double the consonant like きっぷ = কিপ্পু; NO Devanagari).
3. "m": short, accurate Bangladeshi Bangla meaning (1-4 words).
"""


def load_groq_keys() -> list[str]:
    env_file = ROOT / ".env.local"
    keys = []
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("GROQ_API_KEY") and "=" in line:
                v = line.split("=", 1)[1].strip().strip("\"'")
                if v:
                    keys.append(v)
    return keys


def call_groq(api_key: str, batch: list[str]) -> dict:
    payload = {
        "model": "openai/gpt-oss-120b",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT + "\nReturn ONLY raw JSON (no markdown fences)."},
            {"role": "user", "content": json.dumps(batch, ensure_ascii=False)},
        ],
        "temperature": 0.2,
        "max_tokens": 4096,
    }
    req = urllib.request.Request(
        "https://api.groq.com/openai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "curl/8.0",
        },
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    raw = data["choices"][0]["message"]["content"].strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw)
    parsed = json.loads(raw)
    return parsed.get("entries", {})


def main():
    keys = load_groq_keys()
    if not keys:
        raise SystemExit("No GROQ_API_KEY* in .env.local")

    kd_path = ROOT / "data" / "kanji_dict.json"
    kd = json.loads(kd_path.read_text(encoding="utf-8"))

    found = set()
    for p in list((ROOT / "data").glob("m*.json")) + list((ROOT / "data" / "reading_bank").glob("r*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for s in d.get("sections", []):
            for q in s.get("questions", []):
                texts = [q.get("jp", "")] + q.get("opts", []) + ([q.get("transcript", "")] if q.get("transcript") else [])
                if isinstance(q.get("card"), dict):
                    texts.append(q["card"].get("title", ""))
                    texts.append(q["card"].get("body", ""))
                for t in texts:
                    if t:
                        found.update(COMP_RE.findall(t))

    missing = sorted(c for c in found if c not in kd)
    print(f"Kanji dict: {len(kd)} existing, {len(missing)} missing", flush=True)
    if not missing:
        return

    batches = [missing[i:i + 25] for i in range(0, len(missing), 25)]
    added = 0
    for bi, batch in enumerate(batches):
        for attempt in range(4):
            key = keys[(bi + attempt) % len(keys)]
            try:
                entries = call_groq(key, batch)
                for k, v in entries.items():
                    if isinstance(v, dict) and v.get("r") and v.get("p") and v.get("m"):
                        kd[k] = {"r": str(v["r"]).strip(), "p": str(v["p"]).strip(), "m": str(v["m"]).strip()}
                        added += 1
                kd_path.write_text(json.dumps(kd, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
                print(f"Batch {bi+1}/{len(batches)} OK (total dict: {len(kd)})", flush=True)
                time.sleep(1.0)
                break
            except Exception as e:
                wait = 20 if "429" in str(e) else 3 * (attempt + 1)
                print(f"Batch {bi+1} retry {attempt+1}: {e}", flush=True)
                time.sleep(wait)
    print(f"Done! Added {added} entries. Total kanji_dict: {len(kd)}", flush=True)


if __name__ == "__main__":
    main()
