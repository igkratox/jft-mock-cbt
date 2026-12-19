#!/usr/bin/env python3
"""Build data/kanji_bank/ (25 mixed Kanji mocks x 40 Qs + Book-wise lesson bank)."""

import glob
import json
import random
import re
from pathlib import Path

ROOT = Path("/data/data/com.termux/files/home/jft-mock-cbt")
OUT = ROOT / "data" / "kanji_bank"
OUT.mkdir(parents=True, exist_ok=True)

KANJI_RE = re.compile(r"[\u4e00-\u9fff々]+")
KCHAR_RE = re.compile(r"[\u4e00-\u9fff]")

# Curated visual / radical / semantic confusion groups (used for hard Kanji Usage distractors)
SIMILAR_GROUPS = [
    "待持特時", "買売買員", "開閉間問門", "借貸昔", "働動重", "送届返通道",
    "帰掃婦", "読続売", "使便更", "週過通道", "駅験駐", "薬楽葉",
    "病痛疲", "飲飯食館", "銀鉄金限", "広店度席", "新親切", "考教孝",
    "起走超", "乗集準", "着差美", "覚見観現", "転運動", "準備進",
    "確認識", "割別利", "禁林森", "煙焼熱燃", "冷涼氷", "洗先選",
    "曜早草", "午牛半平", "右左石", "入人八", "大太犬夫天未末",
    "土士工", "千干十", "万方力", "目自白百", "口日田由甲申",
    "言語話記", "休体本", "明暗晴", "朝昼晩", "春夏秋冬",
    "東西南北", "車電車", "社会仕", "学字安", "校枚木",
    "友反支", "父交文", "母毎海", "兄只見", "姉妹味",
    "少小水", "多名夕", "高京橋", "安定客", "長張帳",
    "短知和", "遠近返", "強弱引", "重軽動", "黒里墨",
    "赤青茶", "花茶草", "魚鳥鳴", "肉内両", "米来木",
    "紙糸終結", "絵給組", "音暗意", "歌可何", "写与",
    "真直具", "映画油", "旅族放", "堂常当", "室屋家",
    "台始治", "部都", "場湯陽", "所近折", "地池他",
    "図国園", "書画昼", "勉男", "習羽翌", "試式代",
    "険検", "題顔願", "答合給", "漢難", "英茶菜",
    "科料数", "医区匹", "院完", "頭顔", "首道",
    "手毛牛", "足走", "耳取最", "心必思忘忙", "気汽空",
    "元先", "雨雪雲電", "風同", "海毎", "山出岩",
    "川州順", "町丁村", "村林材", "警察祭際", "危急色",
    "止正歩", "無舞", "有右友", "額顔類", "円内肉",
    "払私仏", "受愛授", "渡度", "届居屋", "忘忙亡",
    "思意息", "知和", "考老者", "教数", "決快",
    "予序野", "約的", "変恋", "化花", "違偉",
    "同向回", "似以", "比北", "普音", "急念",
    "悲非", "怒努", "笑第", "泣立位", "困因国",
    "簡間関", "単早", "複復腹", "雑新親", "誤語話",
    "直真", "注住主", "記起", "録緑", "消清情",
    "除途", "片版反", "整正", "理里", "調週",
    "探深", "選洗", "集進", "並前普", "残浅",
    "減感", "増層", "加力", "倍部", "半判",
    "全金今", "分切公", "切初刀", "好安", "悪思",
    "暑熱", "寒冬", "暖春", "涼秋", "暗音",
    "静青", "賑振", "寂取", "嬉喜", "楽薬",
    "配記", "達違", "連運", "遅遠", "早草",
    "速遠", "急念", "危急", "安全", "注意",
    "番号", "号口", "札礼", "券巻", "料科",
    "無元", "有存", "禁林", "煙火", "駐馬",
    "洗水", "濯曜", "掃帰", "除余", "冷氷",
    "凍東", "温湯", "湯場", "満両", "空穴",
    "押抽", "引強", "開関", "閉問", "入人",
    "出山", "昇早", "降除", "乗生", "降落",
    "落葉", "拾捨", "捨拾", "忘念", "覚見",
]

