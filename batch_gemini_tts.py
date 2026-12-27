#!/usr/bin/env python3
"""
Generate high-quality Bangla teacher voice MP3s using Google Gemini TTS
with multi-key (GEMINI_API_KEY_1..N) + multi-model rotation, auto-resume,
70% Aoede (Female) / 30% Charon (Male) voice mix, and strict pre-flight validation.
"""

import argparse
import base64
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.request
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path("/data/data/com.termux/files/home/jft-mock-cbt")
JP_RE = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")

TTS_MODELS = [
    "gemini-2.5-flash-preview-tts",
    "gemini-3.8-flash-tts",
    "gemini-3.8-flash-lite-tts",
]

SKIP_CATS = {"Kanji Reading", "Kanji Usage", "Word Meaning"}


def load_gemini_keys() -> list[tuple[str, str]]:
    keys = []
    env_file = ROOT / ".env.local"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            k = k.strip()
            v = v.strip().strip("\"'")
            if k.startswith("GEMINI_API_KEY") and v:
                keys.append((k, v))
    return keys


def is_valid_tts_text(text: str) -> tuple[bool, str]:
    if not text or not isinstance(text, str):
        return False, "empty"
    t = text.strip()
    if len(t) < 120:
        return False, f"too short ({len(t)})"
    if JP_RE.search(t):
        return False, "contains Japanese Kanji/Kana"
    for bad in ['"', "'", "—", "–", "*", "#", "～", "〜", "~"]:
        if bad in t:
            return False, f"contains {bad!r}"
    return True, "ok"


