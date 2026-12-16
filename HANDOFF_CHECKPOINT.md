# JFT-Mock-CBT + Kana Mastery — Session Checkpoint

**Last Updated:** 2026-12-16 16:53 (BDT)
**To Resume:** Just say `"continue"` in a fresh session and read this file!

---

## 1. Main 48 Mocks (`jft-mock-cbt`) — Bangla Explanations & TTS
- **Live Site:** https://igkratox.github.io/jft-mock-cbt/
- **Explain Showcase:** https://igkratox.github.io/jft-mock-cbt/explain-showcase.html
- **Lock Status:** Only 6 Free Mocks (`m05, m07, m18, m23, m32, m40`) are unlocked in `index.html`; the other 42 are locked.
- **Completed Full Audio + Text (12 mocks):** `m01, m02, m03, m04, m05, m06, m07, m08, m18, m23, m32, m40`
- **Text Explanations Ready (`data/exp/`):**
  - 100% Full: `m05–m11, m15–m17, m19–m20, m23, m32, m40` (and `m21–m25` generated in `task-281`, `m26` partial)
  - **44 Gemini API Keys** in `.env.local` (`GEMINI_API_KEY_1`..`44`, untouched since 2:00 PM BDT reset — ready for tonight's TTS run!).
  - `batch_gemini_tts.py` updated to **female voice `Aoede` only** and no English prompt prefix.
  - `batch_explain_gen.py` updated with strict **small `っ`/`ッ` (sokuon)** rule (never `ৎসু`), **1-based option numbering** (`ans=0 -> অপশন এক`, never `অপশন শূন্য`), and Devanagari block check.

---

## 2. New 15 Dedicated Reading Bank Mocks (`r01`–`r15`, 46 Topics, 360 Questions)
- **Question JSONs:** All 15 mocks (`data/reading_bank/r01.json`..`r15.json`, `index.json`) are **100% generated**!
  - Batch 1 coupons (`CPN_001–CPN_010`) are spread across `r01`–`r10`.
- **Card Images (`images/reading_cards/`):** **90 images saved & OCR-verified** (`CPN_001–CPN_010`, `RD_011–RD_093` except remaining batches).
- **Next Image Batch to Generate:** **`REM BATCH 7`** (`RD_094 – RD_103`) from `GEMINI_READING_PROMPTS_REMAINING.md` (lines 766–893).
  - Remaining batches: `REM BATCH 7` through `REM BATCH 15` (85 images left).
- **After Images Done:** Build dedicated Reading Bank Arena UI + wire `data/reading_bank/` + push to `origin/main`.
- **Planned UI Upgrades (Practice Mode & Answer Review ONLY — NOT in Timed Exam):**
  1. **Compound Kanji Tap-to-Define Popup:** Group whole Kanji compounds (jukugo like `木曜日`, `会社`, `営業時間`, longest-match — NEVER split `木曜日` into `木`) as one clickable chip; tapping shows **Hiragana reading + Bangla pronunciation + Bangla meaning** from a lightweight `data/kanji_dict.json`.
  2. **"বাংলা অনুবাদ দেখো" Toggle Button (Non-Kanji Qs only):** Skip `Kanji Reading` / `Kanji Usage`; on all other questions, reveal natural Bangladeshi Bangla (চলিত ভাষা, not word-for-word) for both the **question (`q_bn`)** and **options (`opts_bn`)** stored inside `data/exp/{mockId}.json`.

---

## 3. Kana Mastery BD (`~/kana-mastery-bd`)
- **Live Site:** https://igkratox.github.io/kana-mastery-bd/
- **Done & Pushed (`78faa1e`):**
  - Staggered Speed Catch bubbles, balanced non-repeating 10-Q decks, session weak-kana alert, `✏️ Draw` button + 3 guide modes + Match % Meter, and all **91 kana MP3s** regenerated with `ja-JP-NanamiNeural` (`-10%` rate, `0.18s`/`0.25s` padding).