SIM_MAP: dict[str, list[str]] = {}
for grp in SIMILAR_GROUPS:
    chars = list(dict.fromkeys(grp))
    for c in chars:
        SIM_MAP.setdefault(c, [])
        for o in chars:
            if o != c and o not in SIM_MAP[c]:
                SIM_MAP[c].append(o)

# Curated Hard Kanji set (high-confusion / daily JFT A2 traps -> 3-4x repeats)
HARD_CHARS = set(
    "待持特買売買開閉問借貸働動送届返通週過帰掃読続使便駅験駐薬楽病痛疲飲飯銀鉄広店"
    "新親考教起走乗集着差覚見観転運準備確認割別禁煙冷凍洗濯掃除予約受付申込営業時間"
    "遅遠近速急危安注記消清選並残減増切払渡忘思知決予変違同普難簡複雑直整調探"
)

EASY_CHARS = set(
    "一二三四五六七八九十百千万円年月火水木金土日人大小中上下左右山川口目耳手足"
    "男女父母子友達日本国語学校先生名前本車電駅店家部屋犬猫魚肉水茶花空雨雪春夏秋冬"
    "白黒赤青朝昼夜今今日明日昨日"
)


def norm_digits(s: str) -> str:
    return s.translate(str.maketrans("０１２３４５６７８９", "0123456789"))


def load_irodori_exact() -> tuple[dict[str, dict[int, list[str]]], dict[str, list[tuple[str, str]]]]:
    """Load exact PDF-verified Irodori lesson words and Part-2 sentences."""
    exact_path = ROOT / "_extract" / "irodori_exact.json"
    data = json.loads(exact_path.read_text())
    books_map: dict[str, dict[int, list[str]]] = {}
    p2_by_word: dict[str, list[tuple[str, str]]] = {}
    for bid, lessons in data.items():
        bmap: dict[int, list[str]] = {}
        for lnum_s, obj in lessons.items():
            lnum = int(lnum_s)
            words = obj.get("words", [])
            bmap[lnum] = words
            sents = obj.get("sentences_bn", [])
            for w in words:
                wb_re = re.compile(rf"(?<![\u4e00-\u9fff々]){re.escape(w)}(?![\u4e00-\u9fff々])")
                for jp, bn in sents:
                    if wb_re.search(jp):
                        p2_by_word.setdefault(w, []).append((jp, bn))
        books_map[bid] = bmap
    return books_map, p2_by_word


def load_sentence_pool(kd: dict, p2_by_word: dict[str, list[tuple[str, str]]], extra_words: set[str]) -> dict[str, list[tuple[str, str]]]:
    """Index clean Japanese sentences + Bangla translations from Irodori Part-2 and existing mocks."""
    by_word: dict[str, list[tuple[str, str]]] = {k: list(v) for k, v in p2_by_word.items()}
    a2_set = {k for k, v in kd.items() if v.get("a2") == 1} | extra_words
    oku_words = [w for w in a2_set if not KANJI_RE.fullmatch(w)]
    seen_s = set()
    for p in sorted(glob.glob(str(ROOT / "data/m*.json"))):
        m = json.loads(Path(p).read_text())
        exp_p = ROOT / "data/exp" / Path(p).name
        exp_q = json.loads(exp_p.read_text()).get("questions", {}) if exp_p.exists() else {}
        for sec in m.get("sections", []):
            for q in sec.get("questions", []):
                jp = (q.get("jp") or "").strip()
                if not jp or "（" in jp or "【" in jp or len(jp) > 70 or len(jp) < 6:
                    continue
                if jp in seen_s:
                    continue
                seen_s.add(jp)
                qbn = (exp_q.get(q["id"], {}).get("q_bn") or "").strip()
                for tok in set(KANJI_RE.findall(jp)):
                    if tok in a2_set:
                        lst = by_word.setdefault(tok, [])
                        if len(lst) < 6:
                            lst.append((jp, qbn))
                for ow in oku_words:
                    if re.search(rf"(?<![\u4e00-\u9fff々]){re.escape(ow)}(?![\u4e00-\u9fff々])", jp):
                        lst = by_word.setdefault(ow, [])
                        if len(lst) < 6:
                            lst.append((jp, qbn))
    return by_word