def synth_gemini_tts(text: str, voice_name: str, api_key: str, model: str) -> bytes:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = json.dumps(
        {
            "contents": [{"parts": [{"text": text}]}],
            "generationConfig": {
                "responseModalities": ["AUDIO"],
                "speechConfig": {
                    "voiceConfig": {
                        "prebuiltVoiceConfig": {"voiceName": voice_name}
                    }
                },
            },
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        url, data=payload, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    parts = data["candidates"][0]["content"]["parts"]
    for p in parts:
        inline = p.get("inlineData") or p.get("inline_data")
        if inline and inline.get("data"):
            mime = inline.get("mimeType") or inline.get("mime_type") or "audio/L16;rate=24000"
            raw = base64.b64decode(inline["data"])
            return raw, mime
    raise RuntimeError("No audio inlineData in Gemini response")


def raw_to_wav(raw: bytes, mime: str, out_wav: Path) -> None:
    tmp = out_wav.with_suffix(".tmp_audio")
    tmp.write_bytes(raw)
    try:
        if "L16" in mime or "pcm" in mime.lower():
            rate = "24000"
            m = re.search(r"rate=(\d+)", mime)
            if m:
                rate = m.group(1)
            cmd = ["ffmpeg", "-y", "-f", "s16le", "-ar", rate, "-ac", "1", "-i", str(tmp), str(out_wav)]
        else:
            cmd = ["ffmpeg", "-y", "-i", str(tmp), "-ac", "1", str(out_wav)]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        tmp.unlink(missing_ok=True)


def split_batched_wav(wav_path: Path, expected_count: int) -> list[tuple[float, float]] | None:
    """Detect >=1.0s silences and return (start, end) speech segments if count matches."""
    dur_res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(wav_path)],
        capture_output=True, text=True, check=True,
    )
    total_dur = float(dur_res.stdout.strip())
    sd_res = subprocess.run(
        ["ffmpeg", "-i", str(wav_path), "-af", "silencedetect=noise=-35dB:d=1.5", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    silences = []
    cur_start = None
    for line in sd_res.stderr.splitlines():
        m_s = re.search(r"silence_start:\s*([0-9.]+)", line)
        m_e = re.search(r"silence_end:\s*([0-9.]+)", line)
        if m_s:
            cur_start = float(m_s.group(1))
        elif m_e and cur_start is not None:
            silences.append((cur_start, float(m_e.group(1))))
            cur_start = None
    if cur_start is not None:
        silences.append((cur_start, total_dur))

    # Build speech intervals between silences; ignore tiny <2.5s blips
    raw_segs = []
    pos = 0.0
    for s_start, s_end in silences:
        if s_start - pos >= 2.5:
            raw_segs.append((pos, s_start))
        pos = s_end
    if total_dur - pos >= 2.5:
        raw_segs.append((pos, total_dur))

    if len(raw_segs) != expected_count:
        return None
    return [(max(0.0, a - 0.12), min(total_dur, b + 0.12)) for a, b in raw_segs]


def export_padded_mp3(wav_path: Path, start: float, end: float, out_mp3: Path) -> None:
    cmd = [
        "ffmpeg", "-y", "-ss", f"{start:.3f}", "-to", f"{end:.3f}", "-i", str(wav_path),
        "-af", "adelay=350|350,apad=pad_dur=0.50",
        "-b:a", "64k", "-ac", "1", str(out_mp3),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def raw_to_mp3(raw: bytes, mime: str, out_mp3: Path) -> None:
    tmp = out_mp3.with_suffix(".tmp_audio")
    tmp.write_bytes(raw)
    try:
        pad_af = "adelay=350|350,apad=pad_dur=0.50"
        if "L16" in mime or "pcm" in mime.lower():
            rate = "24000"
            m = re.search(r"rate=(\d+)", mime)
            if m:
                rate = m.group(1)
            cmd = [
                "ffmpeg", "-y", "-f", "s16le", "-ar", rate, "-ac", "1",
                "-i", str(tmp), "-af", pad_af, "-b:a", "64k", "-ac", "1", str(out_mp3),
            ]
        else:
            cmd = ["ffmpeg", "-y", "-i", str(tmp), "-af", pad_af, "-b:a", "64k", "-ac", "1", str(out_mp3)]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        tmp.unlink(missing_ok=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mock", nargs="*", default=[])
    ap.add_argument("--vocab", action="store_true", help="Generate missing audio_vocab MP3s from data/vocab_books.json")
    ap.add_argument("--expr-guide", action="store_true", help="Generate missing audio_expr_guide MP3s from data/expression_guide.json")
    ap.add_argument("--all-non-kp", action="store_true", help="Include Easy non-Kanji/Photo too (default: Med+Hard only)")
    ap.add_argument("--dry-run", action="store_true", help="Validate and count only, no API calls")
    ap.add_argument("--workers", type=int, default=5, help="Parallel workers")
    ap.add_argument("--batch-size", type=int, default=3, help="Clips per TTS call (auto-falls back to 1 if split mismatches)")
    args = ap.parse_args()

    keys = load_gemini_keys()
    if not keys:
        raise SystemExit("No GEMINI_API_KEY_* found in .env.local")

    # Build (key_name, key_val, model) slots; start with newest keys first if >10
    ordered_keys = list(reversed(keys))
    slots = [(kname, kval, model) for model in TTS_MODELS for (kname, kval) in ordered_keys]
    exhausted: set[tuple[str, str]] = set()
    lock = threading.Lock()
    slot_idx = [0]
    done_cnt = [0]

    queue = []
    skipped_invalid = 0
    for mid in args.mock:
        mock_path = ROOT / "data" / f"{mid}.json"
        if not mock_path.exists():
            mock_path = ROOT / "data" / "reading_bank" / f"{mid}.json"
        if not mock_path.exists():
            mock_path = ROOT / "data" / "expression_bank" / f"{mid}.json"
        if not mock_path.exists():
            mock_path = ROOT / "data" / "listening_bank" / f"{mid}.json"
        mock_data = json.loads(mock_path.read_text(encoding="utf-8"))
        exp_path = ROOT / "data" / "exp" / f"{mid}.json"
        if not exp_path.exists():
            print(f"[{mid}] Missing {exp_path}, skipping")
            continue
        exp_qs = json.loads(exp_path.read_text(encoding="utf-8")).get("questions", {})
        for s in mock_data["sections"]:
            for q in s["questions"]:
                qid = q["id"]
                cat = q.get("cat", "")
                diff = str(q.get("diff", "")).lower()
                if cat in SKIP_CATS:
                    continue
                if not args.all_non_kp and diff == "easy":
                    continue
                exp = exp_qs.get(qid)
                if not exp:
                    continue
                tts_text = exp.get("tts_text") or ""
                ok, reason = is_valid_tts_text(tts_text)
                if not ok:
                    skipped_invalid += 1
                    print(f"[INVALID] {mid}/{qid}: {reason}")
                    continue
                out_mp3 = ROOT / "audio_explain" / mid / f"{qid}.mp3"
                if out_mp3.exists() and out_mp3.stat().st_size > 4000:
                    continue
                queue.append((mid, qid, tts_text, out_mp3))

    seen_paths: set[Path] = {it[3] for it in queue}
    if args.vocab:
        vb = json.loads((ROOT / "data" / "vocab_books.json").read_text(encoding="utf-8"))
        for bk, book in vb.items():
            for lk, lobj in book.get("lessons", {}).items():
                items = lobj.get("items", []) if isinstance(lobj, dict) else lobj
                for it in items:
                    af = it.get("a")
                    t = (it.get("tts") or "").strip()
                    if not af or len(t) < 5 or JP_RE.search(t):
                        continue
                    out_mp3 = ROOT / "audio_vocab" / af
                    if out_mp3 in seen_paths or (out_mp3.exists() and out_mp3.stat().st_size > 4000):
                        continue
                    seen_paths.add(out_mp3)
                    queue.append((f"vocab_{bk}", lk, t, out_mp3))

    if args.expr_guide:
        eg = json.loads((ROOT / "data" / "expression_guide.json").read_text(encoding="utf-8"))
        for idx, it in enumerate(eg.get("items", [])):
            af = it.get("guide_audio")
            t = (it.get("tts_guide") or "").strip()
            if not af or len(t) < 20 or JP_RE.search(t):
                continue
            out_mp3 = ROOT / "audio_expr_guide" / af
            if out_mp3 in seen_paths or (out_mp3.exists() and out_mp3.stat().st_size > 4000):
                continue
            seen_paths.add(out_mp3)
            queue.append(("expr_guide", f"eg_{idx}", t, out_mp3))

    print(f"Queue: {len(queue)} clips to generate (skipped_invalid={skipped_invalid}, keys={len(keys)}, slots={len(slots)}, workers={args.workers})", flush=True)
    if args.dry_run or not queue:
        return

    def next_slot():
        with lock:
            for _ in range(len(slots)):
                cand = slots[slot_idx[0] % len(slots)]
                slot_idx[0] += 1
                if (cand[0], cand[2]) not in exhausted:
                    return cand
            return None

    def process_one(item):
        idx, (mid, qid, tts_text, out_mp3) = item
        out_mp3.parent.mkdir(parents=True, exist_ok=True)
        voice = "Aoede"
        while True:
            slot = next_slot()
            if slot is None:
                return False
            kname, kval, model = slot
            try:
                raw, mime = synth_gemini_tts(tts_text, voice, kval, model)
                raw_to_mp3(raw, mime, out_mp3)
                if out_mp3.stat().st_size < 4000:
                    raise RuntimeError("MP3 too small")
                with lock:
                    done_cnt[0] += 1
                    n = done_cnt[0]
                print(f"[{n}/{len(queue)}] {mid}/{qid} ({voice}, {kname}, {model}) -> {out_mp3.stat().st_size}B", flush=True)
                return True
            except urllib.error.HTTPError as e:
                body = e.read().decode("utf-8", errors="ignore")[:160]
                if e.code in (429, 403, 404):
                    with lock:
                        exhausted.add((kname, model))
                    print(f"  [SLOT EXHAUSTED {e.code}] {kname} + {model}", flush=True)
                else:
                    print(f"  [HTTP {e.code}] {kname} + {model}: {body}", flush=True)
                    time.sleep(1.5)
            except Exception as e:
                print(f"  [ERR] {kname} + {model}: {e}", flush=True)
                time.sleep(1.5)

    def process_batch(batch_items):
        if len(batch_items) == 1:
            return process_one((0, batch_items[0]))
        voice = "Aoede"
        combined_text = "\n\n... ... ... ... ... ... ... ...\n\n".join(it[2] for it in batch_items)
        tmp_wav = batch_items[0][3].with_suffix(".batch.wav")
        tmp_wav.parent.mkdir(parents=True, exist_ok=True)
        try:
            for _ in range(3):
                slot = next_slot()
                if slot is None:
                    break
                kname, kval, model = slot
                try:
                    raw, mime = synth_gemini_tts(combined_text, voice, kval, model)
                    raw_to_wav(raw, mime, tmp_wav)
                    segs = split_batched_wav(tmp_wav, len(batch_items))
                    if not segs:
                        print(f"  [BATCH SPLIT MISMATCH] {len(batch_items)} clips ({kname}, {model}) -> falling back 1-by-1", flush=True)
                        break
                    for (mid, qid, _, out_mp3), (st, en) in zip(batch_items, segs):
                        out_mp3.parent.mkdir(parents=True, exist_ok=True)
                        export_padded_mp3(tmp_wav, st, en, out_mp3)
                        if out_mp3.stat().st_size < 8000:
                            raise RuntimeError("Split MP3 too small")
                        with lock:
                            done_cnt[0] += 1
                            n = done_cnt[0]
                        print(f"[{n}/{len(queue)}] {mid}/{qid} (BATCH {len(batch_items)}x, {kname}, {model}) -> {out_mp3.stat().st_size}B", flush=True)
                    return True
                except urllib.error.HTTPError as e:
                    if e.code in (429, 403, 404):
                        with lock:
                            exhausted.add((kname, model))
                        print(f"  [SLOT EXHAUSTED {e.code}] {kname} + {model}", flush=True)
                    else:
                        print(f"  [BATCH HTTP {e.code}] {kname} + {model}", flush=True)
                        time.sleep(1.5)
                except Exception as e:
                    print(f"  [BATCH ERR] {kname} + {model}: {e}", flush=True)
                    time.sleep(1.5)
        finally:
            tmp_wav.unlink(missing_ok=True)
        # Fallback 1-by-1
        ok_all = True
        for it in batch_items:
            if not process_one((0, it)):
                ok_all = False
        return ok_all

    if args.batch_size > 1:
        batches = [queue[i:i + args.batch_size] for i in range(0, len(queue), args.batch_size)]
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = [ex.submit(process_batch, b) for b in batches]
            for f in as_completed(futs):
                f.result()
    else:
        with ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = [ex.submit(process_one, (i, it)) for i, it in enumerate(queue)]
            for f in as_completed(futs):
                f.result()

    print(f"Finished batch: {done_cnt[0]}/{len(queue)} generated.", flush=True)


if __name__ == "__main__":
    main()
