# -*- coding: utf-8 -*-
"""Replace 12 text clips in pools_listening_fresh_9..12 with 12 Outdoor Town Map [a-d] questions."""
import importlib
import pprint

TOWN_MAPS = {
    9: {
        "L2268": {
            "id": "L2268",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_supermarket_neighbor",
            "trap": "correction",
            "turns": [
                ("young_m", "すみません、この 近くに 郵便局は ありますか。"),
                ("calm_f", "ええ、この 道を まっすぐ 行って、一つ目の 信号を 右に 曲がって ください。"),
                ("young_m", "はい、右に 曲がると スーパーが 見えますか。"),
                ("calm_f", "そうです。前は スーパーの すぐ 隣に あったんですが、今は 先月 引っ越して、スーパーの 向かい側の 銀行の 隣に なりましたよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "新しい 郵便局は どこですか。",
                ["c", "a", "b", "d"],
                "medium",
                "一つ目の 信号を 右へ曲がり、スーパーの 隣(b)ではなく、向かい側の 銀行の 隣(c)に あります。"
            )]
        },
        "L2269": {
            "id": "L2269",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_bakery_corner",
            "trap": "elimination",
            "turns": [
                ("young_f", "あのう、おいしい パン屋さんは どこですか。"),
                ("staff_m", "ここから まっすぐ 歩いて、二つ目の 角を 左に 曲がって ください。"),
                ("young_f", "一つ目の 角では なくて、二つ目ですね。"),
                ("staff_m", "はい。左に 曲がると、すぐ 右側に 花屋が あります。パン屋は その 花屋の 隣では なく、道を 渡った 公園の 前に ありますよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "パン屋さんは どこですか。",
                ["d", "a", "b", "c"],
                "medium",
                "二つ目の 角を 左へ曲がり、花屋の 隣(c)ではなく 道を 渡った 公園の 前(d)です。"
            )]
        },
        "L2270": {
            "id": "L2270",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_koban_crosswalk",
            "trap": "T2",
            "turns": [
                ("young_m", "すみません、交番は どこに ありますか。"),
                ("staff_f", "まず 目の前の 横断歩道を 渡って、左へ まっすぐ 行って ください。"),
                ("young_m", "コンビニの 前に ある 建物ですか。"),
                ("staff_f", "いいえ、それは バス停の 待合室です。コンビニを 過ぎて、次の 信号の 手前に 交番が ありますよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "交番は どこですか。",
                ["b", "a", "c", "d"],
                "easy",
                "横断歩道を 渡って 左へ進み、コンビニ前(a)を 過ぎた 信号の 手前(b)が 交番です。"
            )]
        },
    },
    10: {
        "L2372": {
            "id": "L2372",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_clinic_pharmacy",
            "trap": "elimination",
            "turns": [
                ("young_f", "すみません、この 辺りに 歯医者さんは ありますか。"),
                ("calm_f", "この 通りを まっすぐ 行くと、左側に 大きな 薬局が あります。"),
                ("young_f", "薬局の 隣ですか。"),
                ("calm_f", "以前は 隣に あったんですけど、今は 薬局の 角を 右に 曲がって、二つ目の 建物の 一階に ありますよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "歯医者さんは どこですか。",
                ["c", "a", "b", "d"],
                "medium",
                "薬局の 隣(a)ではなく、薬局の 角を 右へ曲がった 二つ目の 建物(c)です。"
            )]
        },
        "L2373": {
            "id": "L2373",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_hospital_bus",
            "trap": "correction",
            "turns": [
                ("young_m", "あのう、市民病院へ 行くには どう 行けば いいですか。"),
                ("staff_m", "この 道を まっすぐ 行って、突き当たりを 左に 曲がって ください。"),
                ("young_m", "突き当たりを 右では なくて、左ですね。"),
                ("staff_m", "そうです。少し 歩くと 左側に スーパーが 見えます。病院は その スーパーの 隣の 広い 建物ですよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "市民病院は どこですか。",
                ["b", "a", "c", "d"],
                "easy",
                "突き当たりを 左へ曲がり、スーパーの 隣(b)に 市民病院が あります。"
            )]
        },
        "L2375": {
            "id": "L2375",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_drugstore_bridge",
            "trap": "T3",
            "turns": [
                ("young_f", "すみません、ドラッグストアは どこですか。"),
                ("staff_f", "この 道を まっすぐ 行って、小さい 橋を 渡って ください。"),
                ("young_f", "橋を 渡った すぐ 右側ですか。"),
                ("staff_f", "右側は 喫茶店です。橋を 渡って そのまま まっすぐ 行って、一つ目の 角を 左に 曲がった ところに ありますよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "ドラッグストアは どこですか。",
                ["d", "a", "b", "c"],
                "medium",
                "橋を 渡って すぐ右(b)ではなく、まっすぐ進み 一つ目の 角を 左へ曲がった 所(d)です。"
            )]
        },
    },
    11: {
        "L2478": {
            "id": "L2478",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_library_park",
            "trap": "elimination",
            "turns": [
                ("young_m", "すみません、市立図書館は どちらですか。"),
                ("calm_f", "まず 一つ目の 信号を 左に 曲がって、公園の 横を まっすぐ 歩いて ください。"),
                ("young_m", "公園の 中を 通るんですか。"),
                ("calm_f", "いいえ、公園の 外の 道を 進みます。公園が 終わる 角の 向かい側に、茶色い 建物の 図書館が ありますよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "市立図書館は どこですか。",
                ["c", "a", "b", "d"],
                "medium",
                "一つ目の 信号を 左へ曲がり、公園の 外の 道を 進んで 角の 向かい側(c)に あります。"
            )]
        },
        "L2479": {
            "id": "L2479",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_cityhall_post",
            "trap": "correction",
            "turns": [
                ("young_f", "あのう、区役所は どこですか。"),
                ("staff_m", "この 広い 道を まっすぐ 行って、二つ目の 信号を 右に 曲がります。"),
                ("young_f", "銀行の 前の 道ですね。"),
                ("staff_m", "はい。右に 曲がったら、すぐ 左側に 郵便局が あります。区役所は 郵便局の 隣では なくて、その 向かい側ですよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "区役所は どこですか。",
                ["d", "a", "b", "c"],
                "medium",
                "二つ目の 信号を 右へ曲がり、郵便局の 隣(c)ではなく 向かい側(d)が 区役所です。"
            )]
        },
        "L2480": {
            "id": "L2480",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_laundry_station",
            "trap": "T2",
            "turns": [
                ("young_m", "すみません、この 近くに コインランドリーは ありますか。"),
                ("staff_f", "ここから 駅の ほうへ まっすぐ 行って、一つ目の 角を 右に 曲がって ください。"),
                ("young_m", "八百屋の 隣ですか。"),
                ("staff_f", "八百屋は もっと 先ですよ。角を 曲がって、スーパーの 手前に ある 小さい お店が コインランドリーです。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "コインランドリーは どこですか。",
                ["a", "b", "c", "d"],
                "easy",
                "一つ目の 角を 右へ曲がり、スーパーの 手前(a)に コインランドリーが あります。"
            )]
        },
    },
    12: {
        "L2587": {
            "id": "L2587",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_bookstore_cafe",
            "trap": "elimination",
            "turns": [
                ("young_f", "すみません、大きな 本屋さんは どこですか。"),
                ("staff_m", "この 道を まっすぐ 行って、カフェの 角を 左に 曲がって ください。"),
                ("young_f", "カフェの 隣の ビルですか。"),
                ("staff_m", "いいえ、そこは 映画館です。映画館の 前を 通って、次の 信号の 角に ある ビルが 本屋さんですよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "本屋さんは どこですか。",
                ["c", "a", "b", "d"],
                "medium",
                "カフェの 角を 左へ曲がり、映画館(b)を 過ぎた 次の 信号の 角(c)が 本屋です。"
            )]
        },
        "L2590": {
            "id": "L2590",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_gym_supermarket",
            "trap": "correction",
            "turns": [
                ("young_m", "あのう、スポーツジムは どこに ありますか。"),
                ("calm_f", "まず 一つ目の 角を 右に 曲がって、スーパーの 前まで 行って ください。"),
                ("young_m", "スーパーの 上の 階ですか。"),
                ("calm_f", "いいえ、ジムは スーパーの 二階では なくて、スーパーを 通り過ぎて 左に 曲がった 駐車場の 隣ですよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "スポーツジムは どこですか。",
                ["d", "a", "b", "c"],
                "hard",
                "一つ目の 角を 右へ曲がり、スーパー(b)を 過ぎて 左へ曲がった 駐車場の 隣(d)です。"
            )]
        },
        "L2591": {
            "id": "L2591",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "town_map_restaurant_hotel",
            "trap": "T2",
            "turns": [
                ("young_f", "すみません、駅前の インド料理の 店は どこですか。"),
                ("staff_f", "この 通りを まっすぐ 行って、ホテルの 前の 信号を 左に 曲がって ください。"),
                ("young_f", "ホテルの すぐ 後ろですか。"),
                ("staff_f", "いいえ、ホテルの 後ろは 駐車場です。左に 曲がって 二軒目の、コンビニの 隣に ありますよ。")
            ],
            "qs": [(
                "Listen to the two people on the street. Look at the town map.",
                "インド料理の 店は どこですか。",
                ["b", "a", "c", "d"],
                "medium",
                "ホテルの 前の 信号を 左へ曲がり、二軒目の コンビニの 隣(b)に あります。"
            )]
        },
    }
}

for pool_num, replacements in TOWN_MAPS.items():
    fname = f"pools_listening_fresh_{pool_num}.py"
    mod = importlib.import_module(f"pools_listening_fresh_{pool_num}")
    items = getattr(mod, f"FRESH_LISTEN_{pool_num}")
    new_list = [replacements.get(it["id"], it) for it in items]
    header = open(fname, encoding="utf-8").read().split(f"FRESH_LISTEN_{pool_num} = ")[0]
    body = pprint.pformat(new_list, width=120, sort_dicts=False)
    with open(fname, "w", encoding="utf-8") as f:
        f.write(header + f"FRESH_LISTEN_{pool_num} = " + body + "\n")
    print(f"Updated {fname}: replaced {list(replacements.keys())}")
