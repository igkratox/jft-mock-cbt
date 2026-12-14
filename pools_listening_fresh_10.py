# -*- coding: utf-8 -*-
"""
Brand-new JFT-Basic A2 Listening Pool — Batch 10 (L2276-L2380, 105 clips, ~118 Qs)
Theme: Hospital, Dental/Eye Clinic, Pharmacy, Bank, Post Office, City Hall,
       Tax/Insurance, Residence Card, and Phone Voicemails.
Zero legacy reuse. Natural N5/N4/JFT-A2 spoken Japanese with mixed traps & lengths.
"""

FRESH_LISTEN_10 = [
    # --- HOSPITAL (L2276 - L2287) ---
    {
        "id": "L2276",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a blue Japanese health insurance card on a white hospital reception desk",
            "a small white Japanese medical appointment card with clinic hours",
            "a dark blue Japanese passport lying on a reception counter"
        ],
        "trap": "multi",
        "turns": [
            ("young_m", "すみません、きょう 初めて 来たんですが。"),
            ("staff_f", "はい、ようこそ。まず 保険証を お願いします。"),
            ("young_m", "あ、えーと…これですか。パスポートですか。"),
            ("staff_f", "いいえ、青い カードの 健康保険証ですよ。あ、まえの 病院の 診察券も お持ちですか。"),
            ("young_m", "診察券は ありませんが、保険証なら カバンに ありました。どうぞ。")
        ],
        "qs": [(
            "Listen to the conversation at a hospital reception.",
            "男の人は 病院の 人に 何を 出しますか。",
            ["保険証", "診察券", "パスポート"],
            "hard",
            "পাসপোর্ট ভুল করে বের করার পর ও 診察券 না থাকায় ছেলেটি শেষ পর্যন্ত নীল হেলথ ইন্স্যুরেন্স কার্ড (保険証) দিয়েছে।"
        )]
    },
    {
        "id": "L2277",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("staff_f", "リンさん、どうしましたか。"),
            ("young_f", "きのうの 夜から 熱が あって、のども 痛いんです。"),
            ("staff_f", "そうですか。おなかが 痛かったり、せきが 出たり しますか。"),
            ("young_f", "いいえ、せきは ありません。でも、今朝から 頭も 少し 痛く なりました。")
        ],
        "qs": [(
            "Listen to the conversation at a clinic.",
            "女の人は 今 どこが 悪いですか。",
            ["熱と のどと 頭", "熱と せき", "おなかと 頭"],
            "medium",
            "গত রাত থেকে জ্বর ও গলা ব্যথা আছে এবং আজ সকাল থেকে মাথাও ব্যথা করছে (せき ও おなか নেই)।"
        )]
    },
    {
        "id": "L2278",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "clinic_hours_board",
        "trap": "T3",
        "turns": [
            ("young_m", "すみません、こちらの 病院は 土曜日も 開いていますか。"),
            ("staff_f", "はい、土曜日は 午前中だけ やっております。九時から 十二時までです。"),
            ("young_m", "午後は 休みですか。"),
            ("staff_f", "ええ、土曜日と 水曜日の 午後は お休みです。日曜日は 一日中 休みですよ。")
        ],
        "qs": [(
            "Listen to the conversation at a clinic.",
            "土曜日の 何時に 病院へ 行くことが できますか。",
            ["午前 10時", "午後 2時", "午後 4時"],
            "medium",
            "শনিবার শুধু সকাল ৯টা থেকে ১২টা (午前中) পর্যন্ত খোলা থাকে, বিকেলে বন্ধ।"
        )]
    },
    {
        "id": "L2279",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a thermometer showing 38.2 degrees Celsius on a digital screen",
            "a thermometer showing 36.8 degrees Celsius on a digital screen",
            "a thermometer showing 37.5 degrees Celsius on a digital screen"
        ],
        "trap": "T2",
        "turns": [
            ("staff_f", "アフメドさん、熱を はかりましたか。"),
            ("young_m", "はい、今朝 家で はかったときは 三十七度五分でした。"),
            ("staff_f", "そうですか。さっき ここで はかったのは いくつでしたか。"),
            ("young_m", "えーと、三十八度二分です。ちょっと 上がりました。")
        ],
        "qs": [(
            "Listen to the conversation at a hospital.",
            "男の人の 今の 熱は いくつですか。",
            ["38.2度", "37.5度", "36.8度"],
            "medium",
            "সকালে বাড়িতে ৩৭.৫ ডিগ্রি ছিল, কিন্তু এখন হাসপাতালে মেপে ৩৮.২ ডিগ্রি (三十八度二分) হয়েছে।"
        )]
    },
    {
        "id": "L2280",
        "sfx": "none",
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("staff_m", "診察は 終わりましたね。会計は 一階の 二番窓口で お願いします。"),
            ("young_f", "一階の 二番ですね。あ、きょうは 外が すごく 暑いですね。"),
            ("staff_m", "そうですね。飲み物を たくさん 飲んでくださいね。あ、すみません、二番は 今 閉まっているので 三番窓口へ 行って ください。"),
            ("young_f", "わかりました。お薬は 隣の 薬局ですね。")
        ],
        "qs": [(
            "Listen to the nurse at a hospital.",
            "女の人は どこで お金を はらいますか。",
            ["一階の 三番窓口", "一階の 二番窓口", "隣の 薬局"],
            "medium",
            "প্রথমে ২ নম্বর কাউন্টার বললেও সেটি বন্ধ থাকায় শেষে ১তলার ৩ নম্বর কাউন্টারে (一階の三番窓口) টাকা দিতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2281",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("manager_m", "きょうは どうされましたか。"),
            ("young_m", "三日まえから おなかが 痛くて、きのうから 熱も 出て きました。"),
            ("manager_m", "そうですか。きのうの 夜、何か 変な ものを 食べましたか。"),
            ("young_m", "いいえ、いつもと 同じ ものです。おととい 薬局で 薬を 買って 飲みましたが、よく なりません。")
        ],
        "qs": [(
            "Listen to the doctor and patient.",
            "男の人は いつから おなかが 痛いですか。",
            ["三日まえから", "きのうから", "おとといから"],
            "medium",
            "গতকাল থেকে জ্বর এবং পরশু ওষুধ খেলেও পেট ব্যথা শুরু হয়েছে ৩ দিন আগে থেকে (三日まえから)।"
        )]
    },
    {
        "id": "L2282",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a waiting room with chairs outside Room 3 at a hospital",
            "a hospital X-ray room door with a glowing sign",
            "a blood test counter in a bright clinic corridor"
        ],
        "trap": "T7",
        "turns": [
            ("staff_f", "グエンさん、三番の 部屋へ 入って ください。"),
            ("young_f", "あ、はい。あのう、レントゲンを とりますか。"),
            ("staff_f", "いいえ、まず 先生が お話を 聞きますから、三番の 診察室へ どうぞ。"),
            ("young_f", "わかりました。")
        ],
        "qs": [(
            "Listen to the conversation at a hospital.",
            "女の人は まず どこへ 行きますか。",
            ["三番の 診察室", "レントゲンの 部屋", "血液検査の ところ"],
            "medium",
            "এক্স-রে পরে হবে, প্রথমে ডাক্তার কথা শুনবেন তাই 三番の診察室 (৩ নম্বর কনসালটেশন রুমে) যেতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2283",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("young_f", "すみません、来週 会社の 健康診断を 受けたいんですが。"),
            ("staff_m", "はい。月曜日と 水曜日は もう いっぱいですね。"),
            ("young_f", "じゃあ、火曜日は どうですか。"),
            ("staff_m", "火曜日は 午後なら 空いていますよ。あ、でも 朝ごはんを 食べないで 来てくださいね。水は 少しなら 飲んでも いいです。"),
            ("young_f", "えっ、午後まで 食べないのは ちょっと…薬は 飲んでも いいですか。木曜日の 朝は 空いていますか。"),
            ("staff_m", "お薬は 朝 早くなら 大丈夫ですよ。木曜日の 九時なら 空いていますから、そちらに しましょう。")
        ],
        "qs": [
            (
                "Listen to the conversation at a hospital.",
                "女の人は いつ 健康診断を 受けますか。",
                ["木曜日の 午前", "火曜日の 午後", "水曜日の 午前"],
                "hard",
                "সোম ও বুধবার ফুল, মঙ্গলবার বিকেল না খেয়ে থাকা কঠিন তাই বৃহস্পতিবার সকাল ৯টায় (木曜日の午前) ঠিক হয়েছে।"
            ),
            (
                "Listen to the conversation again.",
                "健康診断の まえに 何を しては いけませんか。",
                ["朝ごはんを 食べること", "水を 少し 飲むこと", "朝 早く 薬を 飲むこと"],
                "hard",
                "অল্প জল ও সকালে তাড়াতাড়ি ওষুধ খাওয়া যাবে, তবে সকালের নাস্তা (朝ごはん) খাওয়া নিষেধ।"
            )
        ]
    },
    {
        "id": "L2284",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T8",
        "turns": [
            ("young_m", "すみません、友だちの お見舞いに 来たんですが。"),
            ("staff_f", "お見舞いですね。時間は 午後 二時から 五時までです。"),
            ("young_m", "今 四時ですね。あのう、この 花を 持って いっても いいですか。"),
            ("staff_f", "すみません、生花は ちょっと…お菓子なら 大丈夫ですよ。")
        ],
        "qs": [(
            "Listen to the conversation at a hospital reception.",
            "男の人は 部屋へ 何を 持って いくことが できますか。",
            ["お菓子", "生花", "両方"],
            "hard",
            "রিসেপশনিস্ট বলেছেন তাজা ফুল (生花) নেওয়া যাবে না, তবে মিষ্টি/স্ন্যাক্স (お菓子) নেওয়া যাবে।"
        )]
    },
    {
        "id": "L2285",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("manager_m", "きょうは 足を けがしたんですね。"),
            ("young_m", "はい、階段で ころんで しまいました。"),
            ("manager_m", "骨は 大丈夫ですよ。きょうは お風呂に 入らないで くださいね。シャワーも だめです。"),
            ("young_m", "わかりました。あしたからは いいですか。"),
            ("manager_m", "ええ、あしたは シャワーだけ にして、湯船には 入らないで ください。")
        ],
        "qs": [
            (
                "Listen to the doctor.",
                "男の人は きょう 何を しては いけませんか。",
                ["シャワーを あびること", "薬を 飲むこと", "冷やすこと"],
                "hard",
                "ডাক্তার বলেছেন আজ বাথটাব বা শাওয়ার কোনোটিই নেওয়া যাবে না (きょうはお風呂に入らないで…シャワーもだめです)।"
            ),
            (
                "Listen to the doctor again.",
                "男の人は あした 何を することが できますか。",
                ["シャワーだけ あびる", "湯船に 入る", "運動する"],
                "hard",
                "ডাক্তার বলেছেন আগামীকাল শুধু শাওয়ার নেওয়া যাবে (シャワーだけ), বাথটাবে (湯船) নামা যাবে না।"
            )
        ]
    },
    {
        "id": "L2286",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a person wearing a white surgical mask while sitting in a clinic waiting area",
            "a person drinking hot tea at a cafe table",
            "a person washing hands at a sink with soap"
        ],
        "trap": "none",
        "turns": [
            ("announcer_f", "病院から お願いです。"),
            ("announcer_f", "せきや 熱が ある 方は、かならず マスクを つけて ください。"),
            ("announcer_f", "マスクを お持ちで ない 方は、受付で 一枚 五十円で 買うことが できます。")
        ],
        "qs": [(
            "Listen to the hospital announcement.",
            "せきが ある 人は どうしますか。",
            ["マスクを つける", "受付で 薬を もらう", "外で 待つ"],
            "easy",
            "ঘোষণায় বলা হয়েছে কাশি বা জ্বর থাকলে অবশ্যই মাস্ক পরতে হবে (マスクをつけてください)।"
        )]
    },
    {
        "id": "L2287",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T5",
        "turns": [
            ("staff_f", "タナカさん、次は 一週間後に 来て ください。"),
            ("young_f", "来週の 木曜日ですね。同じ 時間で いいですか。"),
            ("staff_f", "来週の 木曜日は 先生が いませんので、水曜日か 金曜日に お願いします。"),
            ("young_f", "水曜日は アルバイトが あるから、金曜日の 午前に します。")
        ],
        "qs": [(
            "Listen to the conversation at a clinic.",
            "女の人は 次の 診察に いつ 来ますか。",
            ["来週の 金曜日", "来週の 木曜日", "来週の 水曜日"],
            "hard",
            "বৃহস্পতিবার ডাক্তার থাকবেন না আর বুধবার আলবাইতো আছে, তাই শুক্রবার সকালে (来週の金曜日) আসবে।"
        )]
    },

    # --- DENTAL & EYE CLINIC (L2288 - L2296) ---
    {
        "id": "L2288",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("staff_f", "さくら歯科です。きょうは どうしましたか。"),
            ("young_m", "きのうから 歯が ズキズキ 痛むんです。"),
            ("staff_f", "上の 歯ですか。それとも 下の 歯ですか。"),
            ("young_m", "えーと、最初は 上だと 思ったんですが、よく 見ると 右の 下の 奥歯でした。")
        ],
        "qs": [(
            "Listen to the conversation at a dental clinic.",
            "男の人は どの 歯が 痛いですか。",
            ["右の 下の 奥歯", "右の 上の 奥歯", "左の 下の 奥歯"],
            "medium",
            "প্রথমে উপরের দাঁত মনে করলেও ভালো করে দেখে বলেছে ডান দিকের নিচের মাড়ির দাঁত (右の下の奥歯) ব্যথা।"
        )]
    },
    {
        "id": "L2289",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}, 5: {"phone": True}},
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_f", "はい、あおば歯医者でございます。"),
            ("young_f", "すみません、あしたの 三時に 予約している カルラですが。"),
            ("staff_f", "カルラさんですね。はい。"),
            ("young_f", "急に 仕事が 入って しまって…あさっての 三時に 変えても いいですか。"),
            ("staff_f", "すみません、あさっての 三時は いっぱいで、四時なら 空いていますが。"),
            ("young_f", "あさっての 四時ですね。はい、それで お願いします。")
        ],
        "qs": [(
            "Listen to the phone call to a dental clinic.",
            "女の人の 新しい 予約は いつですか。",
            ["あさっての 4時", "あしたの 3時", "あさっての 3時"],
            "hard",
            "আগামীকাল ৩টা থেকে পরশু ৩টায় নিতে চেয়েছিল, কিন্তু ৩টা ফুল থাকায় শেষ পর্যন্ত পরশু ৪টায় (あさっての4時) ঠিক হয়েছে।"
        )]
    },
    {
        "id": "L2290",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a toothbrush and a small tube of toothpaste on a bathroom shelf",
            "a steaming bowl of Japanese ramen noodles on a wooden table",
            "a glass of water and cold medicine tablets on a table"
        ],
        "trap": "multi",
        "turns": [
            ("staff_m", "歯の お掃除が 終わりましたよ。"),
            ("young_m", "ありがとうございます。あのう、痛かったら 飲む 薬は ありますか。"),
            ("staff_m", "いいえ、きょうは 薬は 出ません。でも、一時間は 何も 食べないで くださいね。"),
            ("young_m", "えっ、駅の 近くに 新しい ラーメン屋が できたので、すぐ 食べようと 思っていました。"),
            ("staff_m", "一時間 たってから ラーメンを 食べて、夜 寝る まえに かならず 歯を みがいて くださいね。"),
            ("young_m", "わかりました。そうします。")
        ],
        "qs": [(
            "Listen to the conversation at a dental clinic.",
            "男の人は 夜 寝る まえに かならず 何を しなければ なりませんか。",
            ["歯を みがくこと", "ラーメンを 食べること", "薬を 飲むこと"],
            "hard",
            "আজ ওষুধ দেওয়া হয়নি এবং ১ ঘণ্টা পর রামেন খাওয়া যাবে; কিন্তু রাতে ঘুমোনোর আগে অবশ্যই দাঁত ব্রাশ করতে (歯をみがいて) বলা হয়েছে।"
        )]
    },
    {
        "id": "L2291",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("calm_f", "先生、歯が 白く なる 治療は 保険が 使えますか。"),
            ("manager_m", "すみません、それは 保険が 使えません。全部 じぶんで はらうことに なります。"),
            ("calm_f", "そうですか。じゃあ、虫歯の 治療だけ お願いします。"),
            ("manager_m", "はい、虫歯の 治療は 保険が 使えますから 安心してください。")
        ],
        "qs": [(
            "Listen to the conversation at a dental clinic.",
            "女の人は 何を してもらいますか。",
            ["虫歯の 治療", "歯を 白くする 治療", "歯の 掃除だけ"],
            "hard",
            "দাঁত সাদা করার চিকিৎসায় ইনস্যুরেন্স চলে না বলে মেয়েটি শুধু পোকা লাগা দাঁতের চিকিৎসা (虫歯の治療) করাবে।"
        )]
    },
    {
        "id": "L2292",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a small plastic bottle of eye drops with a cap next to it",
            "a pair of clear contact lenses in a lens case",
            "a pair of black-rimmed eyeglasses on a desk"
        ],
        "trap": "T2",
        "turns": [
            ("manager_m", "目が 少し 赤いですね。パソコンを よく 見ますか。"),
            ("young_f", "はい、毎日 八時間ぐらい 使います。"),
            ("manager_m", "じゃあ、目薬を 出しますね。一日 三回、朝・昼・夜に さして ください。"),
            ("young_f", "わかりました。コンタクトレンズは つけても いいですか。"),
            ("manager_m", "きょうと あしたは メガネに してくださいね。")
        ],
        "qs": [
            (
                "Listen to the conversation at an eye clinic.",
                "女の人は 一日に 何回 目薬を さしますか。",
                ["三回", "二回", "四回"],
                "medium",
                "ডাক্তার বলেছেন দিনে ৩ বার (一日三回) — সকাল, দুপুর ও রাতে চোখের ড্রপ দিতে।"
            ),
            (
                "Listen to the conversation again.",
                "女の人は きょう 何を つけますか。",
                ["メガネ", "コンタクトレンズ", "サングラス"],
                "medium",
                "আজ ও কাল কন্টাক্ট লেন্স পরা যাবে না, চশমা (メガネ) পরতে বলেছেন ডাক্তার।"
            )
        ]
    },
    {
        "id": "L2293",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T6",
        "turns": [
            ("young_m", "すみません、メガネの 度を 作り直したいんですが。"),
            ("staff_f", "はい、こちらで 目の 検査を しましょう。今 コンタクトを つけていますか。"),
            ("young_m", "いいえ、きょうは メガネです。ついでに コンタクトも 買えますか。"),
            ("staff_f", "コンタクトを 買うには 別の 検査が 必要なので、きょうは メガネだけに しましょう。"),
            ("young_m", "わかりました。じゃあ、メガネだけで お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at an eye clinic.",
            "男の人は きょう 何を しますか。",
            ["メガネの 検査を する", "コンタクトを 買う", "目薬を もらう"],
            "medium",
            "কনট্যাক্ট লেন্সও কিনতে চেয়েছিল, কিন্তু আলাদা পরীক্ষা লাগবে বলে আজ শুধু চশমার পরীক্ষা (メガネだけ) করবে।"
        )]
    },
    {
        "id": "L2294",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "eye_test_chart",
        "trap": "none",
        "turns": [
            ("staff_f", "左目を 隠して、あの 輪の あいている 方を 教えて ください。"),
            ("young_f", "えーと、一番 上の 大きいのは 右です。"),
            ("staff_f", "はい。その 下の 中ぐらいのは？"),
            ("young_f", "下です。あ、一番 小さいのは ちょっと 見えません。")
        ],
        "qs": [(
            "Listen to the eye test.",
            "一番 大きい 輪は どちらが あいていますか。",
            ["右", "左", "下"],
            "easy",
            "মেয়েটি বলেছে 一番上の大きいのは右です (সবচেয়ে বড় গোলটির ডান দিক খোলা)।"
        )]
    },
    {
        "id": "L2295",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("young_m", "歯の 治療が 終わった あと、すぐ ごはんを 食べても いいですか。"),
            ("staff_f", "麻酔を しましたから、二時間ぐらいは 食べないで ください。"),
            ("young_m", "えっ、二時間も ですか。水は どうですか。"),
            ("staff_f", "お水なら 大丈夫ですよ。でも、熱い 飲み物は やめて くださいね。")
        ],
        "qs": [(
            "Listen to the conversation at a dental clinic.",
            "男の人は 今すぐ 何を することが できますか。",
            ["冷たい 水を 飲むこと", "熱い お茶を 飲むこと", "パンを 食べること"],
            "hard",
            "অ্যানেস্থেশিয়ার কারণে ২ ঘণ্টা খাওয়া যাবে না এবং গরম পানীয়ও মানা, শুধু জল (お水) খাওয়া যাবে।"
        )]
    },
    {
        "id": "L2296",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_m", "コンタクトレンズを 初めて 使うんですね。"),
            ("young_f", "はい。ちょっと こわいです。目薬を さしてから つけるんですか。"),
            ("staff_m", "いいえ、つける まえに、かならず 石けんで 手を よく 洗って くださいね。目薬は 必要な ときだけで いいです。"),
            ("young_f", "わかりました。メガネと いっしょに 使っても いいですか。"),
            ("staff_m", "それは だめですよ。あと、夜 寝るときは かならず 外して、ケースに 入れて くださいね。"),
            ("young_f", "はい、つけた まま 寝ないように します。")
        ],
        "qs": [(
            "Listen to the conversation at an eye clinic.",
            "コンタクトを 使うとき、正しいのは どれですか。",
            ["つける まえに 手を 洗う", "つける まえに かならず 目薬を さす", "メガネと いっしょに 使う"],
            "hard",
            "চশমার সাথে পরা ও ঘুমানোর সময় পরা নিষেধ এবং চোখের ড্রপ শুধু প্রয়োজনে; তবে পরার আগে অবশ্যই হাত ধুতে (手を洗う) হবে।"
        )]
    },

    # --- PHARMACY (L2297 - L2307) ---
    {
        "id": "L2297",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a paper medicine bag with two white tablets and a glass of water",
            "a paper medicine bag with three capsules on a table",
            "a bottle of liquid cough syrup with a measuring cup"
        ],
        "trap": "T2",
        "turns": [
            ("staff_f", "お薬の 説明を しますね。こちらは 熱と のどの 薬です。"),
            ("young_m", "一日に 何回 飲みますか。"),
            ("staff_f", "朝と 昼と 夜の 三回、ごはんを 食べた あとに 二錠ずつ 飲んで ください。"),
            ("young_m", "一回に 二つですね。わかりました。")
        ],
        "qs": [(
            "Listen to the pharmacist.",
            "男の人は 一回に 薬を いくつ 飲みますか。",
            ["二つ", "一つ", "三つ"],
            "medium",
            "দিনে ৩ বার খেলেও প্রতিবার ২টি করে ট্যাবলেট (二錠ずつ) খেতে হবে।"
        )]
    },
    {
        "id": "L2298",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("staff_m", "この 胃の 薬は 食前に 飲んで ください。"),
            ("young_f", "食前というのは、ごはんの まえですか。"),
            ("staff_m", "はい、食べる 三十分ぐらい まえです。あ、こちらの 白い 薬は 食後ですよ。"),
            ("young_f", "わかりました。まちがえないように します。")
        ],
        "qs": [(
            "Listen to the pharmacist.",
            "胃の 薬は いつ 飲みますか。",
            ["ごはんを 食べる 三十分まえ", "ごはんを 食べた あと", "夜 寝る まえ"],
            "medium",
            "পাকস্থলীর ওষুধ 食前 অর্থাৎ খাওয়ার প্রায় ৩০ মিনিট আগে (食べる三十分ぐらいまえ) খেতে হবে।"
        )]
    },
    {
        "id": "L2299",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T9",
        "turns": [
            ("young_m", "すみません、この 薬を 飲むと 眠く なりますか。"),
            ("staff_f", "はい、少し 眠く なる ことが あります。きょうは 車を 運転しますか。"),
            ("young_m", "いいえ、電車で 帰ります。"),
            ("staff_f", "それなら 安心ですね。でも、運転するときは 飲まないで ください。")
        ],
        "qs": [(
            "Listen to the conversation at a pharmacy.",
            "この 薬を 飲んだ あと、何を しては いけませんか。",
            ["車を 運転すること", "電車に 乗ること", "お風呂に 入ること"],
            "medium",
            "ওষুধ খেলে ঘুম পায়, তাই গাড়ি চালানো (車を運転すること) নিষেধ।"
        )]
    },
    {
        "id": "L2300",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "okusuri_techo_booklet",
        "trap": "none",
        "turns": [
            ("staff_f", "お薬手帳は お持ちですか。"),
            ("young_f", "あ、すみません。家に 忘れて しまいました。"),
            ("staff_f", "そうですか。じゃあ、きょうの お薬の シールを お渡ししますから、帰ったら 貼って おいて くださいね。"),
            ("young_f", "はい、ありがとうございます。")
        ],
        "qs": [(
            "Listen to the conversation at a pharmacy.",
            "女の人は 家に 帰ってから 何を しますか。",
            ["お薬手帳に シールを 貼る", "薬局へ 電話する", "新しい 手帳を 買う"],
            "medium",
            "ওকুসুরি-তেচো (ওষুধের নোটবুক) বাড়িতে ভুলে আসায়, ফার্মাসিস্ট দেওয়া স্টিকারটি বাড়ি গিয়ে লাগিয়ে রাখতে বলেছেন।"
        )]
    },
    {
        "id": "L2301",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_m", "すみません、病院で もらった 処方せんを 持って 来たんですが。"),
            ("staff_m", "はい、拝見します。あ、これは 五日まえの ですね。"),
            ("young_m", "えっ、だめですか。"),
            ("staff_m", "処方せんは もらった 日から 四日以内しか 使えないんです。もう一度 病院へ 行って ください。")
        ],
        "qs": [(
            "Listen to the conversation at a pharmacy.",
            "男の人は どうして 薬を もらえませんか。",
            ["処方せんが 古いから", "保険証が ないから", "薬が 売り切れたから"],
            "hard",
            "প্রেসক্রিপশন (処方せん) ৪ দিনের বেশি পুরনো (৫ দিন আগের) হওয়ায় আর ব্যবহার করা যাবে না।"
        )]
    },
    {
        "id": "L2302",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a box of adhesive bandages and antiseptic cream on a drugstore counter",
            "a box of cold medicine tablets on a drugstore shelf",
            "a bottle of vitamin C tablets on a wooden table"
        ],
        "trap": "T1",
        "turns": [
            ("young_f", "すみません、料理を していて 指を 切って しまったんです。"),
            ("staff_f", "あら、それは いけませんね。ばんそうこうと 塗り薬は こちらですよ。"),
            ("young_f", "あ、防水の ばんそうこうは ありますか。皿洗いを するので。"),
            ("staff_f", "はい、こちらの 青い 箱のが 水に 強い タイプです。")
        ],
        "qs": [(
            "Listen to the conversation at a drugstore.",
            "女の人は 何を 買いますか。",
            ["水に 強い ばんそうこう", "風邪の 薬", "ビタミン剤"],
            "medium",
            "থালা-বাসন ধোয়ার জন্য মেয়েটি জলরোধী ব্যান্ড-এইড (防水のばんそうこう / 水に強いタイプ) কিনবে।"
        )]
    },
    {
        "id": "L2303",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_m", "アレルギ―は ありますか。"),
            ("young_m", "いいえ、ありません。でも、お薬を 飲むと おなかが 痛くなる ことが あります。"),
            ("staff_m", "わかりました。じゃあ、胃に やさしい 薬も 一緒に 出して おきますね。"),
            ("young_m", "ありがとうございます。あのう、お酒を 飲んでも いいですか。"),
            ("staff_m", "薬を 飲んでいる あいだは お酒は やめて ください。")
        ],
        "qs": [
            (
                "Listen to the conversation at a pharmacy.",
                "男の人は 薬を 飲むと どうなる ことが ありますか。",
                ["おなかが 痛くなる", "眠く なる", "熱が 上がる"],
                "medium",
                "ছেলেটি বলেছে ওষুধ খেলে মাঝে মাঝে পেট ব্যথা হয় (おなかが痛くなることがあります)।"
            ),
            (
                "Listen to the conversation again.",
                "薬を 飲んでいる あいだ、何を しては いけませんか。",
                ["お酒を 飲むこと", "運動すること", "お茶を 飲むこと"],
                "medium",
                "ওষুধ চলাকালীন মদ পান করা (お酒) নিষেধ।"
            )
        ]
    },
    {
        "id": "L2304",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("young_f", "すみません、この 薬は 今 すぐ できますか。"),
            ("staff_f", "ただいま 混んでおりますので、二十分ぐらい かかります。"),
            ("young_f", "二十分ですか。じゃあ、隣の スーパーで 買い物して 来ても いいですか。"),
            ("staff_f", "はい、大丈夫ですよ。三十分後に 戻って 来て いただければ できています。")
        ],
        "qs": [(
            "Listen to the conversation at a pharmacy.",
            "女の人は これから 何を しますか。",
            ["スーパーで 買い物する", "薬局で 二十分 待つ", "病院へ 戻る"],
            "easy",
            "ওষুধ তৈরি হতে ২০ মিনিট লাগবে বলে মেয়েটি পাশের সুপারমার্কেটে বাজার করতে (スーパーで買い物) যাবে।"
        )]
    },
    {
        "id": "L2305",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T11",
        "turns": [
            ("staff_m", "これは 子ども用の かぜ薬です。五歳から 十歳まで 飲めます。"),
            ("calm_f", "うちの子は 四歳なんですが、少し 少なく すれば 飲めますか。"),
            ("staff_m", "いいえ、五歳未満の お子さんは 飲めません。別の シロップが ありますよ。")
        ],
        "qs": [(
            "Listen to the conversation at a pharmacy.",
            "四歳の 子どもは この かぜ薬を 飲めますか。",
            ["飲めない", "少しなら 飲める", "夜だけ 飲める"],
            "hard",
            "এই ওষুধটি ৫ থেকে ১০ বছরের জন্য; ৫ বছরের কম (৪ বছর) বয়সী শিশু এটি খেতে পারবে না (飲めません)।"
        )]
    },
    {
        "id": "L2306",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a white ointment tube for skin rash on a pharmacy tray",
            "a white bottle of cough syrup on a shelf",
            "a pack of white face masks on a counter"
        ],
        "trap": "none",
        "turns": [
            ("young_m", "すみません、腕が かゆくて 赤く なって しまったんですが。"),
            ("staff_f", "虫に さされましたか。それなら、こちらの 塗り薬を つけて ください。一日 二回で いいですよ。")
        ],
        "qs": [(
            "Listen to the conversation at a pharmacy.",
            "男の人は どんな 薬を もらいますか。",
            ["腕に 塗る 薬", "飲む 薬", "目に さす 薬"],
            "easy",
            "হাত চুলকানো ও লাল হয়ে যাওয়ার জন্য লাগানোর মলম (塗り薬) দেওয়া হয়েছে।"
        )]
    },
    {
        "id": "L2307",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("staff_f", "お会計は 千二百円です。現金ですか、カードですか。"),
            ("young_f", "電子マネーは 使えますか。"),
            ("staff_f", "すみません、うちは 現金か クレジットカードだけに なるんです。"),
            ("young_f", "あ、そうですか。じゃあ、カードで お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a pharmacy.",
            "女の人は 何で お金を はらいますか。",
            ["クレジットカード", "電子マネー", "現金"],
            "medium",
            "ই-মানি চলে না বলে মেয়েটি ক্রেডিট কার্ডে (カードで) টাকা দিয়েছে।"
        )]
    },

    # --- BANK (L2308 - L2318) ---
    {
        "id": "L2308",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a Japanese bank passbook and a residence card on a bank counter",
            "a Japanese personal hanko stamp and a driver license on a desk",
            "a smartphone showing a banking app next to a credit card"
        ],
        "trap": "T1",
        "turns": [
            ("young_m", "すみません、新しい 口座を 作りたいんですが。"),
            ("staff_f", "はい、かしこまりました。在留カードと 印鑑を お持ちですか。"),
            ("young_m", "在留カードは ありますが、印鑑が ありません。サインでは だめですか。"),
            ("staff_f", "あ、サインでも 大丈夫ですよ。では、こちらの 紙に お名前を お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a bank.",
            "男の人は 口座を 作るために 何を 出しますか。",
            ["在留カード", "印鑑", "パスポート"],
            "hard",
            "হানকো (সিল) না থাকলেও সই দিয়ে কাজ চলবে, তাই ছেলেটি শুধু 在留カード (রেসিডেন্স কার্ড) দেখাবে।"
        )]
    },
    {
        "id": "L2309",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("young_f", "すみません、ATMで お金を 下ろしたいんですが、手数料は かかりますか。"),
            ("staff_m", "平日の 午前 八時四十五分から 午後 六時までは 無料ですよ。"),
            ("young_f", "今は 午後 四時ですね。じゃあ、無料ですね。"),
            ("staff_m", "はい。でも、土日と 祝日は 一日 百十円 かかりますから ご注意 ください。")
        ],
        "qs": [(
            "Listen to the conversation at a bank.",
            "女の人は 今 手数料を いくら はらいますか。",
            ["0円", "110円", "220円"],
            "hard",
            "সপ্তাহের দিনে বিকেল ৪টা (৬টার আগে) হওয়ায় কোনো ফি (手数料) লাগবে না, অর্থাৎ ০ ইয়েন।"
        )]
    },
    {
        "id": "L2310",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "bank_atm_screen",
        "trap": "none",
        "turns": [
            ("young_m", "あのう、国へ お金を 送りたいんですが、この ATMで できますか。"),
            ("staff_f", "海外への 送金は ATMでは できません。あちらの 三番窓口へ どうぞ。"),
            ("young_m", "わかりました。ありがとうございます。")
        ],
        "qs": [(
            "Listen to the conversation at a bank.",
            "男の人は これから どこへ 行きますか。",
            ["三番窓口", "ATM", "二階"],
            "easy",
            "বিদেশে টাকা পাঠানোর (海外への送金) কাজ ATM-এ হয় না, তাই ৩ নম্বর কাউন্টারে (三番窓口) যেতে হবে।"
        )]
    },
    {
        "id": "L2311",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_f", "すみません、キャッシュカードを なくして しまったんですが。"),
            ("staff_m", "えっ、いつ 気づきましたか。"),
            ("young_f", "きょうの 朝です。きのうの 夕方までは 財布に ありました。"),
            ("staff_m", "わかりました。すぐ カードを 止めますね。新しい カードは 一週間ぐらいで 家に 届きます。")
        ],
        "qs": [(
            "Listen to the conversation at a bank.",
            "新しい カードは どうやって もらいますか。",
            ["家に 届く", "銀行へ 取りに 来る", "きょう すぐ もらう"],
            "medium",
            "নতুন কার্ড প্রায় এক সপ্তাহের মধ্যে বাড়িতে পৌঁছে যাবে (家に届きます)।"
        )]
    },
    {
        "id": "L2312",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_m", "すみません、通帳が いっぱいに なったんですが。"),
            ("staff_f", "新しい 通帳を お作りしますね。あ、住所や 電話番号は 変わって いませんか。"),
            ("young_m", "実は 先月 引っ越しを したんです。きょう ついでに 住所も 変えられますか。"),
            ("staff_f", "はい、できますよ。では、新しい 住所が わかる 在留カードを お願いします。"),
            ("young_m", "あ…きょうは 在留カードを 家に 忘れて しまいました。"),
            ("staff_f", "そうですか。では、きょうは 新しい 通帳だけ 作って、住所の 変更は こんどに しましょう。")
        ],
        "qs": [(
            "Listen to the conversation at a bank.",
            "男の人は きょう 銀行で 何を しますか。",
            ["新しい 通帳だけ 作る", "新しい 通帳を 作って、住所も 変える", "住所だけ 変える"],
            "hard",
            "ঠিকানাও বদলাতে চেয়েছিল, কিন্তু রেসিডেন্স কার্ড বাড়িতে ভুলে আসায় আজ শুধু নতুন পাসবুক (新しい通帳だけ) বানাবে।"
        )]
    },
    {
        "id": "L2313",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a Japanese bank transfer slip filled out with a blue pen on a desk",
            "a stack of Japanese 1000-yen banknotes at a teller window",
            "a coin sorting tray with 100-yen and 500-yen coins"
        ],
        "trap": "T2",
        "turns": [
            ("staff_m", "お振り込みですね。金額は いくらですか。"),
            ("young_f", "えーと、三万円です。"),
            ("staff_m", "はい、三万円ですね。手数料が 四百四十円 かかりますが、よろしいですか。"),
            ("young_f", "はい、お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a bank.",
            "女の人は 全部で いくら 出しますか。",
            ["30,440円", "30,000円", "34,400円"],
            "hard",
            "৩০,০০০ ইয়েন পাঠাতে + ৪৪০ ইয়েন ফি = মোট ৩০,৪৪০ ইয়েন।"
        )]
    },
    {
        "id": "L2314",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_m", "すみません、きょう ドルを 円に 変えたいんですが。"),
            ("staff_f", "すみません、外貨両替は 午後 三時までなんです。今 三時十五分ですので…"),
            ("young_m", "あ、そうなんですか。じゃあ、あした 来ます。何時から ですか。"),
            ("staff_f", "平日の 午前 九時から 午後 三時までです。")
        ],
        "qs": [(
            "Listen to the conversation at a bank.",
            "男の人は どうして 両替が できませんか。",
            ["時間が 過ぎたから", "パスポートが ないから", "ドルが 足りないから"],
            "medium",
            "বৈদেশিক মুদ্রা বিনিময় (外貨両替) দুপুর ৩টা পর্যন্ত, এখন ৩টা ১৫ বেজে যাওয়ায় করা যাবে না।"
        )]
    },
    {
        "id": "L2315",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_m", "暗証番号を 三回 まちがえると、カードが 使えなく なります。"),
            ("young_f", "あ、さっき ATMで 二回 まちがえて しまって、こわく なったんです。"),
            ("staff_m", "よく 来て くださいましたね。こちらで 番号を 変えることが できますよ。"),
            ("young_f", "ほんとうですか。誕生日でも いいですか。"),
            ("staff_m", "いいえ、誕生日や 電話番号は 危ないですから だめです。別の 四桁の 数字に してください。")
        ],
        "qs": [
            (
                "Listen to the conversation at a bank.",
                "女の人は 何回 暗証番号を まちがえましたか。",
                ["二回", "三回", "一回"],
                "hard",
                "মেয়েটি বলেছে ATM-এ দুইবার (二回) ভুল পাসওয়ার্ড দিয়ে ভয় পেয়ে কাউন্টারে এসেছে।"
            ),
            (
                "Listen to the conversation again.",
                "どんな 番号に しては いけませんか。",
                ["誕生日", "好きな 数字", "ランダムな 数字"],
                "medium",
                "জন্মদিন (誕生日) বা ফোন নম্বর পিন হিসেবে ব্যবহার করা বিপজ্জনক তাই নিষেধ।"
            )
        ]
    },
    {
        "id": "L2316",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_m", "あのう、引っ越しをしたので、銀行の 住所を 変えたいんですが。"),
            ("staff_f", "はい。新しい 住所が 書いてある 在留カードか 運転免許証を お持ちですか。"),
            ("young_m", "免許証は 持って いませんが、在留カードなら あります。あと、通帳も いりますか。"),
            ("staff_f", "いいえ、通帳は いりません。その カードと こちらの 紙を お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a bank.",
            "男の人は 住所を 変えるのに 何を 見せますか。",
            ["在留カード", "運転免許証", "通帳"],
            "medium",
            "ড্রাইভিং লাইসেন্স নেই এবং পাসবুক লাগবে না; নতুন ঠিকানা লেখা রেসিডেন্স কার্ড (在留カード) দেখাবে।"
        )]
    },
    {
        "id": "L2317",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a yellow numbered waiting ticket showing number 24 in a bank",
            "a bank teller counter with a sign saying Number 2",
            "a small leaflet about bank savings accounts"
        ],
        "trap": "T7",
        "turns": [
            ("staff_f", "すみません、番号札を お取りに なりましたか。"),
            ("young_f", "あ、まだです。どれを 押せば いいですか。"),
            ("staff_f", "振り込みなら 真ん中の 緑の ボタンです。左の 青いのは 口座を 作る 方用ですよ。"),
            ("young_f", "振り込みなので、緑ですね。")
        ],
        "qs": [(
            "Listen to the conversation at a bank.",
            "女の人は どの ボタンを 押しますか。",
            ["真ん中の 緑の ボタン", "左の 青い ボタン", "右の 赤い ボタン"],
            "medium",
            "টাকা ট্রান্সফার (振り込み) করার জন্য মাঝখানের সবুজ বোতাম (真ん中の緑のボタン) চাপতে হবে।"
        )]
    },
    {
        "id": "L2318",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T8",
        "turns": [
            ("young_m", "すみません、一万円札を 千円札 十枚に 変えたいんですが。"),
            ("staff_m", "はい、両替ですね。ATMでも できますが、窓口だと 五十枚までは 無料ですよ。"),
            ("young_m", "あ、十枚なので 無料ですね。お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a bank.",
            "男の人は どう なりますか。",
            ["無料で 千円札を 十枚 もらう", "手数料を はらう", "ATMへ 行く"],
            "medium",
            "কাউন্টারে ৫০টি পর্যন্ত নোট ভাঙানো ফ্রি, তাই ছেলেটি বিনা ফিতে ১০টি ১০০০ ইয়েনের নোট পাবে।"
        )]
    },

    # --- POST OFFICE (L2319 - L2328) ---
    {
        "id": "L2319",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a brown cardboard parcel box being weighed on a post office scale",
            "a thin white envelope with an airmail sticker",
            "a sheet of colorful Japanese 85-yen postage stamps"
        ],
        "trap": "T1",
        "turns": [
            ("young_f", "すみません、この 荷物を 国へ 送りたいんですが。"),
            ("staff_m", "はい、どちらの 国ですか。"),
            ("young_f", "ベトナムです。船便と 航空便、どちらが 安いですか。"),
            ("staff_m", "船便の ほうが ずっと 安いですが、二か月ぐらい かかります。航空便なら 一週間ですよ。"),
            ("young_f", "二か月は 長いですね…じゃあ、高いけど 航空便に します。")
        ],
        "qs": [(
            "Listen to the conversation at a post office.",
            "女の人は どうやって 荷物を 送りますか。",
            ["航空便で 送る", "船便で 送る", "送るのを やめる"],
            "hard",
            "জাহাজে (船便) সস্তা হলেও ২ মাস লাগে, তাই দাম বেশি হলেও মেয়েটি বিমানে (航空便) পাঠাবে।"
        )]
    },
    {
        "id": "L2320",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "redelivery_notice_slip",
        "trap": "T2",
        "turns": [
            ("young_m", "すみません、きのう 留守の あいだに この 紙が 入っていたんですが。"),
            ("staff_f", "あ、不在票ですね。お荷物、こちらに ありますよ。"),
            ("young_m", "今 もらえますか。"),
            ("staff_f", "はい、身分証明書を 見せて ください。運転免許証や 在留カードは ありますか。"),
            ("young_m", "在留カードが あります。どうぞ。")
        ],
        "qs": [(
            "Listen to the conversation at a post office.",
            "男の人は 荷物を もらうために 何を 見せますか。",
            ["在留カード", "運転免許証", "保険証"],
            "easy",
            "অ্যাবসেন্ট নোটিশ (不在票) নিয়ে এসে পার্সেল নিতে ছেলেটি 在留カード দেখিয়েছে।"
        )]
    },
    {
        "id": "L2321",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_f", "すみません、この 手紙を あしたの 午前中までに 東京へ 届けたいんですが。"),
            ("staff_m", "普通郵便だと あさってに なりますね。速達なら あした 届きますよ。"),
            ("young_f", "じゃあ、速達で お願いします。"),
            ("staff_m", "はい、普通の 料金に 三百円 プラスに なります。")
        ],
        "qs": [(
            "Listen to the conversation at a post office.",
            "女の人は どうして 速達に しますか。",
            ["あした 届けたいから", "安いから", "安全だから"],
            "medium",
            "সাধারণ ডাকে পরশু পৌঁছাবে, কিন্তু মেয়েটি আগামীকালই (あした) পৌঁছাতে চায় তাই এক্সপ্রেস (速達) করবে।"
        )]
    },
    {
        "id": "L2322",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_m", "すみません、ハガキを 五枚 ください。"),
            ("staff_f", "はい、五枚ですね。四百二十五円です。"),
            ("young_m", "あ、それと、この 箱の 中に 電池が 入っているんですが、飛行機で 送れますか。"),
            ("staff_f", "あ、リチウム電池ですか。電池だけは 送れないんです。取り出して ください。")
        ],
        "qs": [(
            "Listen to the conversation at a post office.",
            "箱の 中から 何を 取り出さなければ なりませんか。",
            ["電池", "ハガキ", "服"],
            "medium",
            "লিথিয়াম ব্যাটারি (電池) বিমানে পাঠানো যায় না, তাই বাক্স থেকে বের করতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2323",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a red Japanese postbox on a street corner with two mail slots",
            "a post office counter with a weighing scale",
            "a delivery truck parked outside an apartment building"
        ],
        "trap": "T7",
        "turns": [
            ("young_f", "すみません、ポストに 入れたいんですが、どちらの 口に 入れますか。"),
            ("staff_m", "普通の手紙と ハガキは 左側です。速達と 外国行きは 右側に 入れて ください。"),
            ("young_f", "これは 普通の ハガキだから、左ですね。")
        ],
        "qs": [(
            "Listen to the conversation near a postbox.",
            "女の人は どちらの 口に ハガキを 入れますか。",
            ["左側", "右側", "どちらでも いい"],
            "easy",
            "সাধারণ পোস্টকার্ড (普通のハガキ) বাম দিকের স্লটে (左側) ফেলতে হবে।"
        )]
    },
    {
        "id": "L2324",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_f", "ゆうパックですね。重さは 三キロですので、千百円です。"),
            ("young_m", "あしたの 午後に 着きますか。"),
            ("staff_f", "大阪まででしたら、あしたの 午後に 届きますよ。時間の 指定は ありますか。"),
            ("young_m", "えーと、午後 二時から 四時の あいだで お願いします。"),
            ("staff_f", "かしこまりました。なかに 割れ物は 入っていますか。"),
            ("young_m", "コップは 入れて いませんが、お皿が 二枚 入っています。あと、本も 一冊。"),
            ("staff_f", "お皿ですね。それなら 「われもの注意」の シールを 貼りますね。")
        ],
        "qs": [
            (
                "Listen to the conversation at a post office.",
                "荷物は いつ 届きますか。",
                ["あしたの 午後2時から 4時", "あしたの 午前中", "あさっての 午後"],
                "hard",
                "আগামীকাল দুপুর ২টা থেকে ৪টার মধ্যে (あしたの午後二時から四時) পৌঁছাবে।"
            ),
            (
                "Listen to the conversation again.",
                "どうして 箱に 「われもの注意」の シールを 貼りますか。",
                ["お皿が 入っているから", "コップが 入っているから", "本が 入っているから"],
                "hard",
                "বাক্সে কাপ নেই তবে ভঙ্গুর জিনিস হিসেবে ২টি প্লেট (お皿) থাকায় 'ভঙ্গুর সতর্কতা' স্টিকার লাগানো হচ্ছে।"
            )
        ]
    },
    {
        "id": "L2325",
        "sfx": "none",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("young_f", "すみません、大切な 書類を 送りたいんですが、届いたか どうか わかりますか。"),
            ("staff_m", "それなら 書留が いいですよ。相手に 渡した 記録が 残ります。"),
            ("young_f", "じゃあ、書留で お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a post office.",
            "女の人は どうして 書留に しますか。",
            ["届いたか わかるから", "一番 安いから", "箱が 無料だから"],
            "medium",
            "গুরুত্বপূর্ণ কাগজপত্র (大切な書類) পৌঁছাল কিনা তা জানার রেকর্ড থাকে বলে রেজিস্টার্ড মেইল (書留) করছে।"
        )]
    },
    {
        "id": "L2326",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_m", "すみません、この 荷物、家まで 取りに 来て もらえますか。"),
            ("staff_f", "はい、集荷ですね。お電話か インターネットで 申し込めますよ。"),
            ("young_m", "きょうの 夕方に 来て ほしいんですが。"),
            ("staff_f", "午後 三時までに 申し込めば、きょうの 夕方に 行けますよ。今 二時ですから 急いで くださいね。")
        ],
        "qs": [(
            "Listen to the conversation at a post office.",
            "きょうの 夕方に 来て もらうには 何時までに 申し込みますか。",
            ["午後 3時まで", "午後 2時まで", "午後 5時まで"],
            "hard",
            "বিকেল ৩টার মধ্যে (午後三時までに) আবেদন করলে আজ বিকেলেই পার্সেল নিতে আসবে।"
        )]
    },
    {
        "id": "L2327",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a blue Japanese postal shipping slip for prepaid delivery on a counter",
            "a red Japanese postal shipping slip for cash-on-delivery on a counter",
            "a white Japanese postal document envelope slip on a counter"
        ],
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、この 荷物に 貼る 伝票を ください。"),
            ("staff_m", "はい。青いのは 元払い、赤いのは 着払いです。白いのは 書類用ですよ。"),
            ("young_f", "えーと、私が はらうつもりでしたが、友だちが 自分で はらうと 言っていました。"),
            ("staff_m", "それなら、受け取る 人が はらう 赤い 伝票ですね。"),
            ("young_f", "あ、でも やっぱり プレゼントなので、私が はらいます。青いほうを ください。"),
            ("staff_m", "わかりました。では、青い 伝票に ご住所と お名前を 書いて ください。")
        ],
        "qs": [(
            "Listen to the conversation at a post office.",
            "女の人は どの 伝票を もらいますか。",
            ["青い 伝票", "赤い 伝票", "白い 伝票"],
            "hard",
            "মাঝখানে প্রাপক ভাড়া দেবে ভেবে লাল স্লিপের কথা উঠলেও, উপহার বলে শেষ পর্যন্ত নিজেই ভাড়া দেবে—তাই নীল স্লিপ (青い伝票) নিচ্ছে।"
        )]
    },
    {
        "id": "L2328",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T9",
        "turns": [
            ("young_m", "すみません、郵便局の 窓口は 土曜日も 開いていますか。"),
            ("staff_f", "小さい 郵便局は 土日 休みですが、駅の まえの 大きい 郵便局なら 土曜日も 開いていますよ。"),
            ("young_m", "何時まで ですか。"),
            ("staff_f", "土曜日は 夕方 五時までです。")
        ],
        "qs": [(
            "Listen to the conversation at a post office.",
            "土曜日に 開いているのは どの 郵便局ですか。",
            ["駅の まえの 大きい 郵便局", "すべての 郵便局", "小さい 郵便局"],
            "hard",
            "ছোট পোস্ট অফিস শনি-রবি বন্ধ, তবে স্টেশনের সামনের বড় পোস্ট অফিস (駅のまえの大きい郵便局) শনিবার বিকেল ৫টা পর্যন্ত খোলা থাকে।"
        )]
    },

    # --- CITY HALL (L2329 - L2341) ---
    {
        "id": "L2329",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a Japanese resident certificate document on a city hall counter",
            "a pink My Number card inside a clear plastic sleeve",
            "a small garbage sorting calendar brochure on a table"
        ],
        "trap": "T1",
        "turns": [
            ("young_m", "すみません、アルバイト先に 出すので、住民票が 一通 ほしいんですが。"),
            ("staff_f", "はい、住民票ですね。マイナンバーは 載せますか。"),
            ("young_m", "えっ、どうすれば いいですか。"),
            ("staff_f", "会社から 特に 言われて いなければ、載せない ほうが 安心ですよ。"),
            ("young_m", "そうですか。じゃあ、マイナンバーなしで お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "男の人は どんな 住民票を もらいますか。",
            ["マイナンバーが ない 住民票", "マイナンバーが 載っている 住民票", "住民票は もらわない"],
            "hard",
            "কোম্পানি থেকে বিশেষভাবে না বললে মাই নম্বর না দেওয়াই নিরাপদ, তাই ছেলেটি মাই নম্বর ছাড়া 住民票 নেবে।"
        )]
    },
    {
        "id": "L2330",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("young_f", "すみません、先週 この 町に 引っ越して 来たんですが。"),
            ("staff_m", "ようこそ。転入届ですね。前の 町の 転出証明書は お持ちですか。"),
            ("young_f", "はい、これです。それと、在留カードも あります。"),
            ("staff_m", "ありがとうございます。引っ越しから 十四日以内ですので、きょう 手続きが できますよ。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "引っ越してから 何日以内に 市役所へ 行かなければ なりませんか。",
            ["14日以内", "7日以内", "30日以内"],
            "hard",
            "বাসা বদলের ১৪ দিনের মধ্যে (十四日以内) সিটি হলে গিয়ে ঠিকানা নিবন্ধন করতে হয়।"
        )]
    },
    {
        "id": "L2331",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "garbage_collection_calendar",
        "trap": "T3",
        "turns": [
            ("young_m", "すみません、この 町の ごみの 出し方を 教えて ください。"),
            ("staff_f", "はい、こちらの カレンダーを どうぞ。燃える ごみは 月曜日と 木曜日の 朝 八時までに 出してください。"),
            ("young_m", "ペットボトルや かんは いつですか。"),
            ("staff_f", "資源ごみは 水曜日ですよ。あ、前の 日の 夜に 出しては いけません。")
        ],
        "qs": [
            (
                "Listen to the conversation at city hall.",
                "燃える ごみは いつ 出しますか。",
                ["月曜日と 木曜日の 朝", "水曜日の 朝", "月曜日と 水曜日の 夜"],
                "medium",
                "পোড়ানোর যোগ্য ময়লা (燃えるごみ) সোম ও বৃহস্পতিবার সকাল ৮টার মধ্যে (月曜日と木曜日の朝) ফেলতে হবে।"
            ),
            (
                "Listen to the conversation again.",
                "ごみを 出すとき、何を しては いけませんか。",
                ["前の 日の 夜に 出すこと", "朝 八時までに 出すこと", "カレンダーを 見ること"],
                "medium",
                "আগের দিন রাতে ময়লা বাইরে ফেলা (前の日の夜に出しては) নিষেধ।"
            )
        ]
    },
    {
        "id": "L2332",
        "sfx": "none",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("young_f", "すみません、市役所は 平日の 何時まで 開いていますか。"),
            ("staff_m", "五時十五分までです。でも、第二土曜日だけは 午前中も 開いていますよ。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "市役所は 土曜日に 開いている ことが ありますか。",
            ["第二土曜日の 午前だけ ある", "毎週 土曜日 開いている", "土曜日は 一度も 開いていない"],
            "medium",
            "শুধুমাত্র মাসের দ্বিতীয় শনিবার (第二土曜日) সকালবেলা সিটি হল খোলা থাকে।"
        )]
    },
    {
        "id": "L2333",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a person filling out a moving-in form at a city hall writing desk",
            "a person waiting in front of a train ticket gate",
            "a person riding a bicycle with a helmet"
        ],
        "trap": "T7",
        "turns": [
            ("staff_f", "住民票を ほしい 方は、あちらの 台に ある 緑の 紙に 書いて ください。"),
            ("young_m", "あ、これですね。青い 紙も ありますが、これは 何ですか。"),
            ("staff_f", "青い 紙は 引っ越しの 届出用です。きょうは 住民票だけですね。"),
            ("young_m", "はい、そうです。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "男の人は 何色の 紙に 書きますか。",
            ["緑の 紙", "青い 紙", "白い 紙"],
            "easy",
            "주민표(住民票) নেওয়ার জন্য সবুজ কাগজে (緑の紙) লিখতে হবে।"
        )]
    },
    {
        "id": "L2334",
        "sfx": "none",
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("young_f", "すみません、この 町に 住み始めたばかりで、自転車を 置く 場所を 探しているんですが。"),
            ("staff_m", "駅の まわりの 駐輪場ですね。二階の 五番窓口で 申し込めますよ。"),
            ("young_f", "ありがとうございます。あ、もう 十二時ですね。市役所の 食堂は おいしいですか。"),
            ("staff_m", "ええ、安くて おいしいですよ。でも、五番窓口は 十二時半から 一時まで 昼休みですから、その まえに 行って くださいね。"),
            ("young_f", "あ、そうなんですか！じゃあ、すぐ 行きます。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "女の人は まず どこへ 行きますか。",
            ["二階の 五番窓口", "市役所の 食堂", "駅の 駐輪場"],
            "medium",
            "সাড়ে ১২টা থেকে ১টা পর্যন্ত লাঞ্চ ব্রেক থাকায় ক্যান্টিনের আগে দোতলার ৫ নম্বর কাউন্টারে (二階の五番窓口) যাচ্ছে।"
        )]
    },
    {
        "id": "L2335",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_m", "すみません、友だちの 住民票を 代わりに 取りたいんですが。"),
            ("staff_f", "ご友人ですか。その 方の 委任状と、あなたの 身分証明書が 必要です。"),
            ("young_m", "あ、委任状は 持って いません。"),
            ("staff_f", "それでは お渡しできません。お友だちに 書いて もらって ください。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "男の人は どうして 友だちの 住民票を 取れませんか。",
            ["委任状が ないから", "身分証明書が ないから", "お金が 足りないから"],
            "hard",
            "বন্ধুর হয়ে ডকুমেন্ট তুলতে হলে বন্ধুর স্বাক্ষরিত অনুমতিপত্র (委任状) লাগে, যা ছেলেটির কাছে নেই।"
        )]
    },
    {
        "id": "L2336",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("young_f", "すみません、マイナンバーカードを 作りたいんですが。"),
            ("staff_m", "はい、まず 申請書を 出します。スマートフォンでも 郵送でも できますよ。"),
            ("young_f", "写真が 必要ですよね。駅の 写真機で 撮って きましょうか。"),
            ("staff_m", "きょう こちらの 四番窓口なら 無料で 写真を 撮って、その 場で 申請も できますよ。"),
            ("young_f", "ほんとうですか。でも、今 混んで いますか。"),
            ("staff_m", "いいえ、すぐ できますよ。じゃあ、四番窓口へ どうぞ。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "女の人は どうやって 申請しますか。",
            ["市役所の 四番窓口で 写真を 撮って 申請する", "駅の 写真機で 撮ってから 郵送する", "自分で スマホで 撮って 申請する"],
            "hard",
            "স্টেশনের ফটো বুথ বা স্মার্টফোনের বদলে ৪ নম্বর কাউন্টারে ফ্রিতে ছবি তুলে সরাসরি আবেদন (四番窓口で申請) করার সিদ্ধান্ত নিয়েছে।"
        )]
    },
    {
        "id": "L2337",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a large wooden table and a broken chair placed in a bulky waste pickup area",
            "a bundle of old newspapers tied with string on a sidewalk",
            "a clear plastic bag full of empty plastic bottles"
        ],
        "trap": "T4",
        "turns": [
            ("young_m", "すみません、古い 机と いすを 捨てたいんですが、普通の ごみで 出せますか。"),
            ("staff_f", "大きい ものは 粗大ごみです。まず 電話で 予約して、コンビニで シールを 買って 貼って ください。"),
            ("young_m", "シールは どこに 売っていますか。"),
            ("staff_f", "この 近くの コンビニなら どこでも 買えますよ。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "古い 机を 捨てる まえに、コンビニで 何を 買いますか。",
            ["粗大ごみの シール", "大きい ごみ袋", "ひも"],
            "medium",
            "বড় আসবাবপত্র (粗大ごみ) ফেলার আগে ফোন করে বুকিং দিয়ে কনভিনিয়েন্স স্টোর থেকে স্টিকার (シール) কিনে লাগাতে হবে।"
        )]
    },
    {
        "id": "L2338",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T10",
        "turns": [
            ("young_f", "すみません、日本語教室に 参加したいんですが。"),
            ("staff_m", "市役所の 日本語教室ですね。毎週 日曜日の 午前 十時から 十二時までです。"),
            ("young_f", "いくらですか。"),
            ("staff_m", "参加費は 無料ですが、テキスト代だけ 千円 かかります。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "日本語教室に 行くとき、お金は いくらかかりますか。",
            ["テキスト代の 1,000円だけ", "毎週 1,000円", "まったく かからない"],
            "medium",
            "ক্লাস ফি ফ্রি হলেও শুধু বইয়ের দাম বাবদ ১,০০০ ইয়েন (テキスト代だけ千円) লাগবে।"
        )]
    },
    {
        "id": "L2339",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "evacuation_shelter_map",
        "trap": "none",
        "turns": [
            ("staff_f", "もし 大きい 地震が 来たら、この 地図の 緑の マークの 場所へ 逃げて ください。"),
            ("young_m", "緑の マーク…あ、東小学校ですね。"),
            ("staff_f", "はい。おうちの 近くに ある 避難所を 家族で 確認して おいて くださいね。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "大きい 地震の とき、どこへ 逃げますか。",
            ["東小学校", "市役所", "駅"],
            "easy",
            "মানচিত্রের সবুজ চিহ্ন অর্থাৎ হিগাশি এলিমেন্টারি স্কুলে (東小学校) আশ্রয় নিতে হবে।"
        )]
    },
    {
        "id": "L2340",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T5",
        "turns": [
            ("young_m", "すみません、印鑑登録を したいんですが。"),
            ("staff_m", "はい。お持ちの 印鑑を 見せて いただけますか。"),
            ("young_m", "これです。百円ショップで 買いました。"),
            ("staff_m", "あ、すみません。ゴムの 印鑑や シャチハタは 登録できないんです。木や 石の 印鑑を お持ちください。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "どうして 男の人の 印鑑は 登録できませんか。",
            ["ゴムの 印鑑だから", "大きすぎるから", "名前が 違うから"],
            "hard",
            "রাবারের সিল বা শচিহাতা (ゴムの印鑑やシャチハタ) রেজিস্ট্রেশন করা যায় না, কাঠ বা পাথরের সিল লাগে।"
        )]
    },
    {
        "id": "L2341",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、来月 別の 町へ 引っ越します。"),
            ("staff_f", "では、転出届を 出して くださいね。引っ越す 十四日まえから 手続きできます。"),
            ("young_f", "きょう 出せますか。来月の 十日に 引っ越します。"),
            ("staff_f", "きょうは 二十日ですから…もう少しですね。二十七日から できますよ。")
        ],
        "qs": [
            (
                "Listen to the conversation at city hall.",
                "女の人は きょう 転出届を 出せますか。",
                ["出せない", "出せる", "わからない"],
                "hard",
                "বাসা বদলের ১৪ দিন আগে থেকে আবেদন করা যায়; আজ ২০ তারিখ হওয়ায় ২৭ তারিখের আগে আবেদন করা যাবে না।"
            ),
            (
                "Listen to the conversation again.",
                "女の人は いつ 引っ越しますか。",
                ["来月の 10日", "今月の 27日", "今月の 20日"],
                "medium",
                "মেয়েটি বলেছে 来月の十日に引っ越します (আগামী মাসের ১০ তারিখে বাসা বদলাবে)।"
            )
        ]
    },

    # --- TAX & INSURANCE (L2342 - L2351) ---
    {
        "id": "L2342",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "tax_payment_slip",
        "trap": "T2",
        "turns": [
            ("young_m", "すみません、家へ 住民税の 紙が 届いたんですが、どこで はらいますか。"),
            ("staff_f", "その 納付書を 持って、コンビニか 銀行へ 行って ください。"),
            ("young_m", "市役所でも はらえますか。"),
            ("staff_f", "ええ、あちらの 一番窓口でも はらえますよ。でも、コンビニの ほうが 二十四時間 できて 便利ですね。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "住民税は どこで はらうことが できますか。",
            ["コンビニ、銀行、市役所", "市役所だけ", "郵便局だけ"],
            "medium",
            "ট্যাক্সের স্লিপ (納付書) নিয়ে কনভিনিয়েন্স স্টোর, ব্যাংক এবং সিটি হল—তিন জায়গাতেই টাকা দেওয়া যায়।"
        )]
    },
    {
        "id": "L2343",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_f", "すみません、会社を 辞めたんですが、健康保険は どうなりますか。"),
            ("staff_m", "前の 会社の 保険証を 返して、市役所で 国民健康保険に 入る 手続きを してください。"),
            ("young_f", "いつまでに すれば いいですか。"),
            ("staff_m", "辞めた 次の 日から 十四日以内に 来て ください。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "会社を 辞めた あと、女の人は 何を しますか。",
            ["国民健康保険に 入る", "前の 保険証を 使い続ける", "何もしなくて いい"],
            "medium",
            "চাকরি ছাড়ার পর আগের কার্ড ফেরত দিয়ে ১৪ দিনের মধ্যে সিটি হলে ন্যাশনাল হেলথ ইন্স্যুরেন্সে (国民健康保険) নাম লেখাতে হবে।"
        )]
    },
    {
        "id": "L2344",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a Japanese pension handbook and a notice letter on a wooden table",
            "a stack of train IC cards on a desk",
            "a hospital prescription paper next to a bottle of water"
        ],
        "trap": "none",
        "turns": [
            ("young_m", "すみません、年金の 手紙が 来たんですが、学生も はらわなければ なりませんか。"),
            ("staff_f", "二十歳を 過ぎたら みんな 入ります。でも、学生で お金が 少ない ときは、はらうのを 待って もらう 手続きが できますよ。"),
            ("young_m", "あ、学生納付特例ですね。ここで できますか。"),
            ("staff_f", "はい、学生証を 見せて ください。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "学生が 年金を はらうのを 待って もらうには、何を 見せますか。",
            ["学生証", "パスポート", "通帳"],
            "easy",
            "ছাত্রদের পেনশন পেমেন্ট স্থগিতের আবেদনের জন্য স্টুডেন্ট আইডি (学生証) দেখাতে হবে।"
        )]
    },
    {
        "id": "L2345",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("young_f", "すみません、健康保険の お金を はらうのを 忘れて しまって…"),
            ("staff_m", "先月分ですね。もう 期限が 過ぎていますから、コンビニでは はらえません。"),
            ("young_f", "えっ、じゃあ どうすれば いいですか。"),
            ("staff_m", "きょう ここで はらうか、新しい 紙を 送りますから 銀行で はらって ください。"),
            ("young_f", "今 お金を 持って いますから、きょう ここで はらいます。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "女の人は どうやって 保険の お金を はらいますか。",
            ["きょう 市役所で はらう", "コンビニで はらう", "あとで 銀行で はらう"],
            "hard",
            "সময়সীমা পার হওয়ায় কনভিনিতে দেওয়া যাবে না, তাই মেয়েটি আজই সিটি হলে টাকা দিয়ে দেবে।"
        )]
    },
    {
        "id": "L2346",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T8",
        "turns": [
            ("young_m", "あのう、国に いる 両親に お金を 送っているんですが、税金が 安く なりますか。"),
            ("staff_f", "はい、生活費を 送っている 証明が あれば、安くなる ことが あります。"),
            ("young_m", "どんな 証明が 必要ですか。"),
            ("staff_f", "銀行で 送金した ときの 控えと、ご両親との 関係が わかる 書類です。")
        ],
        "qs": [(
            "Listen to the conversation at a tax office.",
            "税金を 安く するために 必要な ものは 何ですか。",
            ["送金の 控えと 家族の 書類", "パスポートだけ", "会社の 契約書"],
            "hard",
            "ট্যাক্স কমানোর (扶養控除) জন্য ব্যাংকে টাকা পাঠানোর রসিদ এবং বাবা-মায়ের সাথে সম্পর্কের প্রমাণপত্র লাগে।"
        )]
    },
    {
        "id": "L2347",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、毎月 銀行から 保険料を 自動で 引き落とす ことは できますか。"),
            ("staff_m", "はい、できますよ。銀行の 通帳と 印鑑を お持ちですか。"),
            ("young_f", "あ、通帳は ありますが、印鑑は 家です。クレジットカードなら ありますが。"),
            ("staff_m", "クレジットカードでは できませんが、キャッシュカードが あれば 印鑑が なくても こちらの 機械で すぐ できますよ。"),
            ("young_f", "よかったです。キャッシュカードなら 財布に あります。"),
            ("staff_m", "では、その カードと 通帳を 使って 手続きしましょう。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "女の人は 何を 使って 手続きを しますか。",
            ["キャッシュカードと 通帳", "印鑑と 通帳", "クレジットカード"],
            "hard",
            "সিল বাড়িতে থাকায় ও ক্রেডিট কার্ড দিয়ে করা যায় না বলে ক্যাশ কার্ড এবং পাসবুক (キャッシュカードと通帳) দিয়ে প্রক্রিয়া করবে।"
        )]
    },
    {
        "id": "L2348",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_m", "すみません、病院で 十万円も はらったんですが、少し 戻って 来ますか。"),
            ("staff_f", "高額療養費ですね。一か月に はらった 医療費が 高い とき、あとで 戻って 来る 制度です。"),
            ("young_m", "薬局の お金も 入りますか。"),
            ("staff_f", "はい、入ります。でも、入院した ときの ごはん代や 個室代は 入りません。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "戻って 来る お金の 計算に 入らない ものは どれですか。",
            ["入院の ごはん代", "病院の 治療費", "薬局の 薬代"],
            "hard",
            "হাসপাতাল ও ফার্মেসির খরচ গণনা করা হলেও হাসপাতালে ভর্তির খাবারের খরচ (入院のごはん代) ও প্রাইভেট রুমের ভাড়া বাদ যায়।"
        )]
    },
    {
        "id": "L2349",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a Japanese white tax withholding slip document on an office desk",
            "a Japanese train commuter pass inside a card holder",
            "a receipt from a supermarket on a kitchen counter"
        ],
        "trap": "none",
        "turns": [
            ("manager_m", "ラマンさん、これが 去年の 源泉徴収票です。"),
            ("young_m", "ありがとうございます。これは 大切ですか。"),
            ("manager_m", "ええ、ビザの 更新や 税金の 手続きで 使いますから、なくさないで くださいね。")
        ],
        "qs": [(
            "Listen to the manager at work.",
            "源泉徴収票は 何の ときに 使いますか。",
            ["ビザの 更新の とき", "病院へ 行く とき", "定期券を 買う とき"],
            "easy",
            "ইনকাম ও ট্যাক্সের কাগজ (源泉徴収票) ভিসা রিনিউ (ビザの更新) এবং ট্যাক্সের কাজে লাগে।"
        )]
    },
    {
        "id": "L2350",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("young_f", "すみません、今年の 課税証明書が ほしいんですが。"),
            ("staff_f", "今年の 分は 六月から 出せるように なります。今は 五月ですから、去年の 分しか 出せません。"),
            ("young_f", "そうですか。じゃあ、六月に なったら また 来ます。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "女の人は いつ 今年の 課税証明書を もらえますか。",
            ["来月（六月）", "今月（五月）", "来年"],
            "medium",
            "এখন মে মাস, চলতি বছরের ট্যাক্স সার্টিফিকেট (課税証明書) আগামী মাস অর্থাৎ জুন থেকে (六月から) পাওয়া যাবে।"
        )]
    },
    {
        "id": "L2351",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T9",
        "turns": [
            ("young_m", "すみません、保険証を なくして しまったんですが、病院へ 行けますか。"),
            ("staff_m", "保険証が ないと、病院で 全部 じぶんで はらうことに なりますよ。すぐ 再発行しましょう。"),
            ("young_m", "きょう もらえますか。"),
            ("staff_m", "在留カードが あれば、きょう この 場で 新しいのを お渡しできます。")
        ],
        "qs": [(
            "Listen to the conversation at city hall.",
            "保険証が ない まま 病院へ 行くと、どう なりますか。",
            ["全部 じぶんで はらう", "病院に 入れない", "無料で 診て もらえる"],
            "medium",
            "হেলথ ইন্স্যুরেন্স কার্ড না থাকলে হাসপাতালে পুরো টাকা নিজে দিতে হবে (全部じぶんで はらう)।"
        )]
    },

    # --- RESIDENCE CARD (L2352 - L2362) ---
    {
        "id": "L2352",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a Japanese residence card showing photo and address fields on a desk",
            "a Japanese driver license on a wooden counter",
            "a student ID card with a blue lanyard"
        ],
        "trap": "none",
        "turns": [
            ("staff_f", "日本では、在留カードは いつも 持って 歩かなければ なりません。"),
            ("young_m", "えっ、近くの コンビニへ 行く ときも ですか。"),
            ("staff_f", "はい。コピーは だめですから、かならず 本物を 持って くださいね。")
        ],
        "qs": [(
            "Listen to the explanation.",
            "在留カードに ついて 正しいのは どれですか。",
            ["いつも 本物を 持って 歩く", "コピーでも 大丈夫", "遠くへ 行く ときだけ 持つ"],
            "easy",
            "কপি নয়, সবসময় আসল রেসিডেন্স কার্ড (本物) সাথে নিয়ে চলাফেরা করতে হয়।"
        )]
    },
    {
        "id": "L2353",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、きのう 在留カードを 落として しまったんです。"),
            ("staff_m", "それは 大変ですね。まず 警察へ 行って、届出を 出しましたか。"),
            ("young_f", "いいえ、まだです。すぐ 出入国在留管理局へ 来ました。市役所にも 行ったほうが いいですか。"),
            ("staff_m", "いいえ、市役所は いりません。先に 警察で 遺失届の 証明書を もらって ください。"),
            ("young_f", "それから また ここへ 来るんですね。"),
            ("staff_m", "はい、なくした 日から 十四日以内に ここで 再発行して ください。")
        ],
        "qs": [(
            "Listen to the conversation at the immigration bureau.",
            "女の人は まず どこへ 行かなければ なりませんか。",
            ["警察", "市役所", "出入国在留管理局"],
            "hard",
            "সরাসরি ইমিগ্রেশনে এসেছে এবং সিটি হলের কথা জিজ্ঞেস করলেও, প্রথমে থানায় (警察) গিয়ে হারানোর সার্টিফিকেট নিয়ে তারপর ইমিগ্রেশনে ফিরতে হবে।"
        )]
    },
    {
        "id": "L2354",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "residence_card_expiry",
        "trap": "T2",
        "turns": [
            ("young_m", "すみません、ビザの 更新は いつから できますか。"),
            ("staff_f", "在留期間の 満了日の 三か月まえから 申請できますよ。"),
            ("young_m", "私の カードは 十二月 二十日までです。"),
            ("staff_f", "それなら、九月 二十日から 十二月 二十日までに 来て くださいね。")
        ],
        "qs": [(
            "Listen to the conversation at the immigration bureau.",
            "男の人は いつから ビザの 更新が できますか。",
            ["9月 20日から", "12月 20日から", "10月 20日から"],
            "medium",
            "মেয়াদ শেষের (২০ ডিসেম্বর) ৩ মাস আগে থেকে অর্থাৎ ২০ সেপ্টেম্বর (9月20日) থেকে রিনিউ আবেদন করা যাবে।"
        )]
    },
    {
        "id": "L2355",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_f", "あのう、留学ビザですが、アルバイトを しても いいですか。"),
            ("staff_m", "資格外活動許可を もらえば できますよ。"),
            ("young_f", "一週間に 何時間まで 働けますか。"),
            ("staff_m", "一週間に 二十八時間までです。それを 超えては いけません。")
        ],
        "qs": [(
            "Listen to the conversation.",
            "留学生は 一週間に 何時間まで アルバイトが できますか。",
            ["28時間まで", "20時間まで", "40時間まで"],
            "medium",
            "স্টুডেন্ট ভিসায় অনুমতি নিয়ে সপ্তাহে সর্বোচ্চ ২৮ ঘণ্টা (二十八時間まで) পার্ট-টাইম কাজ করা যায়।"
        )]
    },
    {
        "id": "L2356",
        "sfx": "none",
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("young_m", "すみません、結婚して 苗字が 変わったんですが、在留カードの 名前も 変えますか。"),
            ("staff_f", "はい、十四日以内に 出入国在留管理局で 変更の 手続きを してください。"),
            ("young_m", "市役所では できませんか。"),
            ("staff_f", "ええ、住所の 変更は 市役所ですが、名前や 国籍は 管理局です。あ、ご結婚 おめでとうございます。")
        ],
        "qs": [(
            "Listen to the conversation.",
            "在留カードの 名前を 変えるとき、どこへ 行きますか。",
            ["出入国在留管理局", "市役所", "郵便局"],
            "hard",
            "ঠিকানা পরিবর্তন সিটি হলে হলেও, নাম বা জাতীয়তা পরিবর্তনের জন্য ইমিগ্রেশন ব্যুরোতে (出入国在留管理局) যেতে হয়।"
        )]
    },
    {
        "id": "L2357",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a recent passport-size ID photo of a person without a hat on a plain white background",
            "an old faded ID photo taken a year ago",
            "a photo of a person wearing a baseball cap and sunglasses"
        ],
        "trap": "multi",
        "turns": [
            ("staff_m", "在留カードの 更新には 写真が 一枚 必要です。"),
            ("young_f", "去年 パスポートの ために 撮った 写真が あるんですが、それで いいですか。"),
            ("staff_m", "いいえ、三か月以内に 撮った ものを お持ちください。大きさは 縦 四センチ、横 三センチです。"),
            ("young_f", "わかりました。あ、先月 帽子を かぶって 撮った 写真は だめですよね。"),
            ("staff_m", "はい、帽子や サングラスは だめです。背景も 無地で お願いします。"),
            ("young_f", "じゃあ、きょう 駅前で 新しく 撮って 来ます。")
        ],
        "qs": [(
            "Listen to the conversation.",
            "在留カードの 写真に ついて 正しいのは どれですか。",
            ["3か月以内に 撮った 写真", "1年まえの 写真", "帽子を かぶった 写真"],
            "hard",
            "গত বছরের ছবি বা টুপি পরা ছবি গ্রহণযোগ্য নয়; অবশ্যই ৩ মাসের মধ্যে তোলা (3か月以内に撮った) ছবি লাগবে।"
        )]
    },
    {
        "id": "L2358",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_m", "すみません、来月 二週間 国へ 帰るんですが、何か 手続きが 必要ですか。"),
            ("staff_f", "一年以内に 日本へ 戻って 来るなら、空港で みなし再入国許可の 紙に チェックする だけで 大丈夫ですよ。"),
            ("young_m", "事前に 管理局へ 来なくても いいんですか。"),
            ("staff_f", "はい、空港で パスポートと 在留カードを 見せる だけです。")
        ],
        "qs": [(
            "Listen to the conversation.",
            "二週間 国へ 帰るとき、男の人は どこで 手続きを しますか。",
            ["空港", "市役所", "出入国在留管理局"],
            "medium",
            "১ বছরের মধ্যে ফিরলে আগে ইমিগ্রেশনে না গিয়ে বিমানবন্দরেই (空港) স্পেশাল রি-এন্ট্রি পারমিটের কাগজে টিক দিলেই হবে।"
        )]
    },
    {
        "id": "L2359",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、今月 末で 会社を 辞めて、来月 別の 会社へ 移ることに なりました。"),
            ("staff_m", "そうですか。ビザの 種類が 同じでも、辞めたことと 新しい 会社に 入ったことを 届け出る 必要が あります。"),
            ("young_f", "いつまでに 届け出ますか。一か月以内ですか。"),
            ("staff_m", "いいえ、辞めた 日から 十四日以内です。新しい 会社に 入った 日からも 十四日以内ですよ。"),
            ("young_f", "えっ、三十日ではないんですね。ここへ 来なければ いけませんか。"),
            ("staff_m", "いいえ、インターネットでも 郵送でも できますよ。")
        ],
        "qs": [
            (
                "Listen to the conversation.",
                "会社を 変わるとき、届け出は 必要ですか。",
                ["はい、必要です", "ビザが 同じなら 不要", "新しい 会社に 入るときだけ 必要"],
                "hard",
                "ভিসার ধরন এক হলেও আগের চাকরি ছাড়া ও নতুন চাকরিতে যোগদানের খবর (届け出) জানানো বাধ্যতামূলক।"
            ),
            (
                "Listen to the conversation again.",
                "届け出に ついて 正しいのは どれですか。",
                ["辞めた 日から 14日以内に インターネットでも 出せる", "7日以内に かならず 窓口へ 行かなければ ならない", "30日以内に 新しい 会社が 出せば いい"],
                "hard",
                "৩০ দিন নয়, চাকরি ছাড়ার ১৪ দিনের মধ্যে (14日以内) অনলাইনে বা ডাকেও আবেদন করা যায়।"
            )
        ]
    },
    {
        "id": "L2360",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("staff_f", "新しい 在留カードが できました。古い カードは 穴を あけて お返ししますね。"),
            ("young_m", "えっ、ここには 捨てないんですか。"),
            ("staff_f", "はい、記念に お渡ししています。でも、もう 使えませんから 注意して くださいね。"),
            ("young_m", "わかりました。お財布の 別の 場所に しまっておきます。")
        ],
        "qs": [(
            "Listen to the conversation at the immigration bureau.",
            "古い 在留カードは どう なりますか。",
            ["穴を あけて 返して もらう", "管理局に 捨てる", "新しい カードと いっしょに 使う"],
            "medium",
            "অফিসে ফেলা হয় না বা ব্যবহারও করা যায় না; পুরনো কার্ডটিতে ছিদ্র করে (穴をあけて) স্মৃতি হিসেবে ফেরত দেওয়া হয়।"
        )]
    },
    {
        "id": "L2361",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T6",
        "turns": [
            ("young_f", "すみません、在留カードの 更新の 手数料は いくらですか。"),
            ("staff_m", "四千円です。現金ではなく、郵便局や コンビニで 収入印紙を 買って 貼って ください。"),
            ("young_f", "あ、一階の コンビニでも 買えますか。"),
            ("staff_m", "はい、一階の 売店でも 売っていますよ。")
        ],
        "qs": [(
            "Listen to the conversation.",
            "手数料の 4,000円は どうやって はらいますか。",
            ["収入印紙を 買って 貼る", "窓口で 現金を 渡す", "クレジットカードで はらう"],
            "medium",
            "নগদ টাকা নয়, ৪,০০০ ইয়েনের রেভিনিউ স্ট্যাম্প (収入印紙) কিনে লাগাতে হবে।"
        )]
    },
    {
        "id": "L2362",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("young_m", "すみません、在留カードの 裏に 新しい 住所を 書いて もらいたいんですが。"),
            ("staff_f", "あ、住所の 変更ですね。ここは 出入国在留管理局ですので、お住まいの 市役所で お願いします。"),
            ("young_m", "えっ、市役所ですか。"),
            ("staff_f", "はい。住民票を 移すのと 一緒に 書いて もらえますよ。")
        ],
        "qs": [(
            "Listen to the conversation.",
            "在留カードの 住所を 変えるのは どこですか。",
            ["市役所", "出入国在留管理局", "警察署"],
            "medium",
            "রেসিডেন্স কার্ডের পেছনে নতুন ঠিকানা লেখার কাজটি ইমিগ্রেশনে নয়, নিজের এলাকার সিটি হলে (市役所) হয়।"
        )]
    },

    # --- PHONE VOICEMAILS & CALLS (L2363 - L2380) ---
    {
        "id": "L2363",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("staff_f", "もしもし、さくら歯科でございます。ラナさんの お電話でしょうか。"),
            ("staff_f", "あしたの 午後 二時の ご予約ですが、先生が 急に 休みに なって しまいました。"),
            ("staff_f", "申し訳ありませんが、あしたの 午後 五時か、あさっての 午前 十時に 変更できますでしょうか。折り返し お電話を お願いします。")
        ],
        "qs": [(
            "Listen to the voicemail from a dental clinic.",
            "どうして 歯医者から 電話が ありましたか。",
            ["予約の 時間を 変えたいから", "診察券を 忘れたから", "薬が できたから"],
            "medium",
            "ডাক্তার হঠাৎ ছুটিতে থাকায় আগামীকাল দুপুর ২টার অ্যাপয়েন্টমেন্ট পরিবর্তন করার জন্য ফোন করেছে।"
        )]
    },
    {
        "id": "L2364",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}},
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("staff_m", "もしもし、みどり郵便局の 佐藤と 申します。"),
            ("staff_m", "本日 お届けに 伺いましたが ご不在でしたので、お荷物を 持ち帰りました。あしたの 午前中に また 伺います。もし ご都合が 悪ければ、今夜 八時までに ご連絡ください。")
        ],
        "qs": [(
            "Listen to the voicemail from a post office.",
            "あしたの 午前中に 家に いられない とき、どうしますか。",
            ["今夜 8時までに 連絡する", "あしたの 朝 連絡する", "郵便局へ 取りに 行く"],
            "medium",
            "আগামীকাল সকালে বাড়িতে না থাকলে আজ রাত ৮টার মধ্যে (今夜八時までに) যোগাযোগ করতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2365",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "card",
        "card_spec": "clinic_voicemail_hours",
        "trap": "T3",
        "turns": [
            ("announcer_f", "お電話 ありがとうございます。こちらは あおば内科クリニックです。"),
            ("announcer_f", "本日の 診察は 終了いたしました。診察時間は 平日の 午前 九時から 十二時半、午後は 二時半から 六時までです。"),
            ("announcer_f", "なお、木曜日と 日曜日は 休診です。")
        ],
        "qs": [(
            "Listen to the automated phone message.",
            "この 病院の 休みの 日は いつですか。",
            ["木曜日と 日曜日", "水曜日と 日曜日", "土曜日と 日曜日"],
            "easy",
            "অটোমেটেড মেসেজে বলা হয়েছে বৃহস্পতিবার ও রবিবার (木曜日と日曜日) ক্লিনিক বন্ধ থাকে।"
        )]
    },
    {
        "id": "L2366",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}},
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("staff_f", "もしもし、さくら市役所の 保険課です。サントスさんの お電話ですね。"),
            ("staff_f", "先日 出して いただいた 健康保険の 申請ですが、印鑑が 抜けて いました。お手数ですが、もう一度 市役所の 三番窓口まで お越しください。")
        ],
        "qs": [(
            "Listen to the voicemail from city hall.",
            "サントスさんは どうして 市役所へ 行かなければ なりませんか。",
            ["申請書に 印鑑が なかったから", "お金が 足りなかったから", "在留カードを 忘れたから"],
            "medium",
            "হেলথ ইন্স্যুরেন্সের আবেদনে সিল (印鑑) বাদ পড়ে যাওয়ায় আবার ৩ নম্বর কাউন্টারে যেতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2367",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "photo",
        "photo_prompts": [
            "a person putting a smartphone and a wallet into a bag",
            "a person sleeping on a bed with a thermometer",
            "a person eating lunch at a wooden desk"
        ],
        "trap": "T10",
        "turns": [
            ("young_f", "あ、もしもし、タケシさん？ ミナです。"),
            ("young_f", "さっき 病院へ 行ったでしょ。待合室の いすに 青い さいふを 忘れて いなかった？"),
            ("young_f", "受付の 人が 預かって くれているから、急いで 取りに 行ってね。")
        ],
        "qs": [(
            "Listen to the voicemail from a friend.",
            "タケシさんは 何を 忘れましたか。",
            ["青い さいふ", "携帯電話", "保険証"],
            "easy",
            "হাসপাতালের ওয়েটিং রুমের চেয়ারে তাকেশি তার নীল মানিব্যাগ (青いさいふ) ভুলে ফেলে এসেছে।"
        )]
    },
    {
        "id": "L2368",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}},
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("staff_m", "もしもし、中央銀行の 田中です。"),
            ("staff_m", "きのう 口座を 作ったときに、書類の サインが 一か所 抜けて いました。あしたの 午後 三時までに 銀行へ 来て いただけますか。あ、通帳は 持って 来なくて 大丈夫です。")
        ],
        "qs": [(
            "Listen to the voicemail from a bank.",
            "この 電話を 聞いた 人は あした 銀行へ 何を 持って 行かなくても いいですか。",
            ["通帳", "サインペン", "在留カード"],
            "medium",
            "ব্যাংক থেকে বলা হয়েছে পাসবুক (通帳) নিয়ে আসার দরকার নেই।"
        )]
    },
    {
        "id": "L2369",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_f", "もしもし、ひまわり薬局です。アリさんの お電話でしょうか。"),
            ("staff_f", "さきほど お渡しした お薬ですが、一日に 三回ではなく、二回 飲む 薬でした。まちがえて すみません。"),
            ("staff_f", "朝と 夜だけ 飲んで、昼は 飲まないで ください。よろしく お願いします。")
        ],
        "qs": [
            (
                "Listen to the voicemail from a pharmacy.",
                "アリさんは 一日に 何回 薬を 飲みますか。",
                ["二回", "三回", "一回"],
                "medium",
                "ফার্মেসি থেকে ভুল সংশোধন করে বলেছে দিনে ৩ বার নয়, ২ বার (二回) খেতে।"
            ),
            (
                "Listen to the voicemail again.",
                "いつ 薬を 飲みませんか。",
                ["昼", "朝", "夜"],
                "easy",
                "সকাল ও রাতে খেতে হবে, দুপুরে (昼) খাওয়া যাবে না।"
            )
        ]
    },
    {
        "id": "L2370",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("manager_m", "もしもし、店の 店長です。リンさん、今 病院ですか。"),
            ("manager_m", "熱が あるなら、きょうの 夜の アルバイトは 休んで いいですよ。ほかの 人に 頼みましたから 心配しないで ください。"),
            ("manager_m", "あした 朝 九時ごろ 少し よく なったら、昼までに 電話で 連絡して ください。")
        ],
        "qs": [(
            "Listen to the voicemail from a manager.",
            "リンさんは あした どうしますか。",
            ["昼までに 店長に 連絡する", "朝 九時に アルバイトへ 行く", "きょう 夜 電話する"],
            "medium",
            "আজ রাতের কাজ অন্যকে দেওয়া হয়েছে; আগামীকাল সকাল ৯টার দিকে শরীর একটু ভালো হলে দুপুরের মধ্যে (昼までに) ফোন করে জানাতে হবে।"
        )]
    },
    {
        "id": "L2371",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("staff_m", "もしもし、南病院の 検査室です。"),
            ("staff_m", "先週 受けた 健康診断の 結果が 出ました。特に 悪い ところは ありませんでしたよ。"),
            ("staff_m", "結果は 来週の 月曜日に 家へ 送りますので、わざわざ 取りに 来なくても 大丈夫です。")
        ],
        "qs": [(
            "Listen to the voicemail from a hospital.",
            "健康診断の 結果は どうやって もらいますか。",
            ["家に 送られて 来る", "月曜日に 病院へ 取りに 行く", "メールで 届く"],
            "easy",
            "স্বাস্থ্য পরীক্ষার রেজাল্ট ভালো এসেছে এবং আগামী সোমবার বাড়িতে পাঠিয়ে দেওয়া হবে (家へ送ります), নিতে আসতে হবে না।"
        )]
    },
    {
        "id": "L2372",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}},
        "opt_type": "text",
        "trap": "T5",
        "turns": [
            ("staff_f", "もしもし、さくら眼科です。"),
            ("staff_f", "注文された コンタクトレンズが 届きました。今週の 土曜日は 混みますから、できれば 木曜日か 金曜日の 午後に 取りに 来て ください。")
        ],
        "qs": [(
            "Listen to the voicemail from an eye clinic.",
            "いつ コンタクトレンズを 取りに 行くのが いいですか。",
            ["木曜日か 金曜日の 午後", "土曜日の 午後", "木曜日の 午前"],
            "medium",
            "শনিবার ভিড় থাকবে তাই বৃহস্পতি বা শুক্রবার বিকেলে (木曜日か金曜日の午後) নিতে আসতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2373",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("announcer_m", "こちらは 西市役所です。"),
            ("announcer_m", "ただいま 電話が たいへん 混み合って おります。"),
            ("announcer_m", "住民票や 引っ越しの 手続きは 一番を、税金に ついては 二番を、ごみや リサイクルに ついては 三番を 押して ください。"),
            ("announcer_m", "なお、市役所の 場所や 時間に ついて 聞きたい 方は、何も 押さずに そのまま お待ち ください。")
        ],
        "qs": [(
            "Listen to the automated phone message.",
            "住民税を 払う 方法を 聞きたい 人は どう しますか。",
            ["二番を 押す", "一番を 押す", "何も 押さずに 待つ"],
            "hard",
            "住民票 (১ নম্বর) বা ঠিকানা/সময় (কিছু না চেপে অপেক্ষা) নয়, 住民税 অর্থাৎ ট্যাক্স (税金) সংক্রান্ত তথ্যের জন্য ২ নম্বর (二番) চাপতে হবে।"
        )]
    },
    {
        "id": "L2374",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}},
        "opt_type": "photo",
        "photo_prompts": [
            "a person holding an umbrella in front of a Japanese city hall entrance",
            "a person waiting at a bus stop in the rain",
            "a person buying stamps at a post office"
        ],
        "trap": "T8",
        "turns": [
            ("young_m", "あ、もしもし、ケンジです。さっき 市役所へ 行ったんでしょ。"),
            ("young_m", "僕の 赤い 傘を 借りて いったよね。今 雨が 降って 来たから、駅まで 持って 来て くれない？")
        ],
        "qs": [(
            "Listen to the voicemail from a friend.",
            "電話の 男の人は 友だちに 何を 頼みましたか。",
            ["傘を 駅まで 持って 来ること", "市役所へ 一緒に 行くこと", "傘を 買うこと"],
            "easy",
            "বৃষ্টি শুরু হওয়ায় বন্ধু তার লাল ছাতাটি স্টেশনে নিয়ে আসতে (駅まで持って来て) অনুরোধ করেছে।"
        )]
    },
    {
        "id": "L2375",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("staff_f", "もしもし、あおば銀行の カードセンターです。"),
            ("staff_f", "きのう 新しい キャッシュカードを 送りましたが、住所が 違っていて 戻って 来て しまいました。"),
            ("staff_f", "お手数ですが、新しい 住所を 確認したいので、もう一度 銀行へ お電話 ください。")
        ],
        "qs": [(
            "Listen to the voicemail from a bank.",
            "どうして カードが 届きませんでしたか。",
            ["住所が 違っていたから", "家に いなかったから", "名前が 違っていたから"],
            "medium",
            "ঠিকানা ভুল থাকায় (住所が違っていて) নতুন ক্যাশ কার্ডটি ব্যাংকে ফেরত এসেছে।"
        )]
    },
    {
        "id": "L2376",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("staff_m", "もしもし、東京出入国在留管理局です。"),
            ("staff_m", "申請された 在留カードの 受け取りの 準備が できました。今月の 末までに、パスポートと 古い 在留カードを 持って 来てください。"),
            ("staff_m", "まえは 一階の Aカウンターでしたが、今月から 二階の Bカウンターに 変わりましたので、お気をつけ ください。")
        ],
        "qs": [(
            "Listen to the voicemail from the immigration bureau.",
            "受け取りの とき、どこへ 行きますか。",
            ["二階の Bカウンター", "一階の Aカウンター", "二階の Aカウンター"],
            "medium",
            "আগে ১তলার A কাউন্টার ছিল, তবে এই মাস থেকে দোতলার B কাউন্টারে (二階のBカウンター) পরিবর্তিত হয়েছে।"
        )]
    },
    {
        "id": "L2377",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "card",
        "card_spec": "clinic_appointment_card",
        "trap": "multi",
        "turns": [
            ("staff_f", "もしもし、みなみ歯医者です。"),
            ("staff_f", "あしたの 午前 十時に ご予約の サラさんですね。あしたは 十時ではなく、十時半に 来て いただけますか。"),
            ("staff_f", "また、保険証が 新しく なったと 聞きましたので、かならず お持ち ください。")
        ],
        "qs": [
            (
                "Listen to the voicemail from a dental clinic.",
                "サラさんは あした 何時に 行きますか。",
                ["午前 10時半", "午前 10時", "午後 10時半"],
                "medium",
                "আগামীকাল সকাল ১০টার বদলে ১০টা ৩০ মিনিটে (十時半) আসতে বলা হয়েছে।"
            ),
            (
                "Listen to the voicemail again.",
                "あした 何を 持って 行かなければ なりませんか。",
                ["新しい 保険証", "古い 診察券", "歯ブラシ"],
                "easy",
                "নতুন হেলথ ইন্স্যুরেন্স কার্ড (保険証) অবশ্যই সাথে নিয়ে আসতে বলা হয়েছে।"
            )
        ]
    },
    {
        "id": "L2378",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}},
        "opt_type": "text",
        "trap": "T9",
        "turns": [
            ("staff_m", "もしもし、さくら郵便局です。"),
            ("staff_m", "外国へ 送ろうと された お荷物ですが、住所が 少し 読みにくくて 止まっています。きょうの 夕方 五時までに 郵便局へ 来て いただけますか。")
        ],
        "qs": [(
            "Listen to the voicemail from a post office.",
            "どうして 荷物が 止まっていますか。",
            ["住所が 読みにくいから", "お金が 足りないから", "重いから"],
            "medium",
            "ঠিকানা পড়া কঠিন হওয়ায় (住所が少し読みにくくて) বিদেশে পাঠানোর পার্সেলটি আটকে আছে।"
        )]
    },
    {
        "id": "L2379",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "text",
        "trap": "T11",
        "turns": [
            ("calm_f", "もしもし、会社の 総務の 鈴木です。"),
            ("calm_f", "来月の 健康診断ですが、三十五歳 以上の 人だけ 胃の 検査が あります。"),
            ("calm_f", "あなたは 三十歳ですので、胃の 検査は ありません。朝ごはんを 食べて 来ても 大丈夫ですよ。")
        ],
        "qs": [(
            "Listen to the voicemail from work.",
            "この 電話を 聞いた 人は 健康診断の まえに 朝ごはんを 食べても いいですか。",
            ["はい、食べて いい", "いいえ、食べては いけない", "水だけ 飲める"],
            "hard",
            "৩৫ বছরের বেশি বয়সীদের শুধু পেটের পরীক্ষা আছে; এই ব্যক্তির বয়স ৩০ হওয়ায় পেটের পরীক্ষা নেই, তাই সকালের নাস্তা খেয়ে আসা যাবে।"
        )]
    },
    {
        "id": "L2380",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}, 1: {"phone": True}, 2: {"phone": True}},
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("staff_f", "もしもし、あおば市役所の 年金課です。"),
            ("staff_f", "先日 出された 年金の 書類は 問題 ありませんでした。来月から 二年間、はらわなくても 大丈夫に なりましたよ。"),
            ("staff_f", "詳しい お知らせの 紙を 家へ 送りますから、大切に 保管して くださいね。")
        ],
        "qs": [(
            "Listen to the voicemail from city hall.",
            "年金を はらわなくても いいのは いつまでですか。",
            ["来月から 二年間", "今月から 一年間", "来年から 二年間"],
            "medium",
            "আগামী মাস থেকে দুই বছরের জন্য (来月から二年間) পেনশন না দিলেও চলবে।"
        )]
    },
]