def make_reading_distractors(word: str, reading: str, kd: dict, rng: random.Random) -> list[str]:
    """Generate 2 realistic JFT-style Hiragana reading traps."""
    traps = []

    # 1. Long vowel / short vowel traps
    lv_pairs = [
        ("きょう", "きょ"), ("きょ", "きょう"),
        ("こう", "こ"), ("そう", "そ"), ("とう", "と"), ("どう", "ど"),
        ("しょう", "しょ"), ("じょう", "じょ"), ("ちょう", "ちょ"),
        ("りょう", "りょ"), ("しゅう", "しゅ"), ("ちゅう", "ちゅ"),
        ("ゆう", "ゆ"), ("くう", "く"), ("ふう", "ふ"),
        ("おう", "お"), ("えい", "え"), ("おお", "お"),
    ]
    for a, b in lv_pairs:
        if a in reading:
            cand = reading.replace(a, b, 1)
            if cand != reading and cand not in traps:
                traps.append(cand)

    # 2. Sokuon (っ) drop / add
    if "っ" in reading:
        traps.append(reading.replace("っ", "", 1))
    else:
        for ch in ("き", "し", "ち", "つ", "く"):
            if ch in reading and len(reading) >= 3:
                idx = reading.find(ch)
                if 0 < idx < len(reading) - 1:
                    traps.append(reading[:idx] + "っ" + reading[idx + 1 :])
                    break

    # 3. Voicing / Rendaku swaps
    dakuten = {
        "か": "が", "き": "ぎ", "く": "ぐ", "け": "げ", "こ": "ご",
        "さ": "ざ", "し": "じ", "す": "ず", "せ": "ぜ", "そ": "ぞ",
        "た": "だ", "ち": "ぢ", "つ": "づ", "て": "で", "と": "ど",
        "は": "ば", "ひ": "び", "ふ": "ぶ", "へ": "べ", "ほ": "ぼ",
        "が": "か", "じ": "し", "だ": "た", "ば": "は", "ぱ": "ば",
    }
    for i, ch in enumerate(reading):
        if ch in dakuten:
            cand = reading[:i] + dakuten[ch] + reading[i + 1 :]
            if cand != reading and cand not in traps:
                traps.append(cand)
                break

    # 4. Same-length reading from kanji_dict if needed
    if len(traps) < 2:
        same_len = [
            v["r"] for k, v in kd.items()
            if v.get("r") and v["r"] != reading and abs(len(v["r"]) - len(reading)) <= 1
            and v["r"] not in traps and k != word
        ]
        rng.shuffle(same_len)
        for cand in same_len[:4]:
            traps.append(cand)
            if len(traps) >= 4:
                break

    clean = [t for t in dict.fromkeys(traps) if t and t != reading]
    rng.shuffle(clean)
    while len(clean) < 2:
        clean.append(reading + ("う" if len(clean) == 0 else "い"))
    return clean[:2]


def make_kanji_distractors(word: str, reading: str, kd: dict, rng: random.Random) -> tuple[list[str], list[str]]:
    """Generate 2 visually-similar or homophone Kanji distractors + labels."""
    cands = []
    # 1. Replace one kanji char in word with visually similar kanji from SIM_MAP
    k_positions = [i for i, c in enumerate(word) if KCHAR_RE.match(c)]
    for pos in k_positions:
        ch = word[pos]
        for sim in SIM_MAP.get(ch, []):
            w2 = word[:pos] + sim + word[pos + 1 :]
            if w2 != word and w2 not in [x[0] for x in cands]:
                if w2 in kd:
                    cands.append((w2, f"{w2} ({kd[w2]['r']} — {kd[w2]['m']})"))
                else:
                    cands.append((w2, f"{w2} (Fake kanji — বাস্তবে এমন কাঞ্জি শব্দ নেই)"))

    # 2. Homophone or same-char real words from kanji_dict
    if len(cands) < 2:
        homos = [
            (k, f"{k} ({v['r']} — {v['m']})")
            for k, v in kd.items()
            if k != word and (v.get("r") == reading or (len(k) == len(word) and any(c in k for c in word if KCHAR_RE.match(c))))
        ]
        rng.shuffle(homos)
        for k, desc in homos[:4]:
            if k not in [x[0] for x in cands]:
                cands.append((k, desc))

    # 3. Fallback similar-length real A2 words
    if len(cands) < 2:
        others = [
            (k, f"{k} ({v['r']} — {v['m']})")
            for k, v in kd.items()
            if k != word and len(k) == len(word) and v.get("a2") == 1
        ]
        rng.shuffle(others)
        for k, desc in others[:4]:
            if k not in [x[0] for x in cands]:
                cands.append((k, desc))

    rng.shuffle(cands)
    chosen = cands[:2]
    return [x[0] for x in chosen], [x[1] for x in chosen]


