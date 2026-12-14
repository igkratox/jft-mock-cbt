# -*- coding: utf-8 -*-
"""Replace 12 text clips in pools_listening_fresh_9..12 with 6 Map [a-d] and 6 Step-Order items."""
import importlib

NEW_ITEMS = {
    9: {
        "L2273": {
            "id": "L2273",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "map_office_meeting_b",
            "trap": "elimination",
            "turns": [
                ("young_m", "すみません、午後二時からの 会議は どの 部屋ですか。"),
                ("staff_f", "あ、第二会議室ですね。この 廊下を まっすぐ 行って、エレベーターの 前を 右に 曲がって ください。"),
                ("young_m", "はい、右に 曲がって、すぐ 左側の 部屋ですか。"),
                ("staff_f", "いいえ、左側は 休憩室です。もう少し 奥へ 行った 右側の 部屋ですよ。入口に『B』と 書いて あります。")
            ],
            "qs": [(
                "Listen to the conversation in an office. Look at the floor map.",
                "第二会議室は どこですか。",
                ["c", "a", "b", "d"],
                "medium",
                "廊下を まっすぐ行って、エレベーターの前を 右に 曲がり、奥の 右側の 部屋 (c) です。"
            )]
        },
        "L2274": {
            "id": "L2274",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "map_warehouse_boxes",
            "trap": "correction",
            "turns": [
                ("young_m", "店長、空いた ダンボールは どこに 置けば いいですか。"),
                ("manager_m", "いつもは トラックの 近くの 青い 棚の 横だけど、今日は 荷物が 多いから そこは ダメなんだ。"),
                ("young_m", "じゃあ、入口の 左の コーナーで いいですか。"),
                ("manager_m", "そこは 通路だから 危ないよ。奥の エレベーターの 隣、赤い マークの 場所に 積んで ください。")
            ],
            "qs": [(
                "Listen to the conversation at a warehouse. Look at the floor map.",
                "今日、ダンボールは どこに 置きますか。",
                ["d", "a", "b", "c"],
                "medium",
                "入口の 左 (a) でも 青い 棚の 横 (b) でもなく、奥の エレベーターの 隣 (d) に 置きます。"
            )]
        },
        "L2275": {
            "id": "L2275",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "steps_fire_extinguisher",
            "trap": "order",
            "turns": [
                ("manager_m", "今日は 消火器の 使い方を 練習します。まず、上の 黄色い ピンを 抜いて ください。"),
                ("young_f", "はい、ピンを 抜きました。"),
                ("manager_m", "次に、ホースを 外して 火の もとに 向けます。それから、レバーを 強く 握って ください。"),
                ("young_f", "レバーを 握るんですね。"),
                ("manager_m", "そうです。最後は、ほうきで 掃くように 左右に 振って 消します。")
            ],
            "qs": [(
                "Listen to the safety training. Look at the 4 step illustrations.",
                "消火器の 正しい 順番は どれですか。",
                ["b → a → d → c", "a → b → d → c", "b → d → a → c"],
                "medium",
                "まず ピンを抜く(b) → 火に向ける(a) → レバーを握る(d) → 左右に振る(c) の順です。"
            )]
        },
    },
    10: {
        "L2378": {
            "id": "L2378",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "map_hospital_blood_test",
            "trap": "elimination",
            "turns": [
                ("young_f", "すみません、血液検査の 部屋は どこですか。"),
                ("staff_m", "あちらの 受付の 後ろの 通路を 入って ください。"),
                ("young_f", "薬局の 隣ですか。"),
                ("staff_m", "薬局の 隣は レントゲン室です。その もう一つ 向こう、階段の 前に ある 部屋が 採血室ですよ。")
            ],
            "qs": [(
                "Listen to the conversation at a hospital. Look at the floor map.",
                "採血室は どこですか。",
                ["d", "a", "b", "c"],
                "medium",
                "受付の 後ろを 入り、薬局・レントゲン室を 過ぎた 階段の 前 (d) が 採血室です。"
            )]
        },
        "L2379": {
            "id": "L2379",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "steps_clinic_kiosk",
            "trap": "order",
            "turns": [
                ("staff_f", "初めての 方は、こちらの 受付機で お願いします。まず、保険証を 入れて ください。"),
                ("young_m", "はい、入れました。"),
                ("staff_f", "次に、画面で『内科』を タッチします。すると 番号の 紙が 出ますから、それを 取って ロビーで 待って いて ください。")
            ],
            "qs": [(
                "Listen to the clinic receptionist. Look at the 4 step illustrations.",
                "受付の 正しい 順番は どれですか。",
                ["b → d → a → c", "d → b → a → c", "b → a → d → c"],
                "easy",
                "保険証を入れる(b) → 画面をタッチ(d) → 番号札を取る(a) → ロビーで待つ(c) の順です。"
            )]
        },
        "L2380": {
            "id": "L2380",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "steps_handwashing",
            "trap": "order",
            "turns": [
                ("calm_f", "料理を 始める 前に、正しい 手洗いの 順番を 確認しましょう。"),
                ("young_f", "はい。まず 水で 手を ぬらしますね。"),
                ("calm_f", "そうです。次に 石けんを つけて 指の 間まで よく 洗います。それから 水で しっかり 流して、最後に ペーパータオルで ふいて ください。")
            ],
            "qs": [(
                "Listen to the hygiene training. Look at the 4 step illustrations.",
                "手洗いの 正しい 順番は どれですか。",
                ["d → b → a → c", "b → d → a → c", "d → a → b → c"],
                "easy",
                "水でぬらす(d) → 石けんで洗う(b) → 水で流す(a) → タオルでふく(c) の順です。"
            )]
        },
    },
    11: {
        "L2483": {
            "id": "L2483",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "map_town_bicycle_parking",
            "trap": "T2",
            "turns": [
                ("young_m", "すみません、駅の 近くに 自転車を 止める ところは ありますか。"),
                ("staff_f", "駅の 北口を 出て、コンビニの前を 左に 曲がって ください。"),
                ("young_m", "公園の 前の ところですか。"),
                ("staff_f", "いいえ、公園の 前は バイク専用です。その先の 郵便局の 向かい側に 無料の 駐輪場が ありますよ。")
            ],
            "qs": [(
                "Listen to the conversation near a station. Look at the town map.",
                "無料の 駐輪場は どこですか。",
                ["c", "a", "b", "d"],
                "medium",
                "北口を出て コンビニ前を 左へ曲がり、公園を 過ぎた 郵便局の 向かい側 (c) です。"
            )]
        },
        "L2484": {
            "id": "L2484",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "map_apartment_garbage",
            "trap": "correction",
            "turns": [
                ("young_f", "あのう、この アパートの ゴミ出し場所は どこですか。入口の ポストの 横ですか。"),
                ("staff_m", "いいえ、あそこは 自転車置き場です。建物の 横を 通って 裏口へ 出てください。"),
                ("young_f", "裏口を 出た 右側ですか。"),
                ("staff_m", "右側には 自動販売機が あります。ゴミ置き場は 左側の 青い ボックスの中ですよ。")
            ],
            "qs": [(
                "Listen to the conversation at an apartment. Look at the map.",
                "ゴミ出し場所は どこですか。",
                ["d", "a", "b", "c"],
                "medium",
                "裏口を 出た 左側の 青い ボックス (d) が ゴミ出し場所です。"
            )]
        },
        "L2485": {
            "id": "L2485",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "steps_coin_laundry",
            "trap": "order",
            "turns": [
                ("staff_f", "この コインランドリーの 使い方を 説明しますね。まず、洗濯物を 中に 入れます。"),
                ("young_m", "洗剤も 入れるんですか。"),
                ("staff_f", "自動なので いりません。ドアを 閉めて お金を 入れて ください。それから スタートボタンを 押します。終わったら 音が 鳴るので、取り出して ください。")
            ],
            "qs": [(
                "Listen to the conversation at a coin laundry. Look at the 4 step illustrations.",
                "正しい 順番は どれですか。",
                ["b → a → c → d", "a → b → c → d", "b → c → a → d"],
                "easy",
                "洗濯物を入れる(b) → ドアを閉めてお金を入れる(a) → スタート(c) → 取り出す(d) の順です。"
            )]
        },
    },
    12: {
        "L2593": {
            "id": "L2593",
            "sfx": "none",
            "opt_type": "card",
            "card_spec": "map_store_gift_counter",
            "trap": "elimination",
            "turns": [
                ("young_f", "すみません、プレゼント用の ラッピングを お願いしたいんですが、どこですか。"),
                ("staff_m", "一階の サービスカウンターですね。エスカレーターを 降りて、靴売り場の 前を まっすぐ 行って ください。"),
                ("young_f", "レジの 横ですか。"),
                ("staff_m", "レジの 横は 荷物預かり所です。その 奥の 花屋の 隣に ありますよ。")
            ],
            "qs": [(
                "Listen to the conversation at a department store. Look at the floor map.",
                "サービスカウンターは どこですか。",
                ["c", "a", "b", "d"],
                "medium",
                "エスカレーターを 降りて 靴売り場の 前を 進み、レジ横を 過ぎた 花屋の 隣 (c) です。"
            )]
        },
        "L2594": {
            "id": "L2594",
            "sfx": "konbini",
            "opt_type": "card",
            "card_spec": "steps_self_checkout",
            "trap": "order",
            "turns": [
                ("staff_f", "セルフレジは 簡単ですよ。まず、画面の『スタート』を 押して ください。"),
                ("young_m", "はい。それから 商品の バーコードを 読み取るんですね。"),
                ("staff_f", "そうです。全部 終わったら、支払い方法で『電子マネー』を 選んで、最後に カードを 光る ところに タッチして ください。")
            ],
            "qs": [(
                "Listen to the convenience store clerk. Look at the 4 step illustrations.",
                "セルフレジの 正しい 順番は どれですか。",
                ["c → a → b → d", "a → c → b → d", "c → b → a → d"],
                "medium",
                "スタートを押す(c) → バーコードを読む(a) → 支払い方法を選ぶ(b) → カードをタッチ(d) の順です。"
            )]
        },
        "L2595": {
            "id": "L2595",
            "sfx": "station",
            "opt_type": "card",
            "card_spec": "steps_ticket_machine",
            "trap": "order",
            "turns": [
                ("staff_m", "切符の 買い方ですね。まず、左側の 人数ボタンで『二人』を 押して ください。"),
                ("young_f", "はい、二人ですね。"),
                ("staff_m", "次に、画面の 料金から『二百四十円』を 選びます。それから お金を 入れて ください。最後に 切符と おつりが 出ますよ。")
            ],
            "qs": [(
                "Listen to the station staff. Look at the 4 step illustrations.",
                "切符を 買う 正しい 順番は どれですか。",
                ["b → c → a → d", "c → b → a → d", "b → a → c → d"],
                "medium",
                "人数ボタンを押す(b) → 料金を選ぶ(c) → お金を入れる(a) → 切符とつりを取る(d) の順です。"
            )]
        },
    }
}

for pool_num, replacements in NEW_ITEMS.items():
    fname = f"pools_listening_fresh_{pool_num}.py"
    mod = importlib.import_module(f"pools_listening_fresh_{pool_num}")
    items = getattr(mod, f"FRESH_LISTEN_{pool_num}")
    new_list = []
    for it in items:
        if it["id"] in replacements:
            new_list.append(replacements[it["id"]])
        else:
            new_list.append(it)
    header = open(fname, encoding="utf-8").read().split(f"FRESH_LISTEN_{pool_num} = ")[0]
    import pprint
    body = pprint.pformat(new_list, width=120, sort_dicts=False)
    with open(fname, "w", encoding="utf-8") as f:
        f.write(header + f"FRESH_LISTEN_{pool_num} = " + body + "\n")
    print(f"Updated {fname}: replaced {list(replacements.keys())}")
