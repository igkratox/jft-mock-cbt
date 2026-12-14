# -*- coding: utf-8 -*-
"""
Brand-new JFT-Basic A2 Listening Pool — Batch 9 (L2171-L2275, ~120 Qs)
Theme: Workplace, Factory, Caregiving, Food Service, Agriculture, Shifts, Overtime, Safety Rules, Boss/Coworker Calls.
Zero legacy reuse. Natural N5/N4/JFT-A2 spoken Japanese with mixed traps & lengths.
"""

FRESH_LISTEN_9 = [
    {
        "id": "L2171",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a factory worker wearing a yellow safety helmet and white work gloves",
            "a factory worker wearing a white cap and a blue apron without gloves",
            "a factory worker wearing safety glasses and earmuffs without a helmet"
        ],
        "trap": "T1",
        "turns": [
            ("manager_m", "今日から 新しい 工場の ラインに 入りますね。"),
            ("young_m", "はい、よろしく お願いします。ヘルメットは かぶりました。"),
            ("manager_m", "あ、手袋も 忘れずに つけてください。機械が 危ないですから。"),
            ("young_m", "わかりました。すぐ つけます。")
        ],
        "qs": [(
            "Listen to the manager and a new worker at a factory.",
            "男の人は これから 何を つけますか。",
            ["手袋", "ヘルメット", "めがね"],
            "medium",
            "হেলমেট আগেই পরেছে, তবে ম্যানেজার মেশিন বিপজ্জনক বলে 手袋 (গ্লাভস) পরতে বলেছেন।"
        )]
    },
    {
        "id": "L2172",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("manager_m", "はい、鈴木食品です。"),
            ("young_f", "おはようございます。アルバイトの リンです。すみません、バスが 遅れていて、九時に 間に合いそうに ありません。"),
            ("manager_m", "そうですか。今 どこですか。"),
            ("young_f", "駅の 近くです。あと 十五分ぐらいで 着きます。九時十五分には お店に 入れます。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "女の人は 何時に お店に 着きますか。",
            ["9時15分", "9時", "9時30分"],
            "medium",
            "৯টার শিফটে পৌঁছাতে পারবে না, তবে ১৫ মিনিট পর অর্থাৎ ৯টা ১৫-তে (9時15分) দোকানে পৌঁছাবে।"
        )]
    },
    {
        "id": "L2173",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "shift_schedule_board",
        "trap": "elimination",
        "turns": [
            ("calm_f", "来週の シフト、見ましたか。"),
            ("young_m", "いいえ、まだです。水曜日は 休みですよね。"),
            ("calm_f", "あ、水曜日は 人が 足りないから、出ることに なりましたよ。そのかわり、木曜日が 休みです。"),
            ("young_m", "えっ、そうなんですか。じゃあ、金曜日と 土曜日は どうですか。"),
            ("calm_f", "金曜日も 土曜日も 朝から 仕事です。")
        ],
        "qs": [(
            "Listen to two coworkers talking about next week's schedule.",
            "男の人は 来週の 何曜日に 休みますか。",
            ["木曜日", "水曜日", "金曜日"],
            "hard",
            "বুধবার লোক কম থাকায় কাজ করবে, তার বদলে বৃহস্পতিবার (木曜日) ছুটি পাবে।"
        )]
    },
    {
        "id": "L2174",
        "sfx": "none",
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("staff_f", "山田さん、今晩 みんなで ご飯を 食べに 行きませんか。"),
            ("young_m", "いいですね。でも、今日は ちょっと 残業が あるんです。"),
            ("staff_f", "あ、そうなんですか。何時まで ですか。"),
            ("young_m", "七時までです。昨日の 夜は すごく 早く 帰れたんですけどね。"),
            ("staff_f", "じゃあ、また 今度に しましょう。")
        ],
        "qs": [(
            "Listen to the conversation at the workplace.",
            "男の人は どうして ご飯に 行きませんか。",
            ["今日 残業が あるから", "昨日 早く 帰ったから", "お金が ないから"],
            "medium",
            "আজ ওভারটাইম (残業) থাকায় সে রাতের খাবারে যেতে পারবে না।"
        )]
    },
    {
        "id": "L2175",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a caregiver pushing an elderly woman in a wheelchair along a bright hallway",
            "a caregiver serving a tray of warm lunch to an elderly person at a table",
            "a caregiver folding clean white towels in a care facility"
        ],
        "trap": "T2",
        "turns": [
            ("calm_f", "田中さん、お昼の 準備は もう 終わりましたか。"),
            ("young_f", "はい、ご飯は もう みんなの テーブルに 置きました。タオルも さっき 山田さんが たたんで くれましたよ。"),
            ("calm_f", "そうですか、助かりますね。じゃあ、次は 三階の 木村さんを 車いすで 食堂まで 連れてきて くれますか。"),
            ("young_f", "はい、すぐ 行ってきます。")
        ],
        "qs": [(
            "Listen to the conversation at a care facility.",
            "女の人は これから 何を しますか。",
            ["木村さんを 車いすで 連れてくる", "みんなの テーブルに ご飯を 置く", "タオルを たたむ"],
            "medium",
            "খাবার রাখা হয়ে গেছে এবং তোয়ালে ইয়ামাদা-সান ভাঁজ করে দিয়েছেন, তাই সে এখন কিমুরা-সানকে হুইলচেয়ারে (車いす) করে নিয়ে আসবে।"
        )]
    },
    {
        "id": "L2176",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("manager_m", "今日の 仕事は ここまでです。お疲れ様でした。"),
            ("young_m", "お疲れ様でした。あの、明日の 朝の 野菜の 収穫は 何時からですか。"),
            ("manager_m", "いつもは 六時からですが、明日は 雨が 降りそうなので、一時間 早く 五時に 始めようと 思いました。"),
            ("young_m", "えっ、五時ですか。まだ 暗いですね。"),
            ("manager_m", "そうですね。やっぱり 五時は 危ないから、三十分だけ 早く して、五時半から 始めます。"),
            ("young_m", "五時半ですね。わかりました。")
        ],
        "qs": [(
            "Listen to the conversation on a farm.",
            "明日の 朝、何時に 仕事を 始めますか。",
            ["5時30分", "6時", "5時"],
            "hard",
            "সাধারণত ৬টায় শুরু হয় এবং প্রথমে ৫টার কথা ভাবা হয়েছিল, কিন্তু অন্ধকার থাকায় শেষ পর্যন্ত ৩০ মিনিট এগিয়ে ৫টা ৩০-এ (5時30分) শুরু হবে।"
        )]
    },
    {
        "id": "L2177",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a stack of cardboard boxes taped neatly on a wooden pallet in a warehouse",
            "a row of empty plastic crates stacked near a delivery truck",
            "a worker sweeping the warehouse floor with a broom"
        ],
        "trap": "none",
        "turns": [
            ("staff_m", "この 段ボール、もう テープを はりましたか。"),
            ("young_f", "はい、全部 はりました。トラックに 乗せますか。"),
            ("staff_m", "いいえ、まだ トラックが 来ていないので、あそこの 木の パレットの 上に 積んでおいて ください。")
        ],
        "qs": [(
            "Listen to the conversation in a warehouse.",
            "女の人は この後、段ボールを どうしますか。",
            ["木の パレットの 上に 積む", "トラックに 乗せる", "テープを はる"],
            "easy",
            "ট্রাক এখনো আসেনি, তাই কার্ডবোর্ডের বাক্সগুলো কাঠের প্যালেটের (木のパレット) ওপর সাজিয়ে রাখতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2178",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("calm_f", "はい、さくら介護センターです。"),
            ("young_m", "あ、夜勤の グエンです。すみません、熱が 三十八度 あって、今日の 夜は 行けそうに ありません。"),
            ("calm_f", "えっ、三十八度ですか。それは 大変ですね。病院には 行きましたか。"),
            ("young_m", "はい、さっき 行って 薬を もらいました。明日の 朝には 熱が 下がると思います。"),
            ("calm_f", "わかりました。今日は ゆっくり 休んでください。別の 人を 探しますから。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "男の人は どうして 今日の 夜 休みますか。",
            ["熱が あるから", "病院へ 行くから", "薬を 買いに行くから"],
            "medium",
            "৩৮ ডিগ্রি জ্বর (熱がある) থাকায় সে আজ রাতের শিফটে কাজ করতে পারবে না।"
        )]
    },
    {
        "id": "L2179",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "safety_poster",
        "trap": "T5",
        "turns": [
            ("manager_m", "みなさん、工場の 安全の ルールを 確認します。"),
            ("young_f", "はい。機械を 止める時は、赤い ボタンを 押しますよね。"),
            ("manager_m", "そうです。それから、床が ぬれている 時は 危ないですから、絶対に 走らないで ください。"),
            ("young_f", "わかりました。あと、飲み物は 休憩室だけで 飲みますよね。"),
            ("manager_m", "ええ、作業場に 持って入らないで ください。")
        ],
        "qs": [
            (
                "Listen to the safety explanation at a factory.",
                "機械を 止める時、どうしますか。",
                ["赤い ボタンを 押す", "休憩室へ 行く", "店長を 呼ぶ"],
                "easy",
                "মেশিন বন্ধ করার সময় লাল বাটন (赤いボタン) চাপতে হয়।"
            ),
            (
                "Listen to the safety explanation at a factory.",
                "工場で してはいけない ことは 何ですか。",
                ["ぬれた 床で 走ること", "休憩室で 水を 飲むこと", "赤い ボタンを 押すこと"],
                "medium",
                "মেঝে ভেজা থাকলে দৌড়ানো (走ること) সম্পূর্ণ নিষেধ।"
            )
        ]
    },
    {
        "id": "L2180",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_m", "レストランの 掃除、どこから 始めますか。"),
            ("young_f", "まず、テーブルを ふきましょう。お客さんが 来る前に きれいに したいですから。"),
            ("staff_m", "じゃあ、私が テーブルを ふきますね。あなたは トイレを お願いします。"),
            ("young_f", "あ、トイレは さっき 店長が 掃除しましたよ。それより、入口の ガラスを ふいた ほうが いいです。"),
            ("staff_m", "なるほど。じゃあ、そうしてください。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant before opening.",
            "女の人は これから どこを 掃除しますか。",
            ["入口の ガラス", "テーブル", "トイレ"],
            "hard",
            "পুরুষ কর্মী টেবিল মুছবে, টয়লেট ম্যানেজার আগেই পরিষ্কার করেছে, তাই নারী কর্মী প্রবেশদ্বারের কাচ (入口のガラス) মুছবে।"
        )]
    },
    {
        "id": "L2181",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a chef in a white uniform washing hands thoroughly at a stainless steel sink",
            "a chef chopping fresh green onions on a wooden cutting board",
            "a chef wiping down a stainless steel kitchen counter with a cloth"
        ],
        "trap": "T1",
        "turns": [
            ("manager_m", "キッチンに 入る 前に、まず 手を 洗ってください。"),
            ("young_m", "はい、石けんで 三十秒 洗いますね。"),
            ("manager_m", "ええ。手を 洗ったら、すぐ ねぎを 切ってください。お味噌汁に 使います。"),
            ("young_m", "わかりました。")
        ],
        "qs": [(
            "Listen to the chef and a helper in a restaurant kitchen.",
            "男の人は まず 何を しますか。",
            ["手を 洗う", "ねぎを 切る", "お味噌汁を 作る"],
            "medium",
            "রান্নাঘরে ঢোকার আগে প্রথমে (まず) সাবান দিয়ে ৩০ সেকেন্ড হাত ধুতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2182",
        "sfx": "car",
        "opt_type": "text",
        "trap": "T6",
        "turns": [
            ("young_m", "店長、トマトの 配達に 行ってきます。"),
            ("manager_m", "あ、ちょっと 待って。Aスーパーに 十箱、Bレストランに 五箱 ですよね。"),
            ("young_m", "はい、全部で 十五箱 トラックに 積みました。"),
            ("manager_m", "ごめん、さっき Bレストランから 電話が あって、三箱 増やしてほしいそうです。"),
            ("young_m", "えっ、じゃあ、あと 三箱 倉庫から 持ってきます。")
        ],
        "qs": [(
            "Listen to the conversation before a delivery.",
            "Bレストランに 全部で 何箱 持っていきますか。",
            ["8箱", "5箱", "18箱"],
            "hard",
            "আগে ছিল ৫ বাক্স, পরে রেস্তোরাঁ থেকে ৩ বাক্স বাড়াতে বলায় মোট ৫ + ৩ = ৮ বাক্স (8箱) নিয়ে যাবে।"
        )]
    },
    {
        "id": "L2183",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、この 機械が 変な 音を 出しています。"),
            ("staff_m", "どれどれ。あ、本当だ。すぐ 電源を 切ってください。"),
            ("young_f", "はい、切りました。修理の 人に 連絡しましょうか。"),
            ("staff_m", "ええ、でも 私が 連絡しますから、あなたは 隣の ラインを 手伝って ください。あ、その前に そこに 落ちている 部品を 箱に 片付けてからね。"),
            ("young_f", "わかりました。部品を 片付けてから、隣の ラインへ 行きます。")
        ],
        "qs": [(
            "Listen to the conversation in a factory.",
            "女の人は これから まず 何を しますか。",
            ["部品を 片付ける", "隣の ラインを 手伝う", "修理の 人に 連絡する"],
            "hard",
            "পুরুষ কর্মী মেরামতকারীকে ফোন করবে; নারী কর্মীকে পাশের লাইনে যাওয়ার আগে পড়ে থাকা পার্টসগুলো (部品) গুছিয়ে রাখতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2184",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "card",
        "card_spec": "overtime_form",
        "trap": "elimination",
        "turns": [
            ("manager_m", "はい、山田です。"),
            ("young_f", "課長、お疲れ様です。佐藤です。今日、残業を 二時間 しても いいですか。"),
            ("manager_m", "今日 ですか。書類の 仕事が 終わらないんですか。"),
            ("young_f", "はい、明日までの 資料が まだ 残っていて……。"),
            ("manager_m", "わかりました。でも、八時までには 帰ってください。九時までは だめですよ。")
        ],
        "qs": [(
            "Listen to the phone call between a worker and her boss.",
            "女の人は 今日 何時まで 残業しますか。",
            ["8時まで", "9時まで", "7時まで"],
            "hard",
            "ম্যানেজার বলেছেন রাত ৮টার মধ্যে (8時まで) বাড়ি ফিরতে হবে, ৯টা পর্যন্ত থাকা যাবে না।"
        )]
    },
    {
        "id": "L2185",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a farmer wearing rubber boots and a straw hat watering green lettuce in a greenhouse",
            "a farmer harvesting red strawberries into a small plastic basket in a greenhouse",
            "a farmer carrying a heavy bag of fertilizer outside a barn"
        ],
        "trap": "off_topic",
        "turns": [
            ("calm_f", "今日は ハウスの中で いちごを 取りましょう。"),
            ("young_m", "はい。昨日 水を やったから、赤くて おいしそうですね。"),
            ("calm_f", "そうですね。でも、小さいのは まだ 取らないで ください。大きくて 赤いのだけ かごに 入れて くださいね。"),
            ("young_m", "わかりました。あ、長ぐつを はいてきて よかったです。中が 少し ぬれていますね。")
        ],
        "qs": [(
            "Listen to the conversation at a farm.",
            "男の人は ハウスの中で 何を しますか。",
            ["大きくて 赤い いちごを 取る", "いちごに 水を やる", "小さい いちごを 全部 取る"],
            "medium",
            "গ্রিনহাউসের ভেতরে শুধু বড় ও লাল স্ট্রবেরি (大きくて赤いの) ঝুড়িতে তুলতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2186",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T7",
        "turns": [
            ("young_m", "介護の 仕事は 楽しいですが、夜勤が ちょっと 大変ですね。"),
            ("calm_f", "慣れるまでは 疲れますよね。月に 何回ぐらい ありますか。"),
            ("young_m", "四回ぐらいです。でも、夜勤の 次の 日は 必ず 休みですから、そこで ゆっくり 寝ます。"),
            ("calm_f", "それは いいですね。体には 気をつけて くださいね。")
        ],
        "qs": [(
            "Listen to two coworkers talking.",
            "男の人の 夜勤の 次の 日は どうですか。",
            ["必ず 休みだ", "また 夜勤が ある", "昼から 仕事が ある"],
            "medium",
            "নাইট শিফটের পরের দিন অবশ্যই ছুটি (必ず休み) থাকে।"
        )]
    },
    {
        "id": "L2187",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("staff_f", "お弁当を 詰める 作業、あと 何個 残っていますか。"),
            ("young_m", "ええと、午前中に 百二十個 作りました。全部で 二百個 必要なので、あと 八十個ですね。"),
            ("staff_f", "じゃあ、お昼休みの 後で、四人 で やれば 一時間で 終わりますね。"),
            ("young_m", "はい、頑張りましょう。")
        ],
        "qs": [(
            "Listen to the conversation at a bento factory.",
            "午後、あと 何個 お弁当を 作りますか。",
            ["80個", "120個", "200個"],
            "medium",
            "মোট ২০০টি লাগবে, সকালে ১২০টি তৈরি হয়েছে, তাই বিকেলে বাকি ৮০টি (80個) বানাতে হবে।"
        )]
    },
    {
        "id": "L2188",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a hotel cleaner pushing a housekeeping cart loaded with fresh white sheets",
            "a restaurant server carrying a tray with two cups of coffee",
            "a receptionist standing behind a hotel front desk smiling"
        ],
        "trap": "T8",
        "turns": [
            ("manager_m", "マリアさん、いつもは フロントの 仕事を していますが、今日は お願いが あります。"),
            ("young_f", "はい、何でしょうか。"),
            ("manager_m", "掃除の スタッフが 二人 休んでしまったんです。申し訳ないですが、今日は 客室の ベッドメイクを 手伝って くれませんか。"),
            ("young_f", "はい、大丈夫です。三階から 始めますか。")
        ],
        "qs": [(
            "Listen to the conversation at a hotel.",
            "女の人は 今日 何の 仕事を しますか。",
            ["部屋の 掃除と ベッドメイク", "フロントの 仕事", "レストランの 仕事"],
            "hard",
            "পরিচ্ছন্নতা কর্মী দুইজন ছুটিতে থাকায় ফ্রন্ট ডেস্কের বদলে আজ রুম ক্লিনিং ও বেড মেকিংয়ের কাজ করবে।"
        )]
    },
    {
        "id": "L2189",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("young_m", "すみません、昼休みは 十二時から ですか。"),
            ("staff_f", "Aグループの 人は 十二時から 一時までです。でも、リンさんは Bグループですね。"),
            ("young_m", "あ、はい。Bグループです。"),
            ("staff_f", "Bグループは 十二時半から 一時半までですよ。間違えないで くださいね。")
        ],
        "qs": [(
            "Listen to the conversation at a workplace.",
            "男の人の 昼休みは 何時から 何時までですか。",
            ["12時半から 1時半まで", "12時から 1時まで", "1時から 2時まで"],
            "medium",
            "সে B গ্রুপের কর্মী, তাই তার দুপুরের বিরতি ১২টা ৩০ থেকে ১টা ৩০ পর্যন্ত।"
        )]
    },
    {
        "id": "L2190",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}, 5: {"phone": True}},
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("manager_m", "はい、居酒屋まるちゃんです。"),
            ("young_f", "あ、店長、すみません。今日 六時からの シフトですが、少し 遅れます。"),
            ("manager_m", "えっ、何か ありましたか。寝坊ですか。"),
            ("young_f", "いいえ、家からは いつもどおり 出たんですが、電車が 事故で 止まってしまって……。バスも 道が 混んでいて 乗れませんでした。今、別の 電車に 乗り換えた ところです。"),
            ("manager_m", "そうですか。大変でしたね。何時ごろに 着きそうですか。"),
            ("young_f", "六時十五分に 着きたいですが、乗り換えに 時間が かかるので、やっぱり 六時二十分ごろに なります。すみません、急いで 行きます。")
        ],
        "qs": [
            (
                "Listen to the phone call.",
                "女の人は どうして 遅れますか。",
                ["電車が 止まったから", "寝坊したから", "道が 混んでいるから"],
                "hard",
                "সে দেরিতে ঘুম থেকে ওঠেনি বা শুধু রাস্তার জ্যামের কারণে নয়, দুর্ঘটনার কারণে ট্রেন থেমে যাওয়ায় (電車が止まったから) দেরি হচ্ছে।"
            ),
            (
                "Listen to the phone call.",
                "女の人は 何時ごろ お店に 着きますか。",
                ["6時20分ごろ", "6時15分ごろ", "7時ごろ"],
                "medium",
                "৬টা ১৫-তে পৌঁছাতে চাইলেও ট্রান্সফারে সময় লাগায় ৬টা ২০ নাগাদ (6時20分ごろ) দোকানে পৌঁছাবে।"
            )
        ]
    },
    {
        "id": "L2191",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "hygiene_checklist",
        "trap": "none",
        "turns": [
            ("staff_f", "工場に 入る 前の チェックを します。爪は 短く 切りましたか。"),
            ("young_m", "はい、今朝 切りました。"),
            ("staff_f", "指輪や 腕時計は 外しましたか。"),
            ("young_m", "あ、すみません、腕時計を つけた ままでした。すぐ 外して ロッカーに 入れます。")
        ],
        "qs": [(
            "Listen to the hygiene check before entering a food factory.",
            "男の人は これから 何を しますか。",
            ["腕時計を ロッカーに 入れる", "爪を 切る", "指輪を 外す"],
            "easy",
            "হাতঘড়ি (腕時計) খুলতে ভুলে গিয়েছিল, তাই এখন সেটি খুলে লকারে রাখবে।"
        )]
    },
    {
        "id": "L2192",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("calm_f", "おじいさん、お薬の 時間ですよ。お水を どうぞ。"),
            ("staff_m", "あ、佐藤さん、その 赤い 薬は ご飯の 後で 飲む 薬ですよ。"),
            ("calm_f", "えっ、そうでしたか。まだ 昼ごはんの 前ですね。じゃあ、この 白い 薬も 昼ごはんの 後ですか。"),
            ("staff_m", "いいえ、白い 方は 寝る 前に 飲む 薬ですから、今は 飲まなくて いいですよ。十二時に ご飯を 食べてから、赤い 薬を 飲んでもらって ください。")
        ],
        "qs": [(
            "Listen to two caregivers talking.",
            "赤い お薬は いつ 飲みますか。",
            ["昼ごはんの 後", "昼ごはんの 前", "寝る 前"],
            "medium",
            "সাদা ওষুধ ঘুমানোর আগে, আর লাল ওষুধটি দুপুরের খাবার খাওয়ার পর (昼ごはんの後) খেতে হবে।"
        )]
    },
    {
        "id": "L2193",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a farmer wearing work gloves sorting shiny green apples into boxes",
            "a farmer driving a red tractor across a plowed field",
            "a farmer repairing a wooden fence with a hammer"
        ],
        "trap": "T9",
        "turns": [
            ("manager_m", "午前中は 畑を トラクターで 耕して くれますか。"),
            ("young_m", "はい、わかりました。午後も 続けますか。"),
            ("manager_m", "いいえ、午後は 倉庫で りんごを 箱に 詰める 仕事に 変わります。"),
            ("young_m", "承知しました。")
        ],
        "qs": [(
            "Listen to the conversation at a farm.",
            "男の人は 午後 何を しますか。",
            ["りんごを 箱に 詰める", "トラクターで 畑を 耕す", "さくを 直す"],
            "hard",
            "সকালে ট্রাক্টর চালাবে, কিন্তু বিকেলে গুদামে আপেল বাক্সে ভরবে (りんごを箱に詰める)।"
        )]
    },
    {
        "id": "L2194",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("young_f", "店長、明日の パーティーの 予約は 何人ですか。"),
            ("manager_m", "最初は 十五人でしたが、さっき 二人 キャンセルが ありました。"),
            ("young_f", "じゃあ、十三人ですね。テーブルは 三つ 並べますか。"),
            ("manager_m", "いや、一人 増えるかも しれないと 言っていたので、念のため 十四人分の 席を 用意して ください。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "席は 何人分 用意しますか。",
            ["14人分", "13人分", "15人分"],
            "hard",
            "১৫ জন থেকে ২ জন বাতিল হয়ে ১৩ জন হয়েছে, তবে একজন বাড়তে পারে বলে ১৪ জনের (14人分) সিট প্রস্তুত করতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2195",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_m", "この 荷物、とても 重いですね。一人で 持つと 腰を 痛めますよ。"),
            ("young_m", "そうですね。二十キロぐらい ありますね。台車を 使って 運びましょうか。"),
            ("staff_m", "あ、エレベーターが 壊れていて 階段を 使わないと いけないから、台車は 使えませんよ。"),
            ("young_m", "えっ、そうなんですか。じゃあ、二人で 箱を 持ち上げて 運びますか。"),
            ("staff_m", "いえ、階段は せまいから 危ないです。箱を 開けて、中の 荷物を 半分ずつ 分けて 持ちましょう。")
        ],
        "qs": [(
            "Listen to two workers talking.",
            "二人は どうやって 荷物を 運びますか。",
            ["半分ずつ 分けて 持つ", "台車を 使って 運ぶ", "二人で 箱を 持ち上げる"],
            "hard",
            "লিফট নষ্ট থাকায় ট্রলি ব্যবহার করা যাবে না এবং সিঁড়ি সরু হওয়ায় একসাথে বাক্স তোলাও বিপজ্জনক; তাই ভেতরের জিনিস অর্ধেক করে ভাগ করে (半分ずつ分けて) নেবে।"
        )]
    },
    {
        "id": "L2196",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a restaurant waiter wiping a dining table with a white towel and spray bottle",
            "a restaurant waiter carrying dirty dishes to the kitchen",
            "a restaurant waiter writing down a customer's order on a notepad"
        ],
        "trap": "off_topic",
        "turns": [
            ("calm_f", "あ、三番の テーブルの お客さんが 帰りましたよ。"),
            ("young_f", "はい、今 お皿を 片付けました。"),
            ("calm_f", "ありがとう。じゃあ、次のお客さんが 来るから、すぐに テーブルを ふいて ください。今日は 本当に 忙しいですね。"),
            ("young_f", "そうですね。すぐ ふきます。")
        ],
        "qs": [(
            "Listen to two restaurant staff talking.",
            "女の人は これから 何を しますか。",
            ["テーブルを ふく", "お皿を 片付ける", "注文を 取る"],
            "easy",
            "থালাবাসন সরানো হয়ে গেছে, এখন সে টেবিল মুছবে (テーブルをふく)।"
        )]
    },
    {
        "id": "L2197",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "emergency_map",
        "trap": "T11",
        "turns": [
            ("manager_m", "今日は 地震の 避難訓練を します。"),
            ("young_m", "地震が 来たら、どこへ 逃げますか。"),
            ("manager_m", "エレベーターは 使わないで、非常階段を 下りてください。そして、建物の 外の 駐車場に 集まって ください。"),
            ("young_m", "わかりました。駐車場ですね。")
        ],
        "qs": [(
            "Listen to the fire and earthquake drill explanation.",
            "地震の 時、どこに 集まりますか。",
            ["外の 駐車場", "建物の 玄関", "非常階段の 前"],
            "medium",
            "ভূমিকম্পের সময় জরুরি সিঁড়ি দিয়ে নেমে ভবনের বাইরের পার্কিং লটে (外の駐車場) জড়ো হতে হবে।"
        )]
    },
    {
        "id": "L2198",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_f", "はい、高橋です。"),
            ("manager_m", "あ、高橋さん、店長の 山本です。今 大丈夫ですか。"),
            ("young_f", "はい、大丈夫です。どうしましたか。"),
            ("manager_m", "実は、明日の 夕方 五時から 入っていた 木村さんが、風邪を ひいて しまって……。かわりに 五時から 九時まで お願い できませんか。"),
            ("young_f", "明日の 夕方ですね。ええ、予定が ないので 大丈夫ですよ。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "女の人は 明日 何時から 働きますか。",
            ["夕方 5時から", "朝 9時から", "夕方 6時から"],
            "hard",
            "অসুস্থ সহকর্মীর বদলে সে কাল বিকেল ৫টা থেকে রাত ৯টা পর্যন্ত কাজ করবে।"
        )]
    },
    {
        "id": "L2199",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("staff_m", "この 部品は 全部で 何個 ありますか。"),
            ("young_f", "一箱に 二十個 入っています。箱が 五つ あるので、百個ですね。"),
            ("staff_m", "あ、でも 一つの 箱は 半分しか 入っていませんよ。"),
            ("young_f", "えっ、本当ですか。じゃあ、九十個ですね。")
        ],
        "qs": [(
            "Listen to two factory workers checking parts.",
            "部品は 全部で 何個 ありますか。",
            ["90個", "100個", "80個"],
            "medium",
            "৪টি বাক্সে ২০টি করে ৮০টি + ১টি বাক্সে অর্ধেক অর্থাৎ ১০টি = মোট ৯০টি (90個)।"
        )]
    },
    {
        "id": "L2200",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a caregiver helping an elderly man put on a warm jacket before going outside",
            "a caregiver checking an elderly woman's blood pressure with a cuff",
            "a caregiver reading a newspaper aloud to an elderly resident"
        ],
        "trap": "T1",
        "turns": [
            ("calm_f", "鈴木さん、今日は 天気が いいから、お庭を 散歩しましょうか。"),
            ("young_m", "はい。鈴木さんは もう 血圧も 測りましたし、大丈夫ですよ。"),
            ("calm_f", "ありがとう。外は 少し 風が 冷たいから、上着を 着せてあげて ください。"),
            ("young_m", "はい、今 持ってきます。")
        ],
        "qs": [(
            "Listen to two caregivers talking.",
            "男の人は これから 何を しますか。",
            ["鈴木さんに 上着を 着せる", "鈴木さんの 血圧を 測る", "新聞を 読む"],
            "medium",
            "রক্তচাপ মাপা হয়ে গেছে, বাইরে বাতাস ঠান্ডা থাকায় এখন সে সুজুকি-সানকে জ্যাকেট (上着) পরিয়ে দেবে।"
        )]
    },
    {
        "id": "L2201",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T7",
        "turns": [
            ("young_m", "店長、すみません。お皿を 一枚 割ってしまいました。"),
            ("manager_m", "えっ、けがは ありませんか。"),
            ("young_m", "はい、大丈夫です。すぐ 手で 拾って 片付けます。"),
            ("manager_m", "あ、危ないから 手で 触らないで！掃除機は 今 壊れているから、ほうきと ちりとりを 使ってね。")
        ],
        "qs": [(
            "Listen to the conversation in a restaurant kitchen.",
            "男の人は どうやって 割れた お皿を 片付けますか。",
            ["ほうきと ちりとりを 使う", "手で 拾う", "掃除機を 使う"],
            "medium",
            "হাত দিয়ে না ধরে এবং ভ্যাকুয়াম ক্লিনার নষ্ট থাকায় ঝাড়ু ও বেলচা (ほうきとちりとり) ব্যবহার করে পরিষ্কার করতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2202",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_f", "明日の 朝の 仕事、確認しますね。"),
            ("young_m", "はい。いつもどおり 八時に 来れば いいですか。"),
            ("staff_f", "明日は 大型トラックが 来るので、七時半に お願いします。でも、明後日は 八時で いいですよ。"),
            ("young_m", "わかりました。明日は 七時半、明後日は 八時ですね。")
        ],
        "qs": [(
            "Listen to two coworkers confirming the schedule.",
            "男の人は 明日 何時に 来ますか。",
            ["7時30分", "8時", "8時30分"],
            "hard",
            "কাল বড় ট্রাক আসবে তাই সকাল ৭টা ৩০-এ (7時30分) আসতে হবে, পরশু ৮টায়।"
        )]
    },
    {
        "id": "L2203",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a worker wearing a face mask and blue hairnet packing fresh fish on ice",
            "a worker wearing a yellow raincoat hosing down a factory floor",
            "a worker wearing a white coat checking temperatures on a clipboard"
        ],
        "trap": "T4",
        "turns": [
            ("manager_m", "午後からの 仕事ですが、魚の 氷詰めの チームに 入ってください。"),
            ("young_f", "わかりました。冷蔵庫の 近くですね。"),
            ("manager_m", "ええ、寒いので 上着を 着て、マスクと 帽子も 忘れないで ください。床の 水洗いは 別の 人が やります。")
        ],
        "qs": [(
            "Listen to the manager and a worker at a seafood factory.",
            "女の人は 午後 何を しますか。",
            ["魚を 氷に 詰める", "床を 水で 洗う", "温度を チェックする"],
            "medium",
            "বিকেলে মেঝে ধোয়ার কাজ অন্যজন করবে, নারী কর্মী বরফ দিয়ে মাছ প্যাক করার (魚の氷詰め) কাজ করবে।"
        )]
    },
    {
        "id": "L2204",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T5",
        "turns": [
            ("young_m", "お疲れ様です。この 書類は どこに 出しますか。"),
            ("calm_f", "あ、それは 部長の デスクに 置いておいて ください。"),
            ("young_m", "部長は 今 いらっしゃいますか。"),
            ("calm_f", "いいえ、三時まで 会議です。戻られたら 私が 渡しておきますから、机の 上で 大丈夫ですよ。")
        ],
        "qs": [(
            "Listen to the conversation in an office.",
            "男の人は 書類を どうしますか。",
            ["部長の 机の 上に 置く", "部長に 直接 渡す", "女の人に 預ける"],
            "medium",
            "বিভাগীয় প্রধান মিটিংয়ে থাকায় কাগজটি তার ডেস্কে (部長の机の上) রেখে দিতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2205",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "farm_task_board",
        "trap": "elimination",
        "turns": [
            ("manager_m", "今日の 午後、雨が 降る 予報ですね。"),
            ("young_f", "じゃあ、外の 畑の 草取りは できませんね。"),
            ("manager_m", "そうですね。草取りと 肥料まきは 明日に しましょう。今日は 倉庫の 中で じゃがいもの 仕分けを します。"),
            ("young_f", "はい、大きい ものと 小さい ものに 分けますね。")
        ],
        "qs": [(
            "Listen to the conversation at a farm.",
            "今日の 午後、何を しますか。",
            ["じゃがいもの 仕分け", "外の 草取り", "肥料まき"],
            "hard",
            "বৃষ্টির পূর্বাভাস থাকায় আগাছা পরিষ্কার ও সার দেওয়া কাল হবে, আজ গুদামের ভেতরে আলু বাছাই (じゃがいもの仕分け) করবে।"
        )]
    },
    {
        "id": "L2206",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("young_m", "はい、高橋運送です。"),
            ("staff_f", "あ、高橋さん、お疲れ様です。事務所の 田中です。"),
            ("young_m", "お疲れ様です。今、A工場に 着いた ところです。今日は 道が 空いていて 楽でした。"),
            ("staff_f", "よかったです。あの、A工場で 荷物を 降ろしたら、会社に 戻らないで 直接 B駅前の お店へ 行って ください。追加の 荷物が あります。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "男の人は A工場の 後、どこへ 行きますか。",
            ["B駅前の お店", "会社", "C工場"],
            "medium",
            "A কারখানায় মাল নামানোর পর অফিসে না ফিরে সরাসরি B স্টেশনের সামনের দোকানে (B駅前のお店) যেতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2207",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_f", "すみません、休憩室で たばこを 吸っても いいですか。"),
            ("staff_m", "あ、休憩室は 禁煙ですよ。"),
            ("young_f", "そうですか。では、どこで 吸えますか。"),
            ("staff_m", "外に 出て、駐車場の 奥に 喫煙所が あります。そこで お願いします。")
        ],
        "qs": [(
            "Listen to two coworkers talking.",
            "たばこは どこで 吸うことが できますか。",
            ["駐車場の 奥", "休憩室", "工場の 入口"],
            "easy",
            "বিশ্রাম কক্ষে ধূমপান নিষেধ; বাইরে পার্কিং লটের পেছনে (駐車場の奥) স্মোকিং এরিয়া আছে।"
        )]
    },
    {
        "id": "L2208",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a restaurant cook putting a plate of hot ramen onto a serving counter",
            "a restaurant cook washing large cooking pots in a deep sink",
            "a restaurant cook checking rice inside a large commercial rice cooker"
        ],
        "trap": "multi",
        "turns": [
            ("manager_m", "ご飯は もう たきましたか。"),
            ("young_m", "はい、ご飯は さっき たきました。今、お皿を 洗っている ところです。"),
            ("manager_m", "ありがとう。あ、五番テーブルの ラーメン、できましたよ。早く 持って行って ください。"),
            ("young_m", "あ、すみません。手を ふいて すぐ 運びます。")
        ],
        "qs": [(
            "Listen to the conversation in a ramen shop.",
            "男の人は これから 何を しますか。",
            ["ラーメンを 運ぶ", "お皿を 洗う", "ご飯を たく"],
            "medium",
            "ভাত আগেই রান্না হয়ে গেছে এবং এখন থালা ধুচ্ছিল, তবে ৫ নম্বর টেবিলের রামেন তৈরি হওয়ায় হাত মুছে এখনই রামেন পরিবেশন (ラーメンを運ぶ) করবে।"
        )]
    },
    {
        "id": "L2209",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("calm_f", "今日から 新しい ヘルパーさんが 来ますよ。"),
            ("young_f", "そうですか。何時から ですか。"),
            ("calm_f", "九時に 来る 予定でしたが、オリエンテーションが 十時からに なったので、十時に 来ます。"),
            ("young_f", "わかりました。じゃあ、九時半の お茶の 準備は いつもの メンバーで やりますね。"),
            ("calm_f", "ええ、お願いします。")
        ],
        "qs": [
            (
                "Listen to two caregivers talking.",
                "新しい 人は 今日 何時に 来ますか。",
                ["10時", "9時", "9時半"],
                "medium",
                "আগে ৯টায় আসার কথা ছিল, তবে ওরিয়েন্টেশন ১০টায় হওয়ায় নতুন কর্মী ১০টায় (10時) আসবে।"
            ),
            (
                "Listen to two caregivers talking.",
                "9時半の お茶の 準備は だれが しますか。",
                ["いつもの メンバー", "新しい 人", "女の 人 一人"],
                "hard",
                "নতুন কর্মী ১০টায় আসবে, তাই ৯টা ৩০-এর চায়ের আয়োজন নিয়মিত সদস্যরা (いつものメンバー) করবে।"
            )
        ]
    },
    {
        "id": "L2210",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T6",
        "turns": [
            ("young_m", "アルバイトの お給料は 毎月 いつ もらえますか。"),
            ("manager_m", "毎月 二十五日ですよ。銀行に 振り込みます。"),
            ("young_m", "あ、二十五日が 日曜日の 時は どうなりますか。"),
            ("manager_m", "その 場合は、前の 金曜日、つまり 二十三日に 振り込みます。")
        ],
        "qs": [(
            "Listen to the manager explaining payday.",
            "25日が 日曜日の 時、お給料は いつ もらえますか。",
            ["23日の 金曜日", "25日の 日曜日", "26日の 月曜日"],
            "hard",
            "২৫ তারিখ রবিবার হলে আগের শুক্রবার অর্থাৎ ২৩ তারিখে (23日の金曜日) বেতন ব্যাংকে পাঠানো হয়।"
        )]
    },
    {
        "id": "L2211",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a factory worker scanning a barcode on a shipping box with a handheld scanner",
            "a factory worker driving a yellow forklift inside a warehouse",
            "a factory worker sticking white shipping labels onto brown boxes"
        ],
        "trap": "T1",
        "turns": [
            ("staff_f", "グエンさん、ラベルは もう 全部 はりましたか。"),
            ("young_m", "はい、五十箱 全部 はり終わりました。"),
            ("staff_f", "早いですね。では、次は この バーコードを スキャナーで 読んで ください。"),
            ("young_m", "わかりました。ピッと 音が するまで 読みますね。")
        ],
        "qs": [(
            "Listen to the conversation in a logistics warehouse.",
            "男の人は これから 何を しますか。",
            ["バーコードを スキャンする", "箱に ラベルを はる", "フォークリフトを 運転する"],
            "easy",
            "লেবেল লাগানো শেষ, এখন স্ক্যানার দিয়ে বারকোড স্ক্যান (バーコードをスキャンする) করবে।"
        )]
    },
    {
        "id": "L2212",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、今日の 残業は 何時間ぐらい ありますか。"),
            ("manager_m", "今日は 注文が 多いから、七時まで 二時間ぐらい かな。"),
            ("young_f", "あ、すみません。今日は 六時に 歯医者の 予約が あるんです。定時の 五時で 帰っても いいですか。"),
            ("manager_m", "そうか、病院なら 仕方ないね。でも、次の 人が 来るのが 五時半だから、五時半まで 少しだけ 手伝って くれる？六時の 歯医者には 間に合うよね。"),
            ("young_f", "はい、駅前の 歯医者なので 五時半に 出れば 間に合います。わかりました。")
        ],
        "qs": [(
            "Listen to the conversation at work.",
            "女の人は 今日 何時に 帰りますか。",
            ["5時30分", "5時", "6時"],
            "hard",
            "সে নির্ধারিত সময় ৫টায় যেতে চেয়েছিল, কিন্তু পরের কর্মী ৫টা ৩০-এ আসায় এবং ৬টার ডেন্টিস্টের অ্যাপয়েন্টমেন্টের আগে পৌঁছানো সম্ভব হওয়ায় সে ৫টা ৩০-এ (5時30分) যাবে।"
        )]
    },
    {
        "id": "L2213",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "care_schedule_card",
        "trap": "T8",
        "turns": [
            ("calm_f", "山本さんの お風呂の 曜日が 変わりましたよ。"),
            ("young_m", "えっ、今までは 火曜日と 金曜日でしたよね。"),
            ("calm_f", "ええ。でも、火曜日は リハビリが 入ったので、月曜日と 木曜日に なりました。"),
            ("young_m", "月曜日と 木曜日ですね。メモして おきます。")
        ],
        "qs": [(
            "Listen to two caregivers talking about a resident's bath schedule.",
            "山本さんの お風呂は これから 何曜日と 何曜日ですか。",
            ["月曜日と 木曜日", "火曜日と 金曜日", "月曜日と 金曜日"],
            "hard",
            "মঙ্গলবার রিহ্যাব থাকায় গোসলের দিন বদলে সোমবার ও বৃহস্পতিবার (月曜日と木曜日) হয়েছে।"
        )]
    },
    {
        "id": "L2214",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("manager_m", "はい、佐藤農園です。"),
            ("young_m", "社長、お疲れ様です。リンです。今、東の 畑に いるんですが、水やりの ホースが 破れて しまいました。"),
            ("manager_m", "えっ、水が 出ているの？"),
            ("young_m", "はい、水道の 元栓は すぐ 止めました。事務所へ 行って 鍵を 借りて、倉庫から 新しい ホースを 持ってきても いいですか。"),
            ("manager_m", "ありがとう。でも、倉庫は もう 開いているから、事務所には 行かなくて いいですよ。直接 倉庫の 右の 棚から 持ってきて ください。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "男の人は 電話の 後、まず どこへ 行きますか。",
            ["倉庫", "事務所", "東の 畑"],
            "medium",
            "গুদাম খোলাই আছে তাই অফিসে না গিয়ে সরাসরি গুদামে (倉庫) গিয়ে নতুন হোসপাইপ আনবে।"
        )]
    },
    {
        "id": "L2215",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("staff_f", "田中さん、お客様に 出す お茶は 熱い ほうじ茶に しましょう。"),
            ("young_m", "はい。あ、お湯が もう 沸いていますよ。"),
            ("staff_f", "ありがとう。でも、八番の お客様は 子どもなので、冷たい お水に してください。"),
            ("young_m", "わかりました。お水を 持っていきます。")
        ],
        "qs": [(
            "Listen to two restaurant workers.",
            "8番の お客様に 何を 出しますか。",
            ["冷たい お水", "熱い ほうじ茶", "冷たい ほうじ茶"],
            "medium",
            "৮ নম্বর টেবিলের অতিথি শিশু হওয়ায় গরম চায়ের বদলে ঠান্ডা পানি (冷たいお水) দিতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2216",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a construction worker wearing a safety harness and helmet checking metal scaffolding",
            "a worker painting a white line on an asphalt road with a roller",
            "a worker operating a small yellow excavator at a construction site"
        ],
        "trap": "T9",
        "turns": [
            ("manager_m", "今日は 高い 所での 作業が あります。"),
            ("young_m", "はい、ヘルメットは かぶりました。"),
            ("manager_m", "ヘルメットだけじゃ だめですよ。必ず 安全帯を つけて ください。落ちたら 大変ですから。"),
            ("young_m", "はい、すぐ つけます。")
        ],
        "qs": [(
            "Listen to the safety instruction at a construction site.",
            "高い 所で 働く 時、ヘルメットの ほかに 何を つけますか。",
            ["安全帯", "めがね", "長ぐつ"],
            "medium",
            "উঁচু জায়গায় কাজ করার সময় হেলমেট ছাড়াও সেফটি হারনেস/বেল্ট (安全帯) পরা বাধ্যতামূলক।"
        )]
    },
    {
        "id": "L2217",
        "sfx": "none",
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("young_f", "すみません、制服の サイズが 少し 大きいんですが、交換できますか。"),
            ("staff_m", "あ、今 Mサイズを 着ていますよね。Sサイズに しますか。"),
            ("young_f", "はい、Sサイズに お願いします。昨日 洗濯したら、少し 縮むかと 思ったんですが、変わりませんでした。"),
            ("staff_m", "わかりました。では、休憩時間に 事務所へ 来てください。")
        ],
        "qs": [(
            "Listen to the conversation at a workplace.",
            "女の人は いつ 制服を 交換しますか。",
            ["休憩時間", "仕事が 終わった 後", "明日の 朝"],
            "medium",
            "বিরতির সময় (休憩時間) অফিসে গিয়ে S সাইজের ইউনিফর্ম বদলে নেবে।"
        )]
    },
    {
        "id": "L2218",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("manager_m", "明日の 朝礼は 八時四十五分から 始めます。"),
            ("young_m", "えっ、いつもは 九時ですよね。十五分 早いんですね。"),
            ("manager_m", "はい、明日は 新しい 機械の 説明が ありますから。十分前には 更衣室で 着替えて、作業場に 集まって ください。"),
            ("young_m", "八時三十五分ですね。わかりました。")
        ],
        "qs": [
            (
                "Listen to the manager talking to a worker.",
                "明日の 朝礼は 何時からですか。",
                ["8時45分", "8時35分", "9時"],
                "medium",
                "কাল সকালের মিটিং (朝礼) ৮টা ৪৫-এ শুরু হবে।"
            ),
            (
                "Listen to the manager talking to a worker.",
                "男の人は 何時までに 作業場に 集まりますか。",
                ["8時35分", "8時45分", "8時50分"],
                "hard",
                "মিটিংয়ের ১০ মিনিট আগে অর্থাৎ ৮টা ৩৫-এর মধ্যে (8時35分) কাজের জায়গায় জড়ো হতে হবে।"
            )
        ]
    },
    {
        "id": "L2219",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a supermarket staff member sticking yellow 30% discount stickers on bento boxes",
            "a supermarket staff member arranging fresh green cabbage on a display shelf",
            "a supermarket staff member scanning groceries at a cash register"
        ],
        "trap": "T2",
        "turns": [
            ("manager_m", "もう 夕方 六時ですね。お肉の お弁当に 半額シールを はってください。"),
            ("young_f", "はい、半額ですね。お魚の お弁当も 一緒に はりますか。"),
            ("manager_m", "お魚は まだ 三割引に して ください。半額は 七時からです。"),
            ("young_f", "わかりました。お肉は 半額、お魚は 三割引ですね。")
        ],
        "qs": [(
            "Listen to the conversation at a supermarket.",
            "6時に お魚の お弁当に どの シールを はりますか。",
            ["三割引の シール", "半額の シール", "何も はらない"],
            "medium",
            "৬টায় মাংসের বেন্তোতে অর্ধেক দামের স্টিকার, আর মাছের বেন্তোতে ৩০% ছাড়ের (三割引) স্টিকার লাগাতে হবে।"
        )]
    },
    {
        "id": "L2220",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "locker_rules_card",
        "trap": "T10",
        "turns": [
            ("staff_f", "ロッカーの 使い方を 説明します。"),
            ("young_m", "はい。荷物は 全部 この中に 入れますか。"),
            ("staff_f", "そうです。仕事中は かぎを 閉めて、かぎは ポケットに 入れておいて ください。"),
            ("young_m", "食べ物を 入れても いいですか。"),
            ("staff_f", "いいえ、飲み物は いいですが、食べ物は 虫が 来るので 入れないで ください。")
        ],
        "qs": [(
            "Listen to the explanation about workplace lockers.",
            "ロッカーの中に 入れても いい ものは 何ですか。",
            ["飲み物", "食べ物", "ロッカーの かぎ"],
            "hard",
            "খাবার রাখলে পোকা আসতে পারে তাই খাবার নিষেধ, তবে পানীয় (飲み物) রাখা যাবে।"
        )]
    },
    {
        "id": "L2221",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("manager_m", "はい、山田工場です。"),
            ("young_f", "あ、工場長、おはようございます。タンです。すみません、今日 休ませて いただけませんか。"),
            ("manager_m", "どうしましたか。先週みたいに お母さんの 具合が 悪いんですか。"),
            ("young_f", "いいえ、母は 元気です。それに 私も 熱は ないんですが、子どもが 急に 熱を 出してしまって……。これから 病院へ 連れて行きます。"),
            ("manager_m", "そうですか。わかりました。お子さんを 大事に してくださいね。明日は 来られそうですか。"),
            ("young_f", "はい、明日は 主人が 休むので、私は 出勤できます。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "女の人は どうして 今日 休みますか。",
            ["子どもが 熱を 出したから", "自分が 熱を 出したから", "母の 具合が 悪いから"],
            "hard",
            "তার মা ও সে নিজে সুস্থ, কিন্তু তার সন্তানের হঠাৎ জ্বর আসায় (子どもが熱を出したから) আজ ছুটি নিয়ে হাসপাতালে নিয়ে যাচ্ছে।"
        )]
    },
    {
        "id": "L2222",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_m", "すみません、この ゴミは 燃える ゴミですか。"),
            ("staff_f", "あ、それは プラスチックの 袋ですね。燃えない ゴミの 箱に 入れてください。"),
            ("young_m", "緑色の 箱ですか。"),
            ("staff_f", "いいえ、緑は かんと びんです。プラスチックは 青い 箱ですよ。")
        ],
        "qs": [(
            "Listen to two coworkers sorting trash.",
            "プラスチックの 袋は どの 箱に 入れますか。",
            ["青い 箱", "緑色の 箱", "燃える ゴミの 箱"],
            "hard",
            "সবুজ বাক্সে ক্যান ও বোতল, আর প্লাস্টিকের ব্যাগ নীল বাক্সে (青い箱) ফেলতে হবে।"
        )]
    },
    {
        "id": "L2223",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a farmer packing fresh green cucumbers into a cardboard box",
            "a farmer weighing tomatoes on a digital scale",
            "a farmer washing dirty carrots in a tub of water"
        ],
        "trap": "none",
        "turns": [
            ("calm_f", "きゅうりの 収穫が 終わりましたね。"),
            ("young_f", "はい。これから 洗いますか。"),
            ("calm_f", "いえ、きゅうりは 水で 洗うと 傷みやすいので、きれいな タオルで ふいてから 箱に 詰めて ください。")
        ],
        "qs": [(
            "Listen to the conversation at a farm.",
            "きゅうりは どうやって 箱に 詰めますか。",
            ["タオルで ふいてから 詰める", "水で 洗ってから 詰める", "そのまま すぐ 詰める"],
            "medium",
            "শসা পানিতে ধুলে নষ্ট হয়ে যেতে পারে, তাই পরিষ্কার তোয়ালে দিয়ে মুছে (タオルでふいてから) বাক্সে ভরতে হবে।"
        )]
    },
    {
        "id": "L2224",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("manager_m", "来週から 時給が 五十円 上がりますよ。今は 千五十円ですね。"),
            ("young_m", "えっ、本当ですか。ありがとうございます！じゃあ、千百円に なりますね。"),
            ("manager_m", "あ、ごめんなさい。五十円 上がるのは 土曜日と 日曜日だけです。平日は これまでと 同じですよ。")
        ],
        "qs": [(
            "Listen to the manager and a part-time worker.",
            "来週から 平日の 時給は いくらに なりますか。",
            ["1050円", "1100円", "1150円"],
            "medium",
            "সপ্তাহের ছুটির দিনে (শনি ও রবি) ৫০ ইয়েন বাড়বে, কিন্তু সাধারণ কর্মদিবসে (平日) আগের মতোই ১০৫০ ইয়েন (1050円) থাকবে।"
        )]
    },
    {
        "id": "L2225",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("calm_f", "お食事の 後、利用者さんの 歯みがきを お願いします。"),
            ("young_f", "はい。伊藤さんから 始めますね。"),
            ("calm_f", "あ、伊藤さんは これから リハビリの 先生が 来ますから、先に 田中さんの お手伝いを して ください。"),
            ("young_f", "わかりました。田中さんからですね。")
        ],
        "qs": [(
            "Listen to two caregivers talking.",
            "女の人は まず だれの 歯みがきを 手伝いますか。",
            ["田中さん", "伊藤さん", "リハビリの 先生"],
            "medium",
            "ইতো-সানের কাছে রিহ্যাব শিক্ষক আসবেন, তাই আগে তানাকা-সানের (田中さん) দাঁত মাজতে সাহায্য করবে।"
        )]
    },
    {
        "id": "L2226",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a factory worker wearing a white cap checking plastic bottles on a conveyor belt",
            "a factory worker sweeping up broken glass on the floor",
            "a factory worker sealing cardboard boxes with a tape dispenser"
        ],
        "trap": "T3",
        "turns": [
            ("manager_m", "ラインの チェックを お願いします。"),
            ("young_m", "はい。ペットボトルの ラベルが 曲がっていないか 見れば いいですか。"),
            ("manager_m", "ええ、それと キャップが ちゃんと 閉まっているかも 見て ください。箱詰めは 後ろの 人に 任せて ください。")
        ],
        "qs": [(
            "Listen to the manager and a worker at a drink factory.",
            "男の人は 何を チェックしますか。",
            ["ラベルと キャップ", "箱詰めと テープ", "床の ごみ"],
            "easy",
            "প্লাস্টিকের বোতলের লেবেল বাঁকা কি না এবং ক্যাপ ঠিকমতো লাগানো আছে কি না (ラベルとキャップ) তা চেক করবে।"
        )]
    },
    {
        "id": "L2227",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("calm_f", "はい、みどりレストランです。"),
            ("young_m", "あ、アルバイトの パクです。明日、金曜日の シフトですが、午後 一時からに なっていますよね。"),
            ("calm_f", "ちょっと 待ってね。シフト表を 見ます。……あ、パクさんは 午前 十時から 二時までですよ。"),
            ("young_m", "えっ、十時からですか。一時からだと思っていました。わかりました、十時に 行きます。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "男の人は 明日 何時から 何時まで 働きますか。",
            ["10時から 2時まで", "1時から 5時まで", "10時から 1時まで"],
            "hard",
            "সে দুপুর ১টা থেকে ভেবেছিল, কিন্তু শিফট চার্টে সকাল ১০টা থেকে ২টা পর্যন্ত (10時から2時まで) লেখা আছে।"
        )]
    },
    {
        "id": "L2228",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T10",
        "turns": [
            ("staff_m", "冷蔵庫の 温度を 測りましたか。"),
            ("young_f", "はい、今朝 九時に 測りました。五度でしたよ。"),
            ("staff_m", "そうですか。三度から 六度の 間なら 大丈夫ですね。午後 三時にも 測る 予定でしたが、今日は 私が やっておきますから、あなたは 四時に 冷蔵庫の 掃除を お願いします。"),
            ("young_f", "あ、はい、わかりました。四時に 掃除しますね。")
        ],
        "qs": [(
            "Listen to the conversation in a restaurant kitchen.",
            "女の人は 午後 何を しますか。",
            ["冷蔵庫を 掃除する", "3時に 冷蔵庫の 温度を 測る", "新しい 冷蔵庫を 買う"],
            "medium",
            "বিকাল ৩টায় তাপমাত্রা মাপার কাজ পুরুষ কর্মী করবে, আর নারী কর্মী ৪টায় ফ্রিজ পরিষ্কার (冷蔵庫を掃除する) করবে।"
        )]
    },
    {
        "id": "L2229",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "delivery_slip",
        "trap": "T4",
        "turns": [
            ("young_m", "すみません、この 荷物の 送り先が わかりません。"),
            ("staff_f", "どれですか。あ、これですね。品物は りんごジュース 十本。"),
            ("young_m", "はい。Aホテルに 届けますか。"),
            ("staff_f", "いいえ、Aホテルは 先週の 伝票です。今日は B病院の 売店に 届けてください。")
        ],
        "qs": [(
            "Listen to two delivery workers talking.",
            "男の人は 荷物を どこに 届けますか。",
            ["B病院の 売店", "Aホテル", "Cスーパー"],
            "medium",
            "A হোটেল গত সপ্তাহের স্লিপ ছিল; আজ B হাসপাতালের দোকানে (B病院の売店) ডেলিভারি দিতে হবে।"
        )]
    },
    {
        "id": "L2230",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a caregiver wearing blue disposable gloves changing clean bedsheets in a care home",
            "a caregiver pushing an empty meal cart down a corridor",
            "a caregiver wiping a dining table with disinfectant spray"
        ],
        "trap": "T2",
        "turns": [
            ("calm_f", "今日は シーツ交換の 日ですね。"),
            ("young_f", "はい。二階の 部屋の シーツを 全部 替えますか。"),
            ("calm_f", "ええ。でも、二〇三号室の 佐藤さんは 今 お昼寝中なので、起きてからに しましょう。ほかの 部屋から お願いします。")
        ],
        "qs": [
            (
                "Listen to two caregivers talking.",
                "女の人は これから 何を しますか。",
                ["2階の 部屋の シーツを 替える", "佐藤さんを 起こす", "食堂の テーブルを ふく"],
                "easy",
                "২য় তলার রুমগুলোর বিছানার চাদর বদলাবে (シーツを替える)।"
            ),
            (
                "Listen to two caregivers talking.",
                "203号室の シーツは いつ 替えますか。",
                ["佐藤さんが 起きてから", "今すぐ", "明日"],
                "medium",
                "২০৩ নম্বর রুমে সাতো-সান ঘুমাচ্ছেন, তাই তিনি ঘুম থেকে ওঠার পর (起きてから) চাদর বদলাবে।"
            )
        ]
    },
    {
        "id": "L2231",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T5",
        "turns": [
            ("young_m", "すみません、指を 少し 切ってしまいました。"),
            ("manager_m", "えっ、大丈夫？すぐ 水道で 洗って、事務所の 救急箱から ばんそうこうを 貼ってください。"),
            ("young_m", "はい。それから、食べ物を 触る時は 青い 手袋を しますね。"),
            ("manager_m", "そうだね。血が 食べ物に ついたら 大変だから、必ず 手袋を してね。")
        ],
        "qs": [(
            "Listen to the conversation in a food factory.",
            "男の人は ばんそうこうを 貼った 後、どうしますか。",
            ["青い 手袋を する", "仕事を 休む", "病院へ 行く"],
            "medium",
            "ব্যান্ডেজ লাগানোর পর খাবারে রক্ত না লাগার জন্য অবশ্যই নীল গ্লাভস (青い手袋) পরতে হবে।"
        )]
    },
    {
        "id": "L2232",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("staff_f", "来月の 連休、みんな 休みの 希望を 出してね。"),
            ("young_m", "私は 土曜日か 日曜日に 休みたいです。"),
            ("staff_f", "あ、土曜日と 日曜日は お客さんが 多いから、アルバイトの 人は 休めないんです。月曜日は どうですか。"),
            ("young_m", "そうですか。じゃあ、月曜日に お願いします。")
        ],
        "qs": [(
            "Listen to two coworkers talking about next month's holiday.",
            "男の人は 何曜日に 休みますか。",
            ["月曜日", "土曜日", "日曜日"],
            "hard",
            "শনি ও রবিবারে গ্রাহক বেশি থাকায় ছুটি নেওয়া যাবে না, তাই সোমবার (月曜日) ছুটি নেবে।"
        )]
    },
    {
        "id": "L2233",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a farmer spraying water onto rows of green cabbages with a hose",
            "a farmer picking ripe red tomatoes in a sunny greenhouse",
            "a farmer loading wooden crates of vegetables onto a small white truck"
        ],
        "trap": "none",
        "turns": [
            ("manager_m", "今日は 天気が よくて 畑が 乾いていますね。"),
            ("young_f", "はい。キャベツに 水を やりましょうか。"),
            ("manager_m", "お願いします。トマトは 昨日の 夜 水を やったから、今日は しなくて いいですよ。")
        ],
        "qs": [(
            "Listen to the conversation at a farm.",
            "女の人は これから 何に 水を やりますか。",
            ["キャベツ", "トマト", "きゅうり"],
            "easy",
            "টমেটোতে গতকাল রাতে পানি দেওয়া হয়েছে, আজ বাঁধাকপিতে (キャベツ) পানি দেবে।"
        )]
    },
    {
        "id": "L2234",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T6",
        "turns": [
            ("manager_m", "はい、田中製作所です。"),
            ("young_m", "あ、社長、お疲れ様です。リンです。今日の 残業の ことで お電話しました。"),
            ("manager_m", "はい、何ですか。"),
            ("young_m", "五時までの 予定でしたが、機械の 調子が 悪くて、部品が 二百個 しか できていません。あと 一時間 残業しても いいですか。"),
            ("manager_m", "わかりました。六時まで ですね。無理しないでね。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "男の人は 今日 何時まで 働きますか。",
            ["6時まで", "5時まで", "7時まで"],
            "hard",
            "৫টায় শেষ হওয়ার কথা ছিল, কিন্তু মেশিনের সমস্যার কারণে আরও ১ ঘণ্টা অর্থাৎ ৬টা পর্যন্ত (6時まで) ওভারটাইম করবে।"
        )]
    },
    {
        "id": "L2235",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T7",
        "turns": [
            ("staff_f", "レジの お金、合いましたか。"),
            ("young_f", "あれ、おかしいな。計算したら、千円 足りません。"),
            ("staff_f", "えっ、本当ですか。さっき ごみ箱の 中も 見たんですが、ありませんでしたよ。"),
            ("young_f", "もう一度 レジの 中を 数えて みましょうか。"),
            ("staff_f", "あ、ちょっと 待って。レシートの 下に 千円札が 一枚 落ちていますよ！"),
            ("young_f", "あ、よかった！これで ぴったり 合いました。")
        ],
        "qs": [(
            "Listen to two convenience store staff.",
            "千円札は どこに ありましたか。",
            ["レシートの 下", "レジの 中", "ごみ箱の 中"],
            "medium",
            "ডাস্টবিন ও ক্যাশ রেজিস্টারে নয়, রসিদের নিচে (レシートの下) ১০০০ ইয়েনের নোটটি পড়ে ছিল।"
        )]
    },
    {
        "id": "L2236",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a worker wearing earmuffs and safety glasses operating a metal cutting machine",
            "a worker wearing a white lab coat inspecting circuit boards with a magnifying glass",
            "a worker painting metal pipes with a brush"
        ],
        "trap": "T8",
        "turns": [
            ("manager_m", "この 工場の 三番の 部屋は 機械の 音が とても 大きいです。"),
            ("young_m", "はい、すごい 音ですね。"),
            ("manager_m", "耳を 守るために、入るときは 必ず 耳栓を してください。それから、細かい ゴミが 飛ぶので、安全めがねも 忘れないで ください。")
        ],
        "qs": [
            (
                "Listen to the safety explanation at a factory.",
                "どうして 耳栓を しますか。",
                ["機械の 音が 大きいから", "部屋が 寒いから", "ほこりが 飛ぶから"],
                "easy",
                "মেশিনের শব্দ অনেক বেশি (機械の音が大きいから) হওয়ায় কান বাঁচাতে ইয়ারপ্লাগ পরতে হয়।"
            ),
            (
                "Listen to the safety explanation at a factory.",
                "耳栓の ほかに 何を つけますか。",
                ["安全めがね", "ヘルメット", "マスク"],
                "medium",
                "ছোট ময়লা উড়ে আসে তাই ইয়ারপ্লাগ ছাড়াও সেফটি গগলস (安全めがね) পরতে হবে।"
            )
        ]
    },
    {
        "id": "L2237",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、今週の 金曜日に 休みを もらいたいんですが。"),
            ("manager_m", "金曜日 ですか。何か 用事が あるんですか。"),
            ("young_f", "はい、市役所で ビザの 手続きを しなければ なりません。"),
            ("manager_m", "そうですか。午前中だけで 終わりますか。午後は 少し 忙しいんですが。"),
            ("young_f", "はい、昼からは お店に 来られます。")
        ],
        "qs": [(
            "Listen to the conversation between a worker and her boss.",
            "女の人は 今週の 金曜日、どうしますか。",
            ["午後から 働く", "一日中 休む", "朝から 働く"],
            "hard",
            "সকালে সিটি হলে ভিসার কাজ সেরে দুপুর থেকে দোকানে কাজ করবে (午後から働く)।"
        )]
    },
    {
        "id": "L2238",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("calm_f", "お皿を 洗う 時、洗剤を 使いすぎないで くださいね。"),
            ("young_m", "はい。あ、お湯で 洗いますか、水で 洗いますか。"),
            ("calm_f", "油が たくさん ついている フライパンは お湯で 洗って ください。お皿も 今日は 油が 多いから お湯が いいですよ。コップは 洗剤を 少しだけ つけて、水で 洗って くださいね。"),
            ("young_m", "わかりました。コップは 洗剤なしで 水ですか。"),
            ("calm_f", "いいえ、少しだけ 洗剤を 使って ください。")
        ],
        "qs": [(
            "Listen to the conversation in a restaurant kitchen.",
            "コップは どうやって 洗いますか。",
            ["少し 洗剤を つけて 水で 洗う", "洗剤を つけないで 水で 洗う", "お湯で 洗う"],
            "hard",
            "ফ্রাইপ্যান ও প্লেট গরম পানিতে ধুতে হবে, আর গ্লাস বা কাপ অল্প সাবান দিয়ে ঠান্ডা পানিতে (少し洗剤をつけて水で洗う) ধুতে হবে।"
        )]
    },
    {
        "id": "L2239",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a caregiver helping an elderly woman walk slowly using a walker in a hallway",
            "a caregiver serving tea in ceramic cups to elderly residents",
            "a caregiver writing notes in a care logbook at a desk"
        ],
        "trap": "off_topic",
        "turns": [
            ("young_f", "山本さん、トイレへ 行きたいそうです。"),
            ("calm_f", "あ、ありがとうございます。一人で 歩くのは 危ないので、歩行器を 使って 一緒に 行って ください。"),
            ("young_f", "はい。昨日より 元気そうで よかったですね。")
        ],
        "qs": [(
            "Listen to two caregivers talking.",
            "女の人は 山本さんと どうやって トイレへ 行きますか。",
            ["歩行器を 使って 一緒に 行く", "車いすを 使って 行く", "山本さん 一人で 行かせる"],
            "medium",
            "একা হাঁটা বিপজ্জনক তাই ওয়াকার (歩行器) ব্যবহার করে একসাথে টয়লেটে যাবে।"
        )]
    },
    {
        "id": "L2240",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T9",
        "turns": [
            ("staff_m", "来週の 月曜日は 祝日ですが、工場は 休みですか。"),
            ("manager_m", "いいえ、注文が たくさん あるので、月曜日は 出勤です。"),
            ("staff_m", "えっ、そうなんですか。じゃあ、かわりに いつ 休みますか。"),
            ("manager_m", "来月の 一日に みんなで 休みましょう。")
        ],
        "qs": [(
            "Listen to the conversation at a factory.",
            "来週の 月曜日、工場は どうですか。",
            ["仕事が ある", "休みだ", "午前中だけ 仕事が ある"],
            "hard",
            "আগামী সোমবার সরকারি ছুটি হলেও অর্ডার বেশি থাকায় কারখানা খোলা থাকবে অর্থাৎ কাজ আছে (仕事がある)।"
        )]
    },
    {
        "id": "L2241",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_m", "あのう、農作業で 使う 長ぐつと 手袋は 自分で 買いますか。"),
            ("manager_m", "いいえ、長ぐつと 手袋は 会社が 用意しますから、買わなくて いいですよ。"),
            ("young_m", "わかりました。では、帽子と タオルは どうですか。"),
            ("manager_m", "タオルは 会社に たくさん ありますから 使って いいですよ。帽子だけ 自分のを 持ってきて ください。"),
            ("young_m", "はい、帽子だけですね。わかりました。")
        ],
        "qs": [(
            "Listen to the conversation at a farm.",
            "男の人が 自分で 用意する ものは 何ですか。",
            ["帽子だけ", "帽子と タオル", "長ぐつと 手袋"],
            "hard",
            "গামবুট, গ্লাভস ও তোয়ালে কোম্পানি থেকেই পাওয়া যাবে; শুধু নিজের টুপি (帽子だけ) নিয়ে আসতে হবে।"
        )]
    },
    {
        "id": "L2242",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a restaurant staff member checking a reservation book at the entrance counter",
            "a restaurant staff member carrying a birthday cake with candles",
            "a restaurant staff member arranging chopsticks and napkins on a table"
        ],
        "trap": "T2",
        "turns": [
            ("manager_m", "六時から 六名の 予約が 入っていますよ。"),
            ("young_f", "はい、奥の テーブルに お箸と ナプキンを 並べました。"),
            ("manager_m", "ありがとう。あと、お誕生日の お祝いですから、デザートの 準備を 忘れないでね。"),
            ("young_f", "はい、食後に 出せるように 準備して おきます。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "女の人は これから 何を しますか。",
            ["デザートの 準備を する", "お箸を 並べる", "予約帳を 確認する"],
            "medium",
            "চপস্টিক ও ন্যাপকিন সাজানো হয়ে গেছে, এখন জন্মদিনের জন্য ডেজার্ট প্রস্তুত (デザートの準備) করবে।"
        )]
    },
    {
        "id": "L2243",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T11",
        "turns": [
            ("staff_f", "はい、青空介護ホームです。"),
            ("young_m", "あ、お疲れ様です。早番の トムです。今、家の 前に いるんですが、自転車が パンクして しまいました。"),
            ("staff_f", "えっ、それは 困りましたね。歩いて 来られますか。"),
            ("young_m", "歩くと 三十分 かかります。バスを 使うと 十五分で 着くので、バスで 行きます。十分ぐらい 遅れます。"),
            ("staff_f", "わかりました。気をつけて 来てください。")
        ],
        "qs": [
            (
                "Listen to the phone call.",
                "男の人は 何で 会社へ 行きますか。",
                ["バス", "自転車", "歩き"],
                "easy",
                "সাইকেল পাংচার হওয়ায় বাসে (バス) করে কাজে যাবে।"
            ),
            (
                "Listen to the phone call.",
                "男の人は 何分ぐらい 遅れますか。",
                ["10分ぐらい", "15分ぐらい", "30分ぐらい"],
                "medium",
                "বাসে ১৫ মিনিট লাগবে এবং সে প্রায় ১০ মিনিট (10分ぐらい) দেরি করবে।"
            )
        ]
    },
    {
        "id": "L2244",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T10",
        "turns": [
            ("manager_m", "倉庫の 荷物を 整理しましょう。重い 箱は 一番 下の 棚に 置いて ください。"),
            ("young_f", "はい。じゃあ、この 飲み物の 箱は 重いから、一番 下ですね。"),
            ("manager_m", "あ、ちょっと 待って。それは 明日 すぐ 使うから、棚じゃなくて ドアの 横に 置いておいて ください。他の 重い 箱は 一番 下の 棚で いいですよ。"),
            ("young_f", "わかりました。飲み物だけは ドアの 横ですね。")
        ],
        "qs": [(
            "Listen to the conversation in a warehouse.",
            "飲み物の 箱は どこに 置きますか。",
            ["ドアの 横", "一番 下の 棚", "一番 上の 棚"],
            "medium",
            "অন্যান্য ভারী বাক্স নিচের তাকে রাখতে হবে, কিন্তু পানীয়র বাক্স কাল সকালেই লাগবে তাই দরজার পাশে (ドアの横) রাখতে হবে।"
        )]
    },
    {
        "id": "L2245",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("young_m", "明日の ミーティングは 何時からですか。"),
            ("calm_f", "十時からの 予定でしたが、部長が 午前中は 外出するので、午後に なりました。"),
            ("young_m", "一時ですか、二時ですか。"),
            ("calm_f", "一時半から 会議室Aで 始まります。")
        ],
        "qs": [(
            "Listen to two office workers talking.",
            "明日の ミーティングは 何時からですか。",
            ["1時30分", "10時", "2時"],
            "hard",
            "বিভাগীয় প্রধান সকালে বাইরে থাকবেন, তাই মিটিং দুপুর ১টা ৩০-এ (1時30分) শুরু হবে।"
        )]
    },
    {
        "id": "L2246",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a factory worker wearing a white uniform using an air shower before entering a cleanroom",
            "a factory worker drying hands with paper towels at a sink",
            "a factory worker putting on white rubber boots at an entrance"
        ],
        "trap": "T12",
        "turns": [
            ("staff_f", "作業場に 入る前に、エアーシャワーを 浴びて ください。"),
            ("young_m", "はい。ここで 三十秒 立てば いいですか。"),
            ("staff_f", "ええ、服の ほこりを 落とすためです。終わったら、緑の ランプが つきますから、それから ドアを 開けて ください。")
        ],
        "qs": [(
            "Listen to the instruction at a food factory.",
            "エアーシャワーが 終わった 後、どうしますか。",
            ["緑の ランプが ついてから ドアを 開ける", "すぐ ドアを 開ける", "手を 洗う"],
            "medium",
            "এয়ার শাওয়ার শেষ হলে সবুজ বাতি (緑のランプ) জ্বলবে, তারপর দরজা খুলতে হবে।"
        )]
    },
    {
        "id": "L2247",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "店長、すみません。トイレの 石けんが もう すぐ なくなります。"),
            ("manager_m", "あ、本当。倉庫に 新しいのが ありますから、持ってきて くれますか。あ、トイレットペーパーも 足りなくなりそうじゃない？"),
            ("young_f", "さっき 見てきました。トイレットペーパーは まだ 五つ ありましたよ。でも、手を ふく ペーパータオルが もう ありません。"),
            ("manager_m", "そうか。じゃあ、石けんと ペーパータオルを 二つずつ 持ってきて ください。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "女の人は 倉庫から 何を 持ってきますか。",
            ["石けんと ペーパータオル", "石けんと トイレットペーパー", "トイレットペーパーと ペーパータオル"],
            "hard",
            "টয়লেট পেপার এখনো ৫টি আছে, তাই গুদাম থেকে সাবান এবং পেপার টাওয়েল (石けんとペーパータオル) আনতে হবে।"
        )]
    },
    {
        "id": "L2248",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("calm_f", "夜勤の 引き継ぎを します。三階の 鈴木さんは よく 寝ていますか。"),
            ("young_m", "はい、九時ごろ 寝ました。でも、夜中の 二時に 一度 起きて お手洗いに 行きました。"),
            ("calm_f", "そうですか。熱や せきは ありませんでしたか。"),
            ("young_m", "いいえ、元気そうでした。朝ごはんも 全部 食べましたよ。")
        ],
        "qs": [
            (
                "Listen to the shift handover at a care facility.",
                "鈴木さんは 夜中に 何を しましたか。",
                ["お手洗いに 行った", "ずっと 寝ていた", "せきを していた"],
                "medium",
                "রাত ২টার সময় সুজুকি-সান একবার উঠে টয়লেটে গিয়েছিলেন (お手洗いに行った)।"
            ),
            (
                "Listen to the shift handover at a care facility.",
                "鈴木さんの 今の 様子は どうですか。",
                ["元気で 朝ごはんを 食べた", "熱が ある", "朝ごはんを 食べなかった"],
                "hard",
                "জ্বর বা কাশি ছিল না, তিনি সুস্থ আছেন এবং সকালের নাশতাও সবটুকু খেয়েছেন (元気で朝ごはんを食べた)।"
            )
        ]
    },
    {
        "id": "L2249",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "factory_notice",
        "trap": "T3",
        "turns": [
            ("manager_m", "来週から 工場の 休憩時間の ルールが 変わります。"),
            ("young_f", "どう 変わりますか。"),
            ("manager_m", "今までは 午前 十時と 午後 三時に 十分ずつ 休んでいましたが、これからは 午後 三時だけに 十五分 休みます。"),
            ("young_f", "午前の 休憩は なくなるんですね。わかりました。")
        ],
        "qs": [(
            "Listen to the announcement at a factory.",
            "来週から 休憩は いつ ありますか。",
            ["午後 3時に 15分", "午前 10時と 午後 3時", "午後 3時に 10分"],
            "medium",
            "সকালের বিরতি বাতিল হয়েছে, আগামী সপ্তাহ থেকে শুধু বিকাল ৩টায় ১৫ মিনিট (午後3時に15分) বিরতি থাকবে।"
        )]
    },
    {
        "id": "L2250",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_m", "すみません、今日の 農業の 仕事は 何時までですか。"),
            ("staff_m", "いつもは 五時までですが、今日は トラックが 四時半に 野菜を 取りに 来ます。"),
            ("young_m", "じゃあ、四時半までに 箱に 詰めないと いけませんね。"),
            ("staff_m", "あ、でも トラックが 来る 前に、箱に 名前を 書いたり 運んだり する 時間が いりますから、四時までには 詰め終わるように しましょう。"),
            ("young_m", "わかりました。四時ですね。急ぎます。")
        ],
        "qs": [(
            "Listen to two farm workers talking.",
            "二人は 何時までに 野菜を 箱に 詰めますか。",
            ["4時", "4時30分", "5時"],
            "hard",
            "ট্রাক ৪টা ৩০-এ আসবে, তবে তার আগে বাক্সে নাম লেখা ও বহনের সময় লাগবে বলে ৪টার মধ্যেই (4時) প্যাকিং শেষ করতে হবে।"
        )]
    },
    {
        "id": "L2251",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a restaurant kitchen worker placing clean plates into a commercial dishwasher rack",
            "a restaurant kitchen worker peeling potatoes with a peeler over a sink",
            "a restaurant kitchen worker mopping a wet tiled kitchen floor"
        ],
        "trap": "T2",
        "turns": [
            ("staff_f", "グエンさん、じゃがいもの 皮は もう むきましたか。"),
            ("young_m", "はい、バケツ いっぱいに なりました。"),
            ("staff_f", "ありがとう。じゃあ、次は 洗い場の お皿を 食洗機に 入れて くれますか。床は あとで 私が モップで ふきます。")
        ],
        "qs": [(
            "Listen to the conversation in a restaurant kitchen.",
            "男の人は これから 何を しますか。",
            ["お皿を 食洗機に 入れる", "じゃがいもの 皮を むく", "床を モップで ふく"],
            "easy",
            "আলুর খোসা ছাড়ানো হয়ে গেছে, এখন সে থালাবাসন ডিশওয়াশারে (食洗機) রাখবে।"
        )]
    },
    {
        "id": "L2252",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("young_f", "はい、高橋です。"),
            ("manager_m", "高橋さん、お疲れ様です。店長の 佐藤です。明日の シフトの ことで 電話しました。"),
            ("young_f", "はい、明日は 夕方 五時から 十時までですよね。"),
            ("manager_m", "ええ。でも、明日は 雨で お客さんが 少なそうなので、九時に お店を 閉めようと 思います。九時までで いいですよ。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "女の人は 明日 何時まで 働きますか。",
            ["9時まで", "10時まで", "5時まで"],
            "medium",
            "বৃষ্টির কারণে গ্রাহক কম থাকবে বলে দোকান রাত ৯টায় বন্ধ হবে, তাই কাল ৯টা পর্যন্ত (9時まで) কাজ করবে।"
        )]
    },
    {
        "id": "L2253",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("manager_m", "工場の 機械を 掃除する 時は、必ず 電源を 切って ください。"),
            ("young_m", "はい、スイッチを オフにしますね。"),
            ("manager_m", "それだけじゃ ありません。コンセントも 抜いて ください。だれかが 間違えて スイッチを 押したら 危ないですから。"),
            ("young_m", "なるほど、コンセントも 抜くんですね。")
        ],
        "qs": [
            (
                "Listen to the safety instruction at a factory.",
                "機械を 掃除する 時、何を しなければ なりませんか。",
                ["電源を 切って コンセントを 抜く", "電源だけ 切る", "機械を 動かしながら 掃除する"],
                "medium",
                "পরিষ্কার করার সময় শুধু সুইচ অফ করলেই হবে না, পাওয়ার প্লাগও (コンセント) খুলে রাখতে হবে।"
            ),
            (
                "Listen to the safety instruction at a factory.",
                "どうして コンセントを 抜きますか。",
                ["だれかが 間違えて スイッチを 押さないように", "電気代を 安くするため", "掃除が しやすいから"],
                "hard",
                "কেউ যেন ভুল করে সুইচ অন না করে (間違えてスイッチを押さないように) সেজন্য প্লাগ খুলে রাখতে হয়।"
            )
        ]
    },
    {
        "id": "L2254",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T5",
        "turns": [
            ("calm_f", "山田さん、おやつは もう みなさんに 配りましたか。"),
            ("young_f", "はい。みなさんに プリンと お茶を 出しました。"),
            ("calm_f", "あ、二階の 林さんにも プリンを 出しましたか。林さんは 甘いものが 苦手ですよ。"),
            ("young_f", "あっ、そうでしたか！まだ 食べていないと 思うので、すぐ せんべいに かえてきます。")
        ],
        "qs": [(
            "Listen to two caregivers talking.",
            "林さんは これから 何を 食べますか。",
            ["せんべい", "プリン", "お茶だけ"],
            "medium",
            "প্রথমে ভুল করে পুডিং দেওয়া হয়েছিল, কিন্তু হায়াশি-সান মিষ্টি পছন্দ করেন না বলে তা বদলে সেনবেই (せんべい) দেওয়া হবে।"
        )]
    },
    {
        "id": "L2255",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a worker wearing a yellow safety vest directing a delivery truck backward in a loading bay",
            "a worker sweeping autumn leaves outside a factory gate",
            "a worker stacking empty wooden pallets neatly against a wall"
        ],
        "trap": "T6",
        "turns": [
            ("staff_m", "トラックが バックで 入ってきますよ。"),
            ("young_m", "はい。私は 後ろに 立って 誘導しますか。"),
            ("staff_m", "いいえ、真後ろは 運転手から 見えなくて 危ないです。必ず 横の 見える 場所に 立って 誘導して ください。")
        ],
        "qs": [(
            "Listen to two warehouse workers talking.",
            "男の人は どこに 立って トラックを 誘導しますか。",
            ["トラックの 横", "トラックの 真後ろ", "トラックの 前"],
            "hard",
            "ঠিক পেছনে দাঁড়ালে ড্রাইভার দেখতে পায় না, তাই অবশ্যই পাশে (トラックの横) দৃশ্যমান জায়গায় দাঁড়িয়ে গাইড করতে হবে।"
        )]
    },
    {
        "id": "L2256",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、この 野菜は どこに 置きますか。"),
            ("staff_f", "トマトと きゅうりは 冷蔵庫の 中に 入れて ください。"),
            ("young_f", "じゃがいもと 玉ねぎも 冷蔵庫ですか。"),
            ("staff_f", "いいえ、それは 冷蔵庫に 入れないで、下の 暗い かごに 入れておいて ください。あ、でも じゃがいもは 今日 すぐ 使うから、半分だけ テーブルの 上の ざるに 出しておいて ください。"),
            ("young_f", "わかりました。半分は テーブルの 上、残りは 下の 暗い かごですね。")
        ],
        "qs": [(
            "Listen to the conversation in a restaurant kitchen.",
            "今日 使う じゃがいもは どこに 置きますか。",
            ["テーブルの 上", "下の 暗い かご", "冷蔵庫の 中"],
            "hard",
            "অবশিষ্ট আলু নিচের ঝুড়িতে রাখতে হবে, তবে আজ ব্যবহারের জন্য অর্ধেক আলু টেবিলের ওপরে (テーブルの上) রাখতে হবে।"
        )]
    },
    {
        "id": "L2257",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T7",
        "turns": [
            ("young_m", "来週の 月曜日、有給休暇を 取りたいのですが、いいですか。"),
            ("manager_m", "月曜日 ですか。急ですね。何か 理由が ありますか。"),
            ("young_m", "はい、母が 日本へ 遊びに 来るので、空港へ 迎えに 行きたいんです。"),
            ("manager_m", "そうですか。それなら 大丈夫ですよ。申請書を 書いて 出して くださいね。")
        ],
        "qs": [
            (
                "Listen to the conversation between a worker and his boss.",
                "男の人は どうして 来週の 月曜日に 休みますか。",
                ["母を 空港へ 迎えに 行くから", "病院へ 行くから", "旅行に 行くから"],
                "easy",
                "মা জাপানে বেড়াতে আসছেন, তাই বিমানবন্দরে আনতে যাবে (母を空港へ迎えに行くから)।"
            ),
            (
                "Listen to the conversation between a worker and his boss.",
                "男の人は 休むために 何を しますか。",
                ["申請書を 書いて 出す", "電話する", "かわりに 働く 人を 探す"],
                "medium",
                "ছুটি নেওয়ার জন্য আবেদনপত্র লিখে জমা দিতে (申請書を書いて出す) বলা হয়েছে।"
            )
        ]
    },
    {
        "id": "L2258",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("staff_m", "明日の ハウスの 温度管理、お願いしますね。"),
            ("young_f", "はい。二十五度ぐらいに すれば いいですか。"),
            ("staff_m", "トマトは 二十度から 二十五度が いいですが、明日は 寒いので、二十二度ぐらいに なるように 暖房を 入れて ください。")
        ],
        "qs": [(
            "Listen to two farm workers talking.",
            "明日 ハウスの 温度を 何度ぐらいに しますか。",
            ["22度ぐらい", "25度ぐらい", "20度ぐらい"],
            "hard",
            "কাল ঠান্ডা থাকবে, তাই গ্রিনহাউসের তাপমাত্রা ২২ ডিগ্রির মতো (22度ぐらい) রাখতে হবে।"
        )]
    },
    {
        "id": "L2259",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T8",
        "turns": [
            ("manager_m", "はい、さくらホテルです。"),
            ("young_m", "あ、支配人、お疲れ様です。清掃の パクです。"),
            ("manager_m", "お疲れ様。今 どこに いますか。"),
            ("young_m", "三階の 掃除が 終わったんですが、305号室に お客様の 忘れ物らしい 黒い かばんが ありました。どうすれば いいですか。"),
            ("manager_m", "そのまま 動かさないで、すぐ フロントに 連絡して ください。フロントの スタッフが 取りに 行きますから。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "男の人は 黒い かばんを どうしますか。",
            ["そのままにして フロントに 連絡する", "フロントへ 持って行く", "ごみ箱に 捨てる"],
            "hard",
            "ব্যাগটি না সরিয়ে সেখানেই রেখে ফ্রন্ট ডেস্কে যোগাযোগ করবে (そのままにしてフロントに連絡する)।"
        )]
    },
    {
        "id": "L2260",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a supermarket staff member wearing an apron wiping shopping baskets with a clean cloth",
            "a supermarket staff member putting price tags on apples",
            "a supermarket staff member pushing a row of shopping carts in a parking lot"
        ],
        "trap": "off_topic",
        "turns": [
            ("calm_f", "雨が 降ってきましたね。外の カートが ぬれて しまいますよ。"),
            ("young_f", "あ、本当ですね。カートを 中に 入れましょうか。"),
            ("calm_f", "カートは もう 鈴木さんが 入れて くれました。あなたは 入口の 買い物かごを タオルで ふいて ください。")
        ],
        "qs": [(
            "Listen to two supermarket staff talking.",
            "女の人は これから 何を しますか。",
            ["買い物かごを タオルで ふく", "外の カートを 中に 入れる", "りんごに シールを はる"],
            "medium",
            "কার্ট সুজুকি-সান ভেতরে এনেছেন, তাই নারী কর্মী প্রবেশদ্বারের শপিং বাস্কেট তোয়ালে দিয়ে মুছবে (買い物かごをタオルでふく)।"
        )]
    },
    {
        "id": "L2261",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("manager_m", "この 工場は 火曜日と 金曜日が ノー残業デーです。"),
            ("young_m", "ノー残業デーは 残業が ない日ですね。"),
            ("manager_m", "そうです。五時に 必ず 帰ってください。あ、でも 今週の 金曜日は 特別な 仕事が あるので、残業に なるかも しれません。")
        ],
        "qs": [(
            "Listen to the manager and a worker.",
            "今週の 金曜日、残業は どうなりそうですか。",
            ["残業が あるかも しれない", "必ず 5時に 帰る", "工場が 休みだ"],
            "medium",
            "সাধারণত মঙ্গলবার ও শুক্রবার ওভারটাইম থাকে না, তবে এই শুক্রবার বিশেষ কাজ থাকায় ওভারটাইম হতে পারে (残業があるかもしれない)।"
        )]
    },
    {
        "id": "L2262",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_f", "介護の 記録は パソコンに 入力しますか。"),
            ("calm_f", "いつもは この タブレットを 使うんですが、今 充電が 切れているんですよ。"),
            ("staff_f", "えっ、じゃあ パソコンで 入力しますか。"),
            ("calm_f", "いえ、パソコンも 今日は 修理中なんです。すみませんが、今日は この 紙の ノートに 書いておいて ください。明日 私が タブレットに 入力しますから。"),
            ("staff_f", "なるほど、わかりました。")
        ],
        "qs": [(
            "Listen to two caregivers talking.",
            "今日、介護の 記録は 何に 書きますか。",
            ["紙の ノート", "タブレット", "パソコン"],
            "hard",
            "ট্যাবলেটের চার্জ নেই এবং কম্পিউটার মেরামত চলছে, তাই আজ কাগজের নোটবুকে (紙のノート) লিখতে হবে।"
        )]
    },
    {
        "id": "L2263",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_m", "すみません、この トラクターを 使っても いいですか。"),
            ("manager_m", "あ、その トラクターは 免許が ある 人しか 運転できませんよ。リンさんは 免許を 持っていますか。"),
            ("young_m", "いいえ、まだ 持っていません。"),
            ("manager_m", "じゃあ、こっちの 手で 押す 小さい 機械を 使って ください。これなら 免許は いりません。")
        ],
        "qs": [
            (
                "Listen to the conversation at a farm.",
                "男の人は どうして トラクターを 運転できませんか。",
                ["免許が ないから", "壊れているから", "危ないから"],
                "easy",
                "ট্রাক্টর চালানোর লাইসেন্স না থাকায় (免許がないから) চালাতে পারবে না।"
            ),
            (
                "Listen to the conversation at a farm.",
                "男の人は 何を 使いますか。",
                ["手で 押す 小さい 機械", "トラクター", "大きい トラック"],
                "medium",
                "লাইসেন্স লাগে না এমন হাতে ঠেলার ছোট মেশিন (手で押す小さい機械) ব্যবহার করবে।"
            )
        ]
    },
    {
        "id": "L2264",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_m", "新しい アルバイトの 田中さん、もう すぐ 来ますね。"),
            ("young_f", "はい。まず レジの 使い方を 教えますか。"),
            ("staff_m", "最初は レジじゃなくて、商品の 並べ方を 教えて ください。レジは 来週からで いいです。"),
            ("young_f", "わかりました。あ、その前に お店の 掃除を してもらいますか。"),
            ("staff_m", "掃除は 朝 もう 終わっていますから、しなくて いいですよ。まず 制服に 着替えてもらってから、商品の 並べ方を 教えて ください。")
        ],
        "qs": [(
            "Listen to two convenience store workers.",
            "新しい 人に まず 何を 教えますか。",
            ["商品の 並べ方", "レジの 使い方", "掃除の 仕方"],
            "hard",
            "পরিষ্কারের কাজ সকালেই শেষ হয়েছে এবং ক্যাশ রেজিস্টার আগামী সপ্তাহে শেখানো হবে; তাই প্রথমে পণ্য সাজানোর নিয়ম (商品の並べ方) শেখাতে হবে।"
        )]
    },
    {
        "id": "L2265",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "店長、すみません。六番の お客様が「お水が 来ない」と おっしゃっています。"),
            ("manager_m", "えっ、まだ 出していなかったの？すぐ 持って行って！"),
            ("young_f", "はい、氷を 入れて すぐ お持ちします。"),
            ("manager_m", "あ、六番の お客様は 氷なしを 頼まれていたよ。あ、いや、待って。氷なしは 四番で、六番は お湯を 頼まれていたんじゃ なかったかな。"),
            ("young_f", "ちょっと メモを 見ますね……。あ、すみません！六番は やっぱり 氷なしの お水で、お湯は 五番でした。"),
            ("manager_m", "あぶない、あぶない。じゃあ、氷なしの お水を お願いね。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "6番の お客様に 何を 出しますか。",
            ["氷なしの お水", "お湯", "氷入りの お水"],
            "hard",
            "মাঝে গরম পানির কথা মনে হলেও মেমো দেখে নিশ্চিত হওয়া গেছে যে ৬ নম্বর টেবিলে বরফ ছাড়া পানি (氷なしのお水) দিতে হবে।"
        )]
    },
    {
        "id": "L2266",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("manager_m", "明日は 台風が 来るので、外での 作業は 全部 中止します。"),
            ("young_m", "えっ、じゃあ 明日は 仕事が 休みですか。"),
            ("manager_m", "いいえ、倉庫の 中で 道具の 点検と 掃除を します。いつもどおり 八時に 来てください。")
        ],
        "qs": [
            (
                "Listen to the manager talking to a worker.",
                "明日の 仕事は どうなりますか。",
                ["倉庫の 中で 道具の 点検と 掃除を する", "台風で 休みになる", "外で 作業する"],
                "medium",
                "টাইফুনের কারণে বাইরের কাজ বাতিল, তবে গুদামের ভেতরে যন্ত্রপাতি পরীক্ষা ও পরিষ্কার করবে।"
            ),
            (
                "Listen to the manager talking to a worker.",
                "男の人は 明日 何時に 来ますか。",
                ["8時", "9時", "休みなので 来ない"],
                "easy",
                "যথারীতি সকাল ৮টায় (8時) কাজে আসতে হবে।"
            )
        ]
    },
    {
        "id": "L2267",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("calm_f", "はい、鈴木食品工場です。"),
            ("young_m", "あ、おはようございます。面接に 行く グエンと 申します。"),
            ("calm_f", "おはようございます。十時の お約束ですね。"),
            ("young_m", "はい。今、駅の 南口に 着いたんですが、道に 迷って しまって……。"),
            ("calm_f", "南口 ですか。工場は 北口から 歩いて 五分ですよ。北口に 出て、まっすぐ 来てください。")
        ],
        "qs": [(
            "Listen to the phone call.",
            "工場は 駅の どこから 歩いて 5分ですか。",
            ["北口", "南口", "東口"],
            "easy",
            "সে দক্ষিণ গেটে ভুল করে নেমেছে, কারখানাটি উত্তর গেট (北口) থেকে হেঁটে ৫ মিনিটের দূরত্বে।"
        )]
    },
    {
        "id": "L2268",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("staff_f", "介護の シフト、早番と 遅番が ありますよね。"),
            ("young_f", "はい。早番は 七時から 四時まで、遅番は 十時から 七時までですね。"),
            ("staff_f", "そうです。来週から 木村さんは 朝 子どもを 保育園に 送るので、早番は できなくなります。遅番だけに なりますよ。")
        ],
        "qs": [(
            "Listen to two caregivers talking.",
            "来週から 木村さんの 仕事は 何時から 何時までですか。",
            ["10時から 7時まで", "7時から 4時まで", "9時から 6時まで"],
            "hard",
            "বাচ্চাকে নার্সারিতে দিয়ে আসার কারণে সকালের শিফট করতে পারবে না, শুধু ১০টা থেকে ৭টার (10時から7時まで) লেট শিফট করবে।"
        )]
    },
    {
        "id": "L2269",
        "sfx": "none",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("manager_m", "新しい バイトの 人に 渡す マニュアルを コピーして くれますか。"),
            ("young_m", "はい。何部 コピーしますか。"),
            ("manager_m", "明日 三人 入りますから、三人分 お願いします。あ、私のも 一部 ほしいので、全部で 四部ですね。")
        ],
        "qs": [(
            "Listen to the manager and a worker.",
            "男の人は マニュアルを 何部 コピーしますか。",
            ["4部", "3部", "5部"],
            "medium",
            "নতুন ৩ জন এবং ম্যানেজারের নিজের ১ কপি মিলিয়ে মোট ৪ কপি (4部) ফটোকপি করবে।"
        )]
    },
    {
        "id": "L2270",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_f", "すみません、この 機械の ボタン、緑と 赤が ありますが、始める 時は どちらを 押しますか。"),
            ("staff_m", "始める 時は 緑の ボタンです。赤い ボタンは 緊急停止、つまり 危ない 時に 押します。"),
            ("young_f", "わかりました。普段 止める時は どうしますか。"),
            ("staff_m", "普段 止める時は、緑の ボタンの 横の 黒い ボタンを 押してください。")
        ],
        "qs": [
            (
                "Listen to the explanation about a factory machine.",
                "機械を 始める 時、何色の ボタンを 押しますか。",
                ["緑", "赤", "黒"],
                "easy",
                "মেশিন চালু করার সময় সবুজ (緑) বাটন চাপতে হয়।"
            ),
            (
                "Listen to the explanation about a factory machine.",
                "普段 機械を 止める時、何色の ボタンを 押しますか。",
                ["黒", "赤", "緑"],
                "hard",
                "জরুরি অবস্থায় লাল, কিন্তু সাধারণভাবে মেশিন বন্ধ করার সময় কালো (黒) বাটন চাপতে হয়।"
            )
        ]
    },
    {
        "id": "L2271",
        "sfx": "none",
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("calm_f", "お昼の パンが 焼き上がりましたよ。"),
            ("young_m", "わあ、いい においですね。すぐ 店に 並べますか。"),
            ("calm_f", "いえ、まだ 熱いから、十分ぐらい 冷ましてから 袋に 入れて ください。その間に トングを 洗っておいて くださいね。")
        ],
        "qs": [(
            "Listen to two bakery workers talking.",
            "男の人は パンを 袋に 入れる 前に 何を しますか。",
            ["トングを 洗う", "パンを すぐ 並べる", "新しい パンを 焼く"],
            "medium",
            "রুটি ঠান্ডা হওয়ার ১০ মিনিটের মধ্যে সে চিমটা/টংগুলো ধুয়ে (トングを洗う) রাখবে।"
        )]
    },
    {
        "id": "L2272",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("manager_m", "畑の 草を 刈る 機械を 使う時は、長ズボンと 長ぐつを はいて ください。"),
            ("young_f", "はい。石が 飛んでくる ことが ありますからね。"),
            ("manager_m", "そうです。それに、目を 守るために フェイスガードも 必ず つけて ください。")
        ],
        "qs": [(
            "Listen to the safety rule at a farm.",
            "草を 刈る 機械を 使う時、目を 守るために 何を つけますか。",
            ["フェイスガード", "サングラス", "帽子"],
            "easy",
            "ঘাস কাটার মেশিন চালানোর সময় চোখ বাঁচাতে অবশ্যই ফেসগার্ড (フェイスガード) পরতে হবে।"
        )]
    },
    {
        "id": "L2273",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T5",
        "turns": [
            ("young_m", "すみません、今日の 午後 三時から 健康診断が ありますよね。"),
            ("staff_f", "はい。二階の 会議室で やりますよ。"),
            ("young_m", "何か 持って行く ものは ありますか。"),
            ("staff_f", "昨日 配った 問診票に 書いて、必ず 持ってきて ください。保険証は いりませんよ。")
        ],
        "qs": [(
            "Listen to two office workers talking about a health checkup.",
            "男の人は 健康診断に 何を 持っていきますか。",
            ["問診票", "保険証", "何も いらない"],
            "medium",
            "ইনস্যুরেন্স কার্ড লাগবে না, গতকাল দেওয়া স্বাস্থ্য প্রশ্নপত্র (問診票) পূরণ করে আনতে হবে।"
        )]
    },
    {
        "id": "L2274",
        "sfx": "car",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_m", "店長、お弁当の 配達、戻りました。"),
            ("manager_m", "お疲れ様。全部 無事に 届けられましたか。"),
            ("young_m", "はい。でも、A会社の 分が 一個 足りなくて、すぐ お店に 戻って 持っていきました。"),
            ("manager_m", "そうだったんだ。大変だったね。これからは 出発する 前に、必ず 二人で 数を 数えてから 行こうね。")
        ],
        "qs": [
            (
                "Listen to the conversation after a delivery.",
                "配達で どんな 問題が ありましたか。",
                ["お弁当が 一個 足りなかった", "道に 迷った", "お弁当を 落とした"],
                "medium",
                "ডেলিভারিতে A কোম্পানির ১টি বেন্তো কম ছিল (お弁当が一個足りなかった)।"
            ),
            (
                "Listen to the conversation after a delivery.",
                "これから 出発する 前に どうしますか。",
                ["二人で 数を 数える", "一人で 急いで 行く", "店長が 配達する"],
                "hard",
                "ভবিষ্যতে বের হওয়ার আগে অবশ্যই দুইজন মিলে সংখ্যা গুনে (二人で数を数える) নেবে।"
            )
        ]
    },
    {
        "id": "L2275",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T6",
        "turns": [
            ("calm_f", "明日の 介護の 研修、場所が 変わりましたよ。"),
            ("young_m", "えっ、三階の ホールじゃ ないんですか。"),
            ("calm_f", "はい。三階は 工事中なので、一階の 食堂の 横の 部屋に なりました。時間は 同じ 午前 十時からです。")
        ],
        "qs": [(
            "Listen to two caregivers talking.",
            "明日の 研修は どこで ありますか。",
            ["1階の 食堂の 横の 部屋", "3階の ホール", "2階の 会議室"],
            "medium",
            "৩য় তলায় সংস্কার কাজ চলায় কালকের ট্রেনিং ১ম তলার ডাইনিং হলের পাশের রুমে (1階の食堂の横の部屋) হবে।"
        )]
    }
]