def build_question(
    qid: str,
    word: str,
    entry: dict,
    qtype: str,
    sent_pool: list[tuple[str, str]],
    kd: dict,
    rng: random.Random,
    variant_idx: int,
) -> dict:
    reading = entry["r"]
    pron = entry.get("p", "")
    meaning = entry.get("m", "")

    # Pick sentence (or build natural JFT A2 context sentence)
    if sent_pool:
        base_jp, base_bn = sent_pool[variant_idx % len(sent_pool)]
    else:
        templates = [
            (f"これは {word} です。", f"এটি হলো {meaning}।"),
            (f"毎日 {word} を つかいます。", f"প্রতিদিন {meaning} ব্যবহার করি।"),
            (f"あした {word} に ついて 話します。", f"আগামীকাল {meaning} নিয়ে কথা বলব।"),
            (f"この {word} は とても たいせつです。", f"এই {meaning} খুবই গুরুত্বপূর্ণ।"),
        ]
        base_jp, base_bn = templates[variant_idx % len(templates)]

    wb_re = re.compile(rf"(?<![\u4e00-\u9fff々]){re.escape(word)}(?![\u4e00-\u9fff々])")
    if not wb_re.search(base_jp):
        base_jp, base_bn = f"毎日 {word} を つかいます。", f"প্রতিদিন {meaning} ব্যবহার করি।"
    if qtype == "reading":
        jp = wb_re.sub(f"【{word}】", base_jp, count=1)
        traps = make_reading_distractors(word, reading, kd, rng)
        opts_raw = [(reading, meaning), (traps[0], "ভুল উচ্চারণ"), (traps[1], "ভুল উচ্চারণ")]
        rng.shuffle(opts_raw)
        ans = next(i for i, (o, _) in enumerate(opts_raw) if o == reading)
        opts = [o for o, _ in opts_raw]
        opts_bn = [b for _, b in opts_raw]
        exp = (
            f"「{word}」-এর সঠিক উচ্চারণ হলো 「{reading}」 ({pron}), যার অর্থ 「{meaning}」। "
            f"বাকি অপশনগুলোতে স্বরবর্ণের দৈর্ঘ্য বা ধ্বনির ভুল আছে।"
        )
        prompt = "Choose the correct reading (Hiragana) for the bracketed Kanji."
        cat = "Kanji Reading"
    else:
        jp = wb_re.sub(f"【{reading}】", base_jp, count=1)
        traps, trap_descs = make_kanji_distractors(word, reading, kd, rng)
        opts_raw = [
            (word, f"{word} — {meaning}"),
            (traps[0], trap_descs[0]),
            (traps[1], trap_descs[1]),
        ]
        rng.shuffle(opts_raw)
        ans = next(i for i, (o, _) in enumerate(opts_raw) if o == word)
        opts = [o for o, _ in opts_raw]
        opts_bn = [b for _, b in opts_raw]
        exp = (
            f"「{reading}」 ({pron}, অর্থ: {meaning}) লেখার সঠিক কাঞ্জি হলো 「{word}」। "
            f"ফাঁদ/ভুল অপশন: {trap_descs[0]} এবং {trap_descs[1]}।"
        )
        prompt = "Choose the correct Kanji for the bracketed Hiragana."
        cat = "Kanji Usage"

    diff = "hard" if any(c in HARD_CHARS for c in word) else ("easy" if all(c in EASY_CHARS for c in word) else "medium")
    return {
        "id": qid,
        "cat": cat,
        "diff": diff,
        "word": word,
        "prompt": prompt,
        "jp": jp,
        "opts": opts,
        "ans": ans,
        "exp": exp,
        "q_bn": base_bn or f"বাক্যটিতে 「{word}」 ({meaning}) ব্যবহার করা হয়েছে।",
        "opts_bn": opts_bn,
    }


