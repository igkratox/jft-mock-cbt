#!/usr/bin/env python3
"""Generate natural Bangladeshi Bangla q_bn and opts_bn for existing data/exp/*.json files via Cerebras."""

import json
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path("/data/data/com.termux/files/home/jft-mock-cbt")
MODEL = "gpt-oss-120b"

SYSTEM_PROMPT = """You are an expert Bangladeshi Japanese-language (JFT-Basic A2) teacher.
Translate each JFT question and its options into natural, everyday Bangladeshi Bangla (চলিত ভাষা, NOT stiff literal translation).
Rules:
1. Return ONLY a JSON object: {"items": [{"id": "...", "q_bn": "...", "opts_bn": ["...", ...]}, ...]}
2. If "jp" is non-empty, translate ONLY "jp" into "q_bn" (do NOT include the English "prompt" instruction like "Choose the correct grammar..."). Only if "jp" is empty, translate "prompt".
3. Keep （　　） blanks intact in q_bn where they appear in "jp".
4. "opts_bn" MUST have the exact same length as "opts".
5. Use common Bangladeshi words naturally (যেমন: ছবি তোলা, সুপারমার্কেট, ফার্মেসি, ফ্রিজ, ইয়েন, ভ্যাট, বুলেট ট্রেন).
6. NO Devanagari script, NO Japanese characters in q_bn or opts_bn (except （　　） blank).
"""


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


def call_cerebras(api_key: str, batch: list[dict]) -> list[dict]:
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": json.dumps(batch, ensure_ascii=False)},
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0.2,
    }
    req = urllib.request.Request(
        "https://api.cerebras.ai/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "curl/8.0",
        },
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    content = data["choices"][0]["message"]["content"]
    parsed = json.loads(content)
    return parsed.get("items", [])


def process_mock(mock_id: str, keys: list[str], key_offset: int) -> tuple[str, int, int]:
    mock_path = ROOT / "data" / f"{mock_id}.json"
    exp_path = ROOT / "data" / "exp" / f"{mock_id}.json"
    if not mock_path.exists() or not exp_path.exists():
        return mock_id, 0, 0

    mock = json.loads(mock_path.read_text(encoding="utf-8"))
    exp = json.loads(exp_path.read_text(encoding="utf-8"))
    exp_qs = exp.get("questions", {})

    todo = []
    for s in mock["sections"]:
        for q in s["questions"]:
            qid = q["id"]
            cat = (q.get("cat") or "").lower()
            if "kanji reading" in cat or "kanji usage" in cat:
                continue
            if qid not in exp_qs:
                continue
            cur = exp_qs[qid]
            if cur.get("q_bn") and isinstance(cur.get("opts_bn"), list) and len(cur["opts_bn"]) == len(q.get("opts", [])):
                continue
            todo.append({
                "id": qid,
                "cat": q.get("cat", ""),
                "prompt": q.get("prompt", ""),
                "jp": q.get("jp", ""),
                "opts": q.get("opts", []),
            })

    if not todo:
        return mock_id, 0, 0

    batches = [todo[i:i + 25] for i in range(0, len(todo), 25)]
    updated = 0
    for bi, batch in enumerate(batches):
        for attempt in range(5):
            key = keys[(key_offset + bi + attempt) % len(keys)]
            try:
                res_list = call_cerebras(key, batch)
                by_id = {item["id"]: item for item in res_list if isinstance(item, dict) and "id" in item}
                for item in batch:
                    qid = item["id"]
                    r = by_id.get(qid)
                    if r and r.get("q_bn") and isinstance(r.get("opts_bn"), list) and len(r["opts_bn"]) == len(item["opts"]):
                        exp_qs[qid]["q_bn"] = str(r["q_bn"]).strip()
                        exp_qs[qid]["opts_bn"] = [str(x).strip() for x in r["opts_bn"]]
                        updated += 1
                time.sleep(2.5)
                break
            except Exception as e:
                wait = 30 if "429" in str(e) else 3 * (attempt + 1)
                if attempt == 4:
                    print(f"[{mock_id}] batch {bi} failed: {e}", flush=True)
                else:
                    time.sleep(wait)

    exp_path.write_text(json.dumps(exp, ensure_ascii=False, indent=2), encoding="utf-8")
    return mock_id, updated, len(todo)


def main():
    keys = load_cerebras_keys()
    if not keys:
        raise SystemExit("No CEREBRAS_API_KEY_* found in .env.local")
    print(f"Loaded {len(keys)} Cerebras keys", flush=True)

    exp_files = sorted((ROOT / "data" / "exp").glob("m*.json"))
    mock_ids = [p.stem for p in exp_files if "_" not in p.stem]

    with ThreadPoolExecutor(max_workers=1) as pool:
        futs = {
            pool.submit(process_mock, mid, keys, idx): mid
            for idx, mid in enumerate(mock_ids)
        }
        for fut in as_completed(futs):
            mid, upd, tot = fut.result()
            if tot > 0:
                print(f"{mid}: updated {upd}/{tot}", flush=True)


if __name__ == "__main__":
    main()