def main():
    rng = random.Random(20261219)
    kd = json.loads((ROOT / "data" / "kanji_dict.json").read_text())
    books_map, p2_by_word = load_irodori_exact()
    all_irodori_words = {w for bmap in books_map.values() for ws in bmap.values() for w in ws}
    sent_pool = load_sentence_pool(kd, p2_by_word, all_irodori_words)

    b1 = books_map["starter_a1"]
    b2 = books_map["elem1_a2"]
    b3 = books_map["elem2_a2"]

    # Use exact word in kanji_dict (never strip okurigana to bare stem)
    def resolve_entry(w: str):
        if w in kd and kd[w].get("r"):
            return w, kd[w]
        return None, None

    irodori_words = set()
    books_meta = []
    for bid, title, sub, bmap in [
        ("starter_a1", "Irodori Starter (A1)", "入門 · Lessons 3–18", b1),
        ("elem1_a2", "Irodori Elementary 1 (A2.1)", "初級1 · Lessons 1–18", b2),
        ("elem2_a2", "Irodori Elementary 2 (A2.2)", "初級2 · Lessons 1–18", b3),
    ]:
        lessons_out = {}
        for lnum in sorted(bmap.keys()):
            items = []
            for w in bmap[lnum]:
                rw, ent = resolve_entry(w)
                if not rw:
                    continue
                irodori_words.add(rw)
                sp = sent_pool.get(rw, [])
                q_read = build_question(f"{bid}_l{lnum}_{len(items)}_r", rw, ent, "reading", sp, kd, rng, 0)
                q_use = build_question(f"{bid}_l{lnum}_{len(items)}_u", rw, ent, "usage", sp, kd, rng, 1)
                items.append({"w": rw, "r": ent["r"], "p": ent.get("p", ""), "m": ent.get("m", ""), "q_read": q_read, "q_use": q_use})
            if items:
                lessons_out[str(lnum)] = items
        books_meta.append({"id": bid, "title": title, "subtitle": sub, "lessons": lessons_out})

    # Book 4: N5/N4 Core & JFT Daily Signs (A2 words not in Irodori lists)
    extra_words = [
        k for k, v in kd.items()
        if v.get("a2") == 1 and k not in irodori_words and v.get("r") and KCHAR_RE.search(k)
    ]
    # Pick top 180 clean, distinct words (preferring those with real sentences or 2-char compounds)
    extra_words.sort(key=lambda k: (len(sent_pool.get(k, [])) > 0, len(k) == 2), reverse=True)
    extra_words = extra_words[:180]
    n4_lessons: dict[str, list] = {}
    for idx, rw in enumerate(extra_words):
        lnum = (idx // 30) + 1
        ent = kd[rw]
        sp = sent_pool.get(rw, [])
        q_read = build_question(f"n4_signs_l{lnum}_{idx}_r", rw, ent, "reading", sp, kd, rng, 0)
        q_use = build_question(f"n4_signs_l{lnum}_{idx}_u", rw, ent, "usage", sp, kd, rng, 1)
        n4_lessons.setdefault(str(lnum), []).append({"w": rw, "r": ent["r"], "p": ent.get("p", ""), "m": ent.get("m", ""), "q_read": q_read, "q_use": q_use})
    books_meta.append({
        "id": "n4_signs",
        "title": "JLPT N5/N4 & JFT Daily Signs",
        "subtitle": "Topic Groups 1–6 (Signs, Work, Travel, Daily Life)",
        "lessons": n4_lessons,
    })

    (OUT / "books.json").write_text(json.dumps({"books": books_meta}, ensure_ascii=False))

    # Build 25 Mixed Kanji Mocks (40 Qs each = 1,000 Qs total)
    # Tiered repeat counts: Easy=1x, Medium=2x, Hard=3-4x; max 1x per mock
    all_pool_words = list(dict.fromkeys(list(irodori_words) + extra_words))
    word_slots = []
    for w in all_pool_words:
        ent = kd[w]
        if any(c in HARD_CHARS for c in w):
            reps = 3 if len(word_slots) % 2 == 0 else 4
        elif all(c in EASY_CHARS for c in w):
            reps = 1
        else:
            reps = 2
        word_slots.append((w, ent, reps))

    # Expand to ~1,000 question instances
    NUM_MOCKS = 25
    QS_PER_MOCK = 40
    mock_words: list[list[tuple[str, dict, str, int]]] = [[] for _ in range(NUM_MOCKS)]
    mock_used_words: list[set[str]] = [set() for _ in range(NUM_MOCKS)]

    # Sort hard words first so they spread cleanly across mocks
    word_slots.sort(key=lambda x: x[2], reverse=True)
    cursor = 0
    for w, ent, reps in word_slots:
        for r_idx in range(reps):
            # Find next mock that doesn't already have w and has < QS_PER_MOCK
            placed = False
            for step in range(NUM_MOCKS):
                mi = (cursor + step) % NUM_MOCKS
                if len(mock_words[mi]) < QS_PER_MOCK and w not in mock_used_words[mi]:
                    qtype = "reading" if (r_idx % 2 == 0) else "usage"
                    mock_words[mi].append((w, ent, qtype, r_idx))
                    mock_used_words[mi].add(w)
                    cursor = (mi + 1) % NUM_MOCKS
                    placed = True
                    break
            if not placed:
                break

    # Top up any mock < 40 Qs with unused A2 words from kd
    spare = [k for k, v in kd.items() if v.get("a2") == 1 and v.get("r") and k not in irodori_words]
    rng.shuffle(spare)
    sp_idx = 0
    for mi in range(NUM_MOCKS):
        while len(mock_words[mi]) < QS_PER_MOCK and sp_idx < len(spare):
            w = spare[sp_idx]
            sp_idx += 1
            if w not in mock_used_words[mi]:
                qtype = "reading" if len(mock_words[mi]) % 2 == 0 else "usage"
                mock_words[mi].append((w, kd[w], qtype, 0))
                mock_used_words[mi].add(w)

    index_list = []
    tiers = ["easy", "medium", "hard"]
    for mi in range(NUM_MOCKS):
        mid = f"k{mi + 1:02d}"
        items = mock_words[mi]
        # Ensure real mixed feel: shuffle so Reading & Usage are interleaved
        rng.shuffle(items)
        qs = []
        for qi, (w, ent, qtype, r_idx) in enumerate(items):
            qs.append(build_question(f"{mid}_q{qi + 1:02d}", w, ent, qtype, sent_pool.get(w, []), kd, rng, r_idx))

        hard_cnt = sum(1 for q in qs if q["diff"] == "hard")
        tier = "hard" if hard_cnt >= 16 else ("easy" if hard_cnt <= 8 else "medium")
        r_cnt = sum(1 for q in qs if q["cat"] == "Kanji Reading")
        u_cnt = len(qs) - r_cnt
        mock_obj = {
            "id": mid,
            "title": f"Kanji Mock #{mi + 1:02d} · JFT-Basic Mixed Drill",
            "tier": tier,
            "subtitle": f"{r_cnt} Reading + {u_cnt} Usage · {len(qs)} Questions · Similar-Kanji Traps",
            "timeMin": 20,
            "sections": [
                {
                    "name": "Kanji Reading & Usage",
                    "timeMin": 20,
                    "questions": qs,
                }
            ],
        }
        (OUT / f"{mid}.json").write_text(json.dumps(mock_obj, ensure_ascii=False))
        index_list.append({
            "id": mid,
            "title": mock_obj["title"],
            "subtitle": mock_obj["subtitle"],
            "tier": tier,
            "totalQ": len(qs),
            "listenQ": 0,
            "timeMin": 20,
        })

    (OUT / "index.json").write_text(json.dumps(index_list, ensure_ascii=False, indent=2))
    total_qs = sum(x["totalQ"] for x in index_list)
    book_words_total = sum(len(v) for b in books_meta for v in b["lessons"].values())
    print(f"Done! {len(index_list)} Kanji mocks ({total_qs} Qs) + {len(books_meta)} books ({book_words_total} lesson entries)")


if __name__ == "__main__":
    main()
