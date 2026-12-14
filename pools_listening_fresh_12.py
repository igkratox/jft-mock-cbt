# -*- coding: utf-8 -*-
"""
Brand-new JFT-Basic A2 Listening Pool — Batch 12 (L2486-L2595, 110 clips / ~125 Qs)
Theme: Shopping, Restaurants, Cafes, Konbini, Supermarkets, Public Announcements (A3),
Immediate Response (A4, 1-turn), and Hard Elimination/Multi-Trap Passages.
Natural N5/N4/JFT-A2 spoken Japanese with mixed traps & lengths.
"""

FRESH_LISTEN_12 = [
    # --- SHOPPING & DEPARTMENT STORE (L2486-L2505) ---
    {
        "id": "L2486",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a plain white cotton t-shirt with short sleeves folded neatly on a store table",
            "a striped blue and white long-sleeve shirt on a wooden hanger",
            "a plain black polo shirt with a collar on a store display"
        ],
        "trap": "T1",
        "turns": [
            ("young_m", "すみません、この白い Tシャツ、Mサイズは ありますか。"),
            ("staff_f", "あ、白は いま Sサイズしか ないんです。黒なら Mサイズが ありますよ。"),
            ("young_m", "うーん、黒は ちょっと 暑そうですね。あ、その しましまの 長袖は どうですか。"),
            ("staff_f", "こちらは Mサイズも ありますよ。綿 百パーセントで 涼しいです。"),
            ("young_m", "じゃあ、それに します。")
        ],
        "qs": [(
            "Listen to the conversation at a clothing store.",
            "男の人は どの シャツを 買いますか。",
            ["しましまの 長袖の シャツ", "白い Tシャツ", "黒い シャツ"],
            "medium",
            "সাদা টি-শার্টের M সাইজ নেই, কালোটা গরম মনে হয়েছে, তাই শেষ পর্যন্ত ডোরাকাটা লম্বা হাতার শার্ট (しましまの長袖) কিনছেন।"
        )]
    },
    {
        "id": "L2487",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("young_f", "すみません、この 靴下は いくらですか。"),
            ("staff_m", "一足 四百円です。でも、三足 買うと 千円に なりますよ。"),
            ("young_f", "えっ、お得ですね。じゃあ、四足 ください。あ、この ハンカチも 一枚 お願いします。"),
            ("staff_m", "かしこまりました。靴下 四足は 千四百円、ハンカチは 五百円ですので、全部で 千九百円です。"),
            ("young_f", "はい、二千円で お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a shop.",
            "女の人は 全部で いくら はらいますか。",
            ["1900円", "2100円", "1500円"],
            "hard",
            "৩ জোড়া মোজা প্যাকে ১০০০円 + বাড়তি ১ জোড়া ৪০০円 = ১৪০০円, সাথে ১টি রুমাল ৫০০円 = মোট ১৯০০円।"
        )]
    },
    {
        "id": "L2488",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a small brown leather crossbody shoulder bag with a strap",
            "a large black canvas tote bag with two long handles",
            "a navy blue backpack with a front zipper pocket"
        ],
        "trap": "elimination",
        "turns": [
            ("young_f", "旅行に 持って行く かばんを 探しているんですが、どれが いいかな。"),
            ("calm_f", "リュックは たくさん 入るけど、電車の 中で じゃまに なりやすいよ。"),
            ("young_f", "そうだね。じゃあ、肩に かける 小さい かばんは どう？"),
            ("calm_f", "おみやげが 入らないよ。大きい トートバッグの ほうが 便利じゃない？"),
            ("young_f", "たしかに！ それに する。")
        ],
        "qs": [(
            "Listen to the two friends talking at a bag shop.",
            "女の人は どの かばんを 買いますか。",
            ["大きい トートバッグ", "小さい 肩かけかばん", "リュック"],
            "medium",
            "ব্যাকপ্যাক ট্রেনে অসুবিধাজনক আর ছোট ব্যাগে স্যুভেনির ধরবে না, তাই বড় টোট ব্যাগ (大きいトートバッグ) কিনবেন।"
        )]
    },
    {
        "id": "L2489",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "store_directory",
        "trap": "T3",
        "turns": [
            ("young_m", "すみません、子ども用の 靴は 四階ですか。"),
            ("staff_f", "いつもは 四階なんですが、今週は 夏の セールで 三階の イベント会場に 移って います。"),
            ("young_m", "あ、そうなんですか。四階には 何が ありますか。"),
            ("staff_f", "四階は 子ども服だけです。紳士服は 五階に ございます。")
        ],
        "qs": [(
            "Listen to the conversation at a department store.",
            "男の人は 何階へ 行きますか。",
            ["3階", "4階", "5階"],
            "medium",
            "সাধারণত ৪ তলায় থাকলেও এই সপ্তাহে সামার সেলের কারণে বাচ্চাদের জুতা ৩ তলায় (3階) সরানো হয়েছে।"
        )]
    },
    {
        "id": "L2490",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("staff_m", "いらっしゃいませ。プレゼント用ですか。"),
            ("young_f", "はい、友達の 誕生日なんです。きれいな 紙で 包んで もらえますか。"),
            ("staff_m", "かしこまりました。無料のリボンと 有料の 紙袋が ありますが、いかがですか。"),
            ("young_f", "リボンは 青いのを お願いします。紙袋は うちに ありますから いいです。")
        ],
        "qs": [(
            "Listen to the conversation at a gift shop.",
            "店員は 何を しますか。",
            ["紙で 包んで 青い リボンを つける", "紙で 包んで 紙袋を つける", "箱に リボンだけ つける"],
            "medium",
            "উপহারের কাগজে মুড়ে নীল ফিতা (青いリボン) লাগিয়ে দিতে বলেছেন, তবে কাগজের ব্যাগ নেননি।"
        )]
    },
    {
        "id": "L2491",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("staff_f", "はい、さくら電気でございます。"),
            ("young_m", "あのう、きのう 買った 炊飯器なんですが、色が 思っていたのと ちがうんです。"),
            ("staff_f", "もう 箱を 開けて 使いましたか。"),
            ("young_m", "いいえ、まだ 箱も 開けて いません。レシートも あります。"),
            ("staff_f", "それなら 交換できますよ。一週間以内に お店へ お持ち ください。")
        ],
        "qs": [(
            "Listen to the phone call with an electronics shop.",
            "男の人は どうして 交換できますか。",
            ["まだ 開けて いないし、レシートも あるから", "まだ 買って 一か月 以内だから", "こわれて いたから"],
            "medium",
            "বাক্স এখনও খোলেননি এবং রসিদও (レシート) আছে বলে বদলানো যাবে।"
        )]
    },
    {
        "id": "L2492",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a pair of white running sneakers on a shoe shelf",
            "a pair of brown leather dress shoes on a shoe shelf",
            "a pair of black rain boots on a shoe shelf"
        ],
        "trap": "none",
        "turns": [
            ("young_m", "すみません、あの 茶色い 革靴を はいて みても いいですか。"),
            ("staff_m", "どうぞ。サイズは いくつですか。"),
            ("young_m", "二十六センチを お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a shoe store.",
            "男の人は どの 靴を はいて みますか。",
            ["茶色い 革靴", "白い スニーカー", "黒い ブーツ"],
            "easy",
            "পুরুষটি বাদামী চামড়ার জুতা (茶色い革靴) পরে দেখতে চেয়েছেন।"
        )]
    },
    {
        "id": "L2493",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_f", "この セーター、今日まで 安いんですか。"),
            ("staff_f", "あ、セールは きのうまで だったんですよ。でも、会員カードを お持ちなら、今日でも 二割引に なります。"),
            ("young_f", "えっ、本当ですか。カード、あります！ これです。"),
            ("staff_f", "ありがとうございます。では、二割引で 四千円です。")
        ],
        "qs": [(
            "Listen to the conversation at a clothing store.",
            "女の人は どうして セーターを 安く 買えましたか。",
            ["会員カードを 持って いるから", "今日まで セールだから", "二枚 まとめて 買ったから"],
            "medium",
            "সেল গতকাল শেষ হলেও মেম্বারশিপ কার্ড (会員カード) থাকায় ২০% ছাড়ে কিনতে পেরেছেন।"
        )]
    },
    {
        "id": "L2494",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "coupon_ticket",
        "trap": "T6",
        "turns": [
            ("young_m", "すみません、この クーポンは 今日 使えますか。"),
            ("staff_m", "えーと、ちょっと 見せて くださいね。あ、こちらは 三千円 以上の お買い物で 五百円引きに なります。"),
            ("young_m", "いま 持っているのは 二千八百円ですね。じゃあ、この 三百円の ノートも 買います。"),
            ("staff_m", "はい、それで 三千百円に なりますので、クーポンが 使えますね。")
        ],
        "qs": [(
            "Listen to the conversation at a stationery shop.",
            "男の人は クーポンを 使う ために 何を しましたか。",
            ["ノートを 一冊 追加して 買った", "安い ペンに 変えた", "クーポンを あきらめた"],
            "hard",
            "৩০০০ ইয়েনের বেশি হলে ৫০০ ইয়েন ছাড়ের কুপন চলে, তাই ২৮০০ ইয়েনের সাথে ৩০০ ইয়েনের একটি নোটবুক (ノート) যোগ করে কিনেছেন।"
        )]
    },
    {
        "id": "L2495",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("young_f", "この 青い お皿、すごく きれいですね。"),
            ("young_m", "ほんとだ。でも、ちょっと 重くない？ それに 電子レンジで 使えないって 書いて あるよ。"),
            ("young_f", "あ、それは 不便だね。じゃあ、となりの 白い お皿は どう？ 軽いし、レンジも 大丈夫だよ。"),
            ("young_m", "うん、値段も 手頃だし、それに しよう。")
        ],
        "qs": [(
            "Listen to the couple shopping for dishes.",
            "二人は どうして 青い お皿を やめましたか。",
            ["重くて 電子レンジで 使えないから", "値段が 高すぎるから", "色が 好きじゃないから"],
            "medium",
            "নীল প্লেটটি ভারী এবং মাইক্রোওয়েভে ব্যবহার করা যায় না (重くて電子レンジで使えない) বলে বাদ দিয়েছে।"
        )]
    },
    {
        "id": "L2496",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a compact silver digital camera on a white table",
            "a pair of black wireless over-ear headphones on a table",
            "a white portable smartphone charger power bank with a cable"
        ],
        "trap": "multi",
        "turns": [
            ("young_m", "誕生日に 何が ほしい？ ヘッドホン？ それとも モバイルバッテリー？"),
            ("young_f", "うーん、バッテリーは 先月 買ったばかりなんだ。ヘッドホンは うれしいけど、もう 二つ 持って いてね。"),
            ("young_m", "じゃあ、旅行で 使える コンパクトカメラは どう？ 軽いし、きれいに 撮れるよ。"),
            ("young_f", "えっ、それ いい！ 最近 スマホの カメラの 調子が 悪かったんだ。"),
            ("young_m", "よし、じゃあ シルバーのに しようね。")
        ],
        "qs": [(
            "Listen to the two friends talking.",
            "女の人は 誕生日に 何を もらいますか。",
            ["シルバーの カメラ", "黒い ヘッドホン", "モバイルバッテリー"],
            "hard",
            "পাওয়ার ব্যাংক গত মাসে কিনেছেন এবং হেডফোন ২টি আছে, আর ফোনের ক্যামেরা ঠিকমতো কাজ করছে না বলে সিলভার ক্যামেরা (シルバーのカメラ) নেবেন।"
        )]
    },
    {
        "id": "L2497",
        "sfx": "none",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("staff_f", "お会計は 全部で 二千三百円です。お支払いは いかがなさいますか。"),
            ("young_f", "えーと、クレジットカードで お願いします。一回払いで。"),
            ("staff_f", "かしこまりました。こちらに カードを タッチして ください。")
        ],
        "qs": [(
            "Listen to the conversation at a shop register.",
            "女の人は 何で はらいますか。",
            ["クレジットカード", "現金", "電子マネー"],
            "easy",
            "মহিলা ক্রেডিট কার্ড (クレジットカード) দিয়ে একবারে পেমেন্ট করছেন।"
        )]
    },
    {
        "id": "L2498",
        "sfx": "none",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("young_m", "すみません、この ズボンの 丈を 短く して もらえますか。"),
            ("staff_m", "はい、できますよ。いま 三時ですので、お渡しは 三十分後の 三時半に なります。"),
            ("young_m", "あ、これから 三時十五分から 五時十五分まで 映画を 見るんです。六時からは 友達と 食事なので、映画の すぐ あとに 来ても いいですか。"),
            ("staff_m", "はい、五時半ですね。今日中なら 夜 八時まで お預かりできますよ。"),
            ("young_m", "わかりました。じゃあ、五時半ごろに 取りに 来ます。")
        ],
        "qs": [(
            "Listen to the conversation at a clothing store.",
            "男の人は 何時に ズボンを 取りに 来ますか。",
            ["5時半ごろ", "3時半ごろ", "6時ごろ"],
            "hard",
            "সাড়ে ৩টায় তৈরি হবে, কিন্তু ৩:১৫-৫:১৫ সিনেমা ও ৬টায় ডিনার থাকায় সিনেমার পর সাড়ে ৫টার দিকে (5時半ごろ) নিতে আসবেন।"
        )]
    },
    {
        "id": "L2499",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a red umbrella with polka dots leaning against a stand",
            "a plain yellow folding umbrella open on a display",
            "a clear transparent plastic umbrella in an umbrella stand"
        ],
        "trap": "T8",
        "turns": [
            ("young_f", "雨が 降って きたね。あそこの お店で 傘を 買おう。"),
            ("young_m", "僕も 忘れたんだ。ビニール傘で いいかな。"),
            ("young_f", "私は いつも かばんに 入れられる 折りたたみ傘が ほしいな。黄色いの、かわいいね。"),
            ("young_m", "うん、それに したら？ 僕は 安い 透明なのに するよ。")
        ],
        "qs": [
            (
                "Listen to the two friends talking in the rain.",
                "女の人は どの 傘を 買いますか。",
                ["黄色い 折りたたみ傘", "透明な ビニール傘", "赤い 水玉の 傘"],
                "medium",
                "মহিলা ব্যাগে রাখার জন্য হলুদ ফোল্ডিং ছাতা (黄色い折りたたみ傘) কিনবেন।"
            ),
            (
                "Listen again.",
                "男の人は どの 傘を 買いますか。",
                ["透明な ビニール傘", "黄色い 折りたたみ傘", "赤い 傘"],
                "easy",
                "পুরুষটি সস্তা স্বচ্ছ প্লাস্টিকের ছাতা (透明なビニール傘) কিনবেন।"
            )
        ]
    },
    {
        "id": "L2500",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_m", "この カメラ、ポイントカードを 使うと 安くなりますか。"),
            ("staff_f", "はい、いま 千二百ポイント ありますから、千二百円引きに なりますよ。"),
            ("young_m", "じゃあ、全部 使います。カメラは 一万五千円ですよね。"),
            ("staff_f", "はい。それと、きょうは 水曜日で レディースデーですが、男性のお客様は そのままの 価格に なります。"),
            ("young_m", "あはは、そうですよね。")
        ],
        "qs": [(
            "Listen to the conversation at a camera shop.",
            "男の人は カメラを いくらで 買いますか。",
            ["13800円", "15000円", "12000円"],
            "hard",
            "১৫০০০ ইয়েন থেকে ১২০০ পয়েন্ট বাদ দিলে ১৩৮০০ ইয়েন (13800円) হবে; বুধবারের লেডিস ডে ছাড় তিনি পাবেন না।"
        )]
    },
    {
        "id": "L2501",
        "sfx": "none",
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("young_f", "すみません、この セーターは 家で 洗えますか。"),
            ("staff_f", "いいえ、それは ウール 百パーセントなので、クリーニングに 出して ください。"),
            ("young_f", "そうですか。家で 洗える ものは ありますか。"),
            ("staff_f", "こちらの 綿の セーターなら、ネットに 入れて 洗濯機で 洗えますよ。色も 春らしくて 素敵ですよね。")
        ],
        "qs": [(
            "Listen to the conversation at a shop.",
            "綿の セーターは どうやって 洗いますか。",
            ["ネットに 入れて 洗濯機で 洗う", "クリーニングに 出す", "必ず 手で 洗う"],
            "medium",
            "কটনের সোয়েটার নেটে ভরে ওয়াশিং মেশিনে (ネットに入れて洗濯機で) ধোয়া যায়।"
        )]
    },
    {
        "id": "L2502",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("young_m", "あ、この 時計、かっこいいですね。見せて ください。"),
            ("staff_m", "どうぞ。防水なので、雨の日も 安心ですよ。"),
            ("young_m", "いいですね。でも、バンドが 少し きついかな。直せますか。"),
            ("staff_m", "はい、五分ほどで 調整できますよ。"),
            ("young_m", "じゃあ、おねがいします。これを 買います。")
        ],
        "qs": [(
            "Listen to the conversation at a watch shop.",
            "男の人は 時計を 買う 前に 何を 気にして いましたか。",
            ["バンドが きつい こと", "水に ぬれる こと", "値段が 高い こと"],
            "medium",
            "ব্যান্ডটি একটু টাইট (バンドが少しきつい) ছিল, তবে ৫ মিনিটে ঠিক করা যাবে শুনে কিনেছেন।"
        )]
    },
    {
        "id": "L2503",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "supermarket_sale_sign",
        "trap": "multi",
        "turns": [
            ("young_f", "この お店の ポイント二倍デーは 毎週 火曜日ですか。"),
            ("staff_m", "今月までは 火曜日でしたが、来月からは 金曜日に 変わります。"),
            ("young_f", "あ、そうなんですか。じゃあ、来週から 金曜日に 来た ほうが いいですね。"),
            ("staff_m", "あ、来週は まだ 今月ですので 火曜日です。あと、毎月 十五日は 曜日と 関係なく ポイントが 五倍に なりますよ。")
        ],
        "qs": [(
            "Listen to the conversation at a shop.",
            "来週の ポイント二倍デーは 何曜日ですか。",
            ["火曜日", "金曜日", "15日"],
            "hard",
            "আগামী মাস থেকে শুক্রবার হবে, কিন্তু আগামী সপ্তাহ এখনও এই মাসের ভেতরে তাই মঙ্গলবারই (火曜日) পয়েন্ট দ্বিগুণ হবে।"
        )]
    },
    {
        "id": "L2504",
        "sfx": "none",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("young_m", "すみません、免税の 手続きは ここで できますか。"),
            ("staff_f", "いいえ、免税カウンターは 一階の サービスセンターの 横に ございます。パスポートを お持ちに なって そちらへ お願いします。"),
            ("young_m", "わかりました。一階ですね。")
        ],
        "qs": [(
            "Listen to the conversation at a department store.",
            "男の人は どこへ 行きますか。",
            ["1階の サービスセンターの 横", "2階の レジ", "4階の 案内所"],
            "easy",
            "ট্যাক্স-ফ্রি কাউন্টার ১ তলার সার্ভিস সেন্টারের পাশে (1階のサービスセンターの横) আছে।"
        )]
    },
    {
        "id": "L2505",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a red ceramic coffee mug with a white heart pattern",
            "a plain blue glass tumbler with vertical ridges",
            "a stainless steel insulated travel thermos bottle"
        ],
        "trap": "elimination",
        "turns": [
            ("young_f", "会社で 使う コップを 買いたいんだ。この 青い グラス、きれいだね。"),
            ("young_m", "でも ガラスは 落としたら 割れるよ。デスクで 使うなら、ふたが ある 水筒タイプが こぼれなくて いいよ。"),
            ("young_f", "たしかに。赤い マグカップも かわいいけど、ふたが ないから すぐ 冷めるしね。"),
            ("young_m", "うん。その シルバーの ボトルなら 保温も できるよ。"),
            ("young_f", "そうだね、それに しよう。")
        ],
        "qs": [(
            "Listen to the two coworkers shopping.",
            "女の人は どれを 買いますか。",
            ["シルバーの ボトル", "赤い マグカップ", "青い グラス"],
            "medium",
            "গ্লাস ভেঙে যাওয়ার ভয় আছে এবং মগে ঢাকনা না থাকায় ঠান্ডা হয়ে যায়, তাই সিলভার থার্মস বোতল (シルバーのボトル) কিনবেন।"
        )]
    },

    # --- RESTAURANTS & IZAKAYA (L2506-L2525) ---
    {
        "id": "L2506",
        "sfx": "cafe",
        "opt_type": "photo",
        "photo_prompts": [
            "a bowl of miso ramen with sliced pork, corn, and green onions",
            "a plate of fried rice chahan with egg and green peas",
            "a plate of six pan-fried gyoza dumplings with soy sauce"
        ],
        "trap": "T1",
        "turns": [
            ("staff_m", "お待たせしました。ご注文は お決まりですか。"),
            ("young_m", "えーと、みそラーメンと ぎょうざを お願いします。"),
            ("staff_m", "みそラーメンと ぎょうざですね。ランチセットなら チャーハンも 付きますが。"),
            ("young_m", "あ、そんなに 食べられないので、ぎょうざは やめて ラーメンだけに します。")
        ],
        "qs": [(
            "Listen to the conversation at a ramen shop.",
            "男の人は 何を 食べますか。",
            ["みそラーメンだけ", "みそラーメンと ぎょうざ", "ラーメンと チャーハン"],
            "medium",
            "প্রথমে মিসো রামেন ও গিয়োজা অর্ডার করলেও পরে অত খেতে পারবেন না ভেবে শুধু মিসো রামেন (みそラーメンだけ) রেখেছেন।"
        )]
    },
    {
        "id": "L2507",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T6",
        "turns": [
            ("staff_f", "いらっしゃいませ。何名様ですか。"),
            ("young_f", "三人です。いま 二人しか いませんが、もう 一人は あとで 来ます。あ、すみません、いま メッセージが 来て、全部で 四人に なりました。"),
            ("staff_f", "四人様ですね。カウンター席しか すぐには ご案内できませんが、テーブル席なら 十分ほど お待ち いただけますか。"),
            ("young_f", "はい、四人なので テーブル席を 待ちます。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "女の人は 全部で 何人で テーブル席に 座りますか。",
            ["4人", "3人", "2人"],
            "medium",
            "প্রথমে ৩ জন বললেও মেসেজ দেখে মোট ৪ জন (4人) হয়েছে এবং ৪ জন হওয়ায় টেবিল সিটের জন্য অপেক্ষা করবেন।"
        )]
    },
    {
        "id": "L2508",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("young_m", "すみません、この カレーは 辛いですか。"),
            ("staff_m", "ビーフカレーは 少し 辛いですが、チキンカレーは 甘口ですよ。野菜カレーは 中辛です。"),
            ("young_m", "うーん、辛いのは 苦手なんです。でも、お肉は あまり 食べたくないなあ。"),
            ("staff_m", "じゃあ、野菜カレーを 辛く しないで 作ることも できますよ。"),
            ("young_m", "えっ、そうですか！ じゃあ、それで お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a curry restaurant.",
            "男の人は どの カレーを 注文しましたか。",
            ["辛くない 野菜カレー", "甘口の チキンカレー", "中辛の 野菜カレー"],
            "hard",
            "ঝাল পছন্দ করেন না আবার মাংসও খেতে চান না, তাই ঝাল ছাড়া সবজি কারি (辛くない野菜カレー) অর্ডার করেছেন।"
        )]
    },
    {
        "id": "L2509",
        "sfx": "cafe",
        "opt_type": "card",
        "card_spec": "menu_card",
        "trap": "T2",
        "turns": [
            ("young_f", "ランチの ハンバーグ定食、八百円ですね。"),
            ("young_m", "うん、安いね。僕は トンカツ定食、九百円に するよ。"),
            ("young_f", "あ、ランチは コーヒーを つけると プラス 百円、紅茶だと プラス 百五十円だって。"),
            ("young_m", "じゃあ、僕は コーヒーを つけるよ。"),
            ("young_f", "私は 紅茶に しようかな。あと、この 二百円の プリンも 一つ 頼んで 半分こに しない？"),
            ("young_m", "いいね！")
        ],
        "qs": [(
            "Listen to the two coworkers at a restaurant.",
            "二人の 合計は いくらですか。",
            ["2150円", "1950円", "1900円"],
            "hard",
            "হাম্বার্গ ৮০০ + তোনকাৎসু ৯০০ + কফি ১০০ + চা ১৫০ + পুডিং ২০০ = মোট ২১৫০円।"
        )]
    },
    {
        "id": "L2510",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("staff_m", "はい、居酒屋まるちゃんです。"),
            ("young_m", "すみません、今週の 土曜日の 夜 七時に、五人で 予約したいんですが。"),
            ("staff_m", "土曜日ですね。すみません、七時は いっぱいで、八時半からなら 空いて います。"),
            ("young_m", "うーん、八時半は ちょっと おそいなあ。六時半は どうですか。"),
            ("staff_m", "六時半は 大丈夫ですよ。お名前を お願いします。")
        ],
        "qs": [(
            "Listen to the phone call to a restaurant.",
            "男の人は 何時に 予約しましたか。",
            ["夜 6時半", "夜 7時", "夜 8時半"],
            "medium",
            "৭টায় সিট নেই, সাড়ে ৮টা দেরি হয়ে যায়, তাই সন্ধ্যা সাড়ে ৬টায় (夜6時半) রিজার্ভ করেছেন।"
        )]
    },
    {
        "id": "L2511",
        "sfx": "cafe",
        "opt_type": "photo",
        "photo_prompts": [
            "a wooden tray with grilled salmon, white rice, miso soup, and pickles",
            "a bowl of udon noodles in hot broth with tempura shrimp on top",
            "a plate of sushi nigiri with salmon, tuna, and tamago"
        ],
        "trap": "T1",
        "turns": [
            ("staff_f", "ご注文を どうぞ。"),
            ("calm_f", "さばの 焼き魚定食を お願いします。ご飯は 少なめで。"),
            ("staff_f", "申し訳ございません、さばは さきほど 売り切れて しまいました。しゃけか、天ぷらうどんは ございますが。"),
            ("calm_f", "じゃあ、しゃけの 焼き魚定食で お願いします。お味噌汁は ついて いますよね。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "女の人は 何を 注文しましたか。",
            ["しゃけの 焼き魚定食", "さばの 焼き魚定食", "天ぷらうどん"],
            "medium",
            "মহিলা সাবা মাছ চাইলেও সেটি শেষ হয়ে যাওয়ায় স্যামন মাছের গ্রিলড সেট মিল (しゃけの焼き魚定食) অর্ডার করেছেন।"
        )]
    },
    {
        "id": "L2512",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("young_m", "すみません、この 料理に エビは 入って いますか。私、エビの アレルギーが あるんです。"),
            ("staff_f", "確認して きますね。……お待たせしました。エビは 入って いませんが、同じ 油で エビの 天ぷらを 揚げて います。"),
            ("young_m", "そうですか。じゃあ、やめて おきます。サラダだけに します。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "男の人は どうして 料理を やめましたか。",
            ["エビを 揚げた 油を 使って いるから", "料理に エビが 入って いるから", "サラダが すごく 食べたくなったから"],
            "hard",
            "চিংড়ি সরাসরি না থাকলেও চিংড়ি ভাজার তেল ব্যবহার করা হয়েছে বলে (同じ油で揚げている) খাবারটি বাতিল করেছেন।"
        )]
    },
    {
        "id": "L2513",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("young_f", "すみません、お会計を お願いします。"),
            ("staff_m", "はい、全部で 四千八百円に なります。"),
            ("young_m", "あ、別々に はらっても いいですか。僕は さっき コーヒー代 二百円を 多めに はらったから、二千三百円で いい？"),
            ("young_f", "そうだね。じゃあ 私が 二千五百円 はらうよ。"),
            ("staff_m", "はい、承知いたしました。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "女の人は いくら はらいますか。",
            ["2500円", "2400円", "2300円"],
            "hard",
            "মোট ৪৮০০ ইয়েনের মধ্যে ছেলেটি ২৩০০ ইয়েন দেবেন, তাই মেয়েটি ২৫০০ ইয়েন (2500円) দেবেন।"
        )]
    },
    {
        "id": "L2514",
        "sfx": "cafe",
        "opt_type": "photo",
        "photo_prompts": [
            "a bento takeout box with fried chicken and rice wrapped in a bag",
            "a ceramic plate of pasta with tomato sauce on a restaurant table",
            "a bowl of beef gyudon rice with pickled ginger on a table"
        ],
        "trap": "T12",
        "turns": [
            ("staff_f", "いらっしゃいませ。店内で お召し上がりですか。"),
            ("young_m", "はい、ここで……あ、すみません、急に 電話が 来て 会社に 戻らなきゃ。持ち帰りに できますか。"),
            ("staff_f", "はい、できますよ。パスタは 持ち帰りできませんが、からあげ弁当なら 十分ほどで できます。"),
            ("young_m", "十分ですね、大丈夫です。それで お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "男の人は どう しますか。",
            ["からあげ弁当を 持ち帰る", "店内で パスタを 食べる", "急いで 会社へ そのまま 帰る"],
            "medium",
            "হঠাৎ ফোন আসায় দোকানে না খেয়ে ১০ মিনিট অপেক্ষা করে কারাআগে বেন্তো টেকআউট (からあげ弁当を持ち帰る) করবেন।"
        )]
    },
    {
        "id": "L2515",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("staff_m", "お水は セルフサービスに なって おります。あちらの 機械から どうぞ。"),
            ("young_f", "あ、わかりました。温かい お茶も 無料ですか。"),
            ("staff_m", "はい、お水と 温かい お茶は 無料ですが、冷たい 烏龍茶は 有料ですので ご注意ください。コップは 機械の となりに ございます。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "この お店で 無料なのは どれですか。",
            ["お水と 温かい お茶", "お水だけ", "冷たい 烏龍茶と お水"],
            "medium",
            "পানি ও গরম চা সেলফ-সার্ভিস এবং ফ্রি, কিন্তু ঠান্ডা উ-লং চায়ের জন্য টাকা দিতে হয়।"
        )]
    },
    {
        "id": "L2516",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T8",
        "turns": [
            ("young_m", "わあ、この ラーメン、ボリュームが すごいね。大盛りに しなくて よかった。"),
            ("young_f", "ほんとだね。私は いつもどおり 麺を 半分に して もらったよ。その代わり、煮卵を つけたんだ。"),
            ("young_m", "あ、それ いいね。僕も 次は そう しよう。")
        ],
        "qs": [(
            "Listen to the two friends at a ramen shop.",
            "女の人は どんな ラーメンを 頼みましたか。",
            ["麺が 半分で 煮卵が ある ラーメン", "大盛りの ラーメン", "普通の ラーメン"],
            "medium",
            "মহিলা অর্ধেক নুডুলস আর সেদ্ধ ডিম (麺を半分、煮卵をつけた) অর্ডার করেছেন।"
        )]
    },
    {
        "id": "L2517",
        "sfx": "cafe",
        "opt_type": "card",
        "card_spec": "receipt_slip",
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、この レシートなんですけど、三百円の ウーロン茶が 二つに なって いますよ。"),
            ("staff_f", "あ、本当ですね。大変 申し訳ございません。お一つだけ でしたよね。"),
            ("young_f", "はい。三百五十円の オレンジジュースと ウーロン茶が 一つずつ、それと ケーキが 四百五十円です。"),
            ("staff_f", "すぐに 打ち直します。さきほど 千五百円 いただきましたので、正しい おつりの 四百円を お渡ししますね。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant register.",
            "正しい 合計金額は いくらですか。",
            ["1100円", "1400円", "1500円"],
            "hard",
            "উ-লং চা ৩০০ + অরেঞ্জ জুস ৩৫০ + কেক ৪৫০ = সঠিক মোট ১১০০ ইয়েন (1100円); ১৫০০ ইয়েন দিয়েছিলেন বলে ৪০০ ইয়েন ফেরত পাবেন।"
        )]
    },
    {
        "id": "L2518",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_m", "すみません、まだ 注文できますか。"),
            ("staff_m", "はい、大丈夫ですよ。お飲み物の ラストオーダーは 十時半、お料理は 十時までです。いま 九時四十五分ですので、お早めに どうぞ。"),
            ("young_m", "あ、じゃあ 急いで 焼き鳥を 頼みます。")
        ],
        "qs": [(
            "Listen to the conversation at an izakaya.",
            "お料理の ラストオーダーは 何時ですか。",
            ["夜 10時", "夜 10時半", "夜 9時45分"],
            "medium",
            "পানীয়ের লাস্ট অর্ডার সাড়ে ১০টা হলেও খাবারের (お料理) লাস্ট অর্ডার রাত ১০টা।"
        )]
    },
    {
        "id": "L2519",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("young_f", "今度の 歓迎会、どの お店に しようか。"),
            ("young_m", "駅前の イタリアンは どう？ おしゃれだし、ピザも おいしいよ。"),
            ("young_f", "あそこは 十五人も 入らないよ。やっぱり 駅の 南口の 居酒屋さんかな。個室が あるし。"),
            ("young_m", "そうだね。飲み放題も あるし、そこに 決めよう。")
        ],
        "qs": [(
            "Listen to the two coworkers planning a party.",
            "二人は どの お店に 決めましたか。",
            ["駅の 南口の 居酒屋", "駅前の イタリアン", "会社に 近い カフェ"],
            "medium",
            "ইতালিয়ান রেস্তোরাঁয় ১৫ জন ধরবে না, তাই স্টেশনের দক্ষিণ গেটের প্রাইভেট রুমওয়ালা ইজাকায়ায় (南口の居酒屋) ঠিক করেছেন।"
        )]
    },
    {
        "id": "L2520",
        "sfx": "cafe",
        "opt_type": "photo",
        "photo_prompts": [
            "a wooden table with a small gas stove and a hot pot of nabe stew",
            "a charcoal grill on a table with slices of yakiniku beef",
            "a sushi conveyor belt with small colorful plates"
        ],
        "trap": "none",
        "turns": [
            ("young_m", "きょうは 寒いから、みんなで 温かい 鍋を 食べようよ。"),
            ("young_f", "賛成！ 野菜も たくさん 食べられるしね。")
        ],
        "qs": [(
            "Listen to the two friends talking.",
            "二人は 今日 何を 食べますか。",
            ["鍋", "焼肉", "回転寿司"],
            "easy",
            "আজ ঠান্ডা পড়েছে তাই সবাই মিলে গরম নাবে (鍋) খাবেন।"
        )]
    },
    {
        "id": "L2521",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("staff_f", "いらっしゃいませ。おタバコは お吸いに なりますか。"),
            ("young_m", "あ、僕は 吸いません。禁煙席で お願いします。"),
            ("staff_f", "かしこまりました。ただ、いま 禁煙席が 満席でして、十分ほど お待ち いただくことに なります。"),
            ("young_m", "そうですか。じゃあ、待ちますよ。いそいで いませんから。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "男の人は これから どう しますか。",
            ["10分ほど 待って 禁煙席に 座る", "喫煙席に 座る", "別の お店に 行く"],
            "medium",
            "ধূমপানমুক্ত আসন (禁煙席) এখন পূর্ণ হলেও তাড়াহুড়ো নেই বলে ১০ মিনিট অপেক্ষা করবেন।"
        )]
    },
    {
        "id": "L2522",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T6",
        "turns": [
            ("young_f", "すみません、お箸を 落として しまいました。新しいのを いただけますか。"),
            ("staff_m", "はい、ただいま お持ちします。おしぼりも もう 一つ お持ちしましょうか。"),
            ("young_f", "あ、おしぼりは 大丈夫です。お箸と、あと 友達用に スプーンも 一つ お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "店員は 何を 持って 来ますか。",
            ["新しい お箸と スプーン", "新しい お箸だけ", "お箸と おしぼり"],
            "medium",
            "ওশিবোরি লাগবে না, তবে নতুন চপস্টিক এবং বন্ধুর জন্য একটি চামচ (新しいお箸とスプーン) আনতে বলেছেন।"
        )]
    },
    {
        "id": "L2523",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_m", "すみません、この ランチは 土曜日も やって いますか。"),
            ("staff_f", "ランチメニューは 月曜日から 金曜日までなんです。ただし、祝日の 場合は 通常メニューに なります。"),
            ("young_m", "じゃあ、今週の 金曜日は 祝日だから、ランチは ないんですね。"),
            ("staff_f", "はい。でも、日曜日は お得な ファミリーセットが ありますよ。")
        ],
        "qs": [
            (
                "Listen to the conversation at a restaurant.",
                "今週の 金曜日に お得な ランチメニューは 食べられますか。",
                ["いいえ、祝日なので 食べられない", "はい、金曜日なので 食べられる", "はい、ファミリーセットが 食べられる"],
                "hard",
                "লাঞ্চ মেনু সোমবার থেকে শুক্রবার হলেও সরকারি ছুটির দিনে (祝日) থাকে না, আর এই শুক্রবার ছুটির দিন।"
            ),
            (
                "Listen again.",
                "日曜日は どんな サービスが ありますか。",
                ["お得な ファミリーセットが ある", "ランチメニューが 半額になる", "飲み物が 無料になる"],
                "medium",
                "রবিবারে সাশ্রয়ী ফ্যামিলি সেট (ファミリーセット) পাওয়া যায়।"
            )
        ]
    },
    {
        "id": "L2524",
        "sfx": "cafe",
        "opt_type": "photo",
        "photo_prompts": [
            "a bowl of white rice with tonkatsu breaded pork cutlet and shredded cabbage",
            "a bowl of soba noodles in cold dipping sauce with green onions",
            "a plate of omurice omelet wrapped around ketchup rice"
        ],
        "trap": "T5",
        "turns": [
            ("young_f", "ねえ、どれに した？ 私は オムライスに しようかな。"),
            ("young_m", "僕は そばに したよ。きのう トンカツを 食べたばかりだから、さっぱりした ものが よくて。"),
            ("young_f", "あ、いいね。私も 急に そばが 食べたくなって きちゃった。同じのに する！")
        ],
        "qs": [(
            "Listen to the two friends at a restaurant.",
            "女の人は 何を 食べますか。",
            ["そば", "オムライス", "トンカツ"],
            "medium",
            "প্রথমে অমুরাইস ভেবেছিলেন, কিন্তু বন্ধুর কথা শুনে তিনিও সোবা (そば) অর্ডার করছেন।"
        )]
    },
    {
        "id": "L2525",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("staff_m", "お待たせいたしました。こちら チーズハンバーグです。ソースは もう かかって おります。"),
            ("young_m", "わあ、おいしそう。すみません、フォークと ナイフは どこに ありますか。"),
            ("staff_m", "フォークは テーブルの 右側の 箱の 中に 入って おります。ナイフは 使いませんので ご用意して おりません。お箸も 同じ 箱に ありますよ。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "テーブルの 右側の 箱の 中に 何が 入って いますか。",
            ["フォークと お箸", "フォークと ナイフ", "ナイフと スプーン"],
            "medium",
            "টেবিলের ডান দিকের বাক্সে কাঁটাচামচ ও চপস্টিক (フォークとお箸) আছে; ছুরি রাখা হয়নি।"
        )]
    },

    # --- CAFES (L2526-L2540) ---
    {
        "id": "L2526",
        "sfx": "cafe",
        "opt_type": "photo",
        "photo_prompts": [
            "a tall clear plastic cup of iced matcha green tea latte with milk",
            "a small paper cup of hot espresso coffee",
            "a tall glass of iced lemon tea with a lemon slice"
        ],
        "trap": "T1",
        "turns": [
            ("staff_f", "いらっしゃいませ。ご注文を お伺いします。"),
            ("young_f", "えーと、アイスレモンティーの Mサイズを お願いします。"),
            ("staff_f", "アイスレモンティーの Mですね。店内で お召し上がりですか。"),
            ("young_f", "はい。あ、やっぱり 抹茶ラテに 変えても いいですか。冷たいので、Lサイズで。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "女の人は 何を 飲みますか。",
            ["冷たい 抹茶ラテの Lサイズ", "アイスレモンティーの Mサイズ", "温かい 抹茶ラテの Mサイズ"],
            "medium",
            "প্রথমে আইস লেমন টি অর্ডার করলেও পরে ঠান্ডা মাচ্চা লাতের L সাইজে (冷たい抹茶ラテのLサイズ) পরিবর্তন করেছেন।"
        )]
    },
    {
        "id": "L2527",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("staff_m", "お持ち帰りですか、店内ですか。"),
            ("young_m", "持ち帰りで お願いします。カフェラテを 二つ ください。"),
            ("staff_m", "はい、カフェラテは 持ち帰りですと 一つ 四百三十円です。店内は 四百四十円ですが。"),
            ("young_m", "あ、一つは 自分の ボトルに 入れて もらえますか。"),
            ("staff_m", "かしこまりました。マイボトルは 二十円引きに なりますので、全部で 八百四十円です。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "男の人は 全部で いくら はらいますか。",
            ["840円", "860円", "880円"],
            "hard",
            "টেকআউট লাতে ৪৩০×২ = ৮৬০ ইয়েন, তার মধ্যে ১টিতে মাই-বোতলের ২০ ইয়েন ছাড় বাদ দিলে ৮৪০ ইয়েন (840円)।"
        )]
    },
    {
        "id": "L2528",
        "sfx": "cafe",
        "opt_type": "card",
        "card_spec": "cafe_sign",
        "trap": "T3",
        "turns": [
            ("young_f", "すみません、ここで パソコンを 使いたいんですが、Wi-Fiは ありますか。"),
            ("staff_f", "はい、無料の Wi-Fiが ありますよ。パスワードは レシートの 下に 書いて あります。"),
            ("young_f", "ありがとうございます。コンセントも ありますか。"),
            ("staff_f", "はい、窓側の カウンター席だけに ございます。いま 二席 空いて いますよ。真ん中の テーブル席には ありません。")
        ],
        "qs": [
            (
                "Listen to the conversation at a cafe.",
                "Wi-Fiの パスワードは どこに ありますか。",
                ["レシートの 下", "壁の ポスター", "メニューの 裏"],
                "easy",
                "ওয়াই-ফাই পাসওয়ার্ড রসিদের নিচে (レシートの下) লেখা আছে।"
            ),
            (
                "Listen again.",
                "コンセントを 使いたい 人は どこに 座りますか。",
                ["窓側の カウンター席", "店の 真ん中の テーブル席", "どこに 座っても いい"],
                "medium",
                "শুধুমাত্র জানালার দিকের কাউন্টার সিটে (窓側のカウンター席) পাওয়ার আউটলেট আছে, মাঝের টেবিলে নেই।"
            )
        ]
    },
    {
        "id": "L2529",
        "sfx": "cafe",
        "opt_type": "photo",
        "photo_prompts": [
            "a golden croissant pastry on a small white plate",
            "a slice of yellow cheesecake with a fork on a plate",
            "a chocolate muffin in a paper cup on a plate"
        ],
        "trap": "elimination",
        "turns": [
            ("young_m", "コーヒーと 一緒に 何か 甘いもの 食べようかな。"),
            ("staff_m", "いま チョコケーキと チーズケーキと クロワッサンが ありますよ。"),
            ("young_m", "うーん、チョコは さっき 食べたばかりだし、クロワッサンは 甘くないよね。"),
            ("staff_m", "じゃあ、チーズケーキは いかがですか。人気ですよ。"),
            ("young_m", "それに します。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "男の人は 何を 食べますか。",
            ["チーズケーキ", "クロワッサン", "チョコケーキ"],
            "medium",
            "চকলেট একটু আগে খেয়েছেন আর ক্রোয়াসঁ মিষ্টি নয়, তাই চিজকেক (チーズケーキ) অর্ডার করছেন।"
        )]
    },
    {
        "id": "L2530",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("young_f", "すみません、アイスコーヒーを 一つ。お砂糖は いりませんが、ミルクは 少し 入れたいです。"),
            ("staff_f", "かしこまりました。ストローも おつけしますか。"),
            ("young_f", "あ、ストローは 大丈夫です。ふただけ お願いします。"),
            ("staff_f", "はい。ミルクは カウンターの 右側に 置いて ありますので、ご自由に お使い ください。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "女の人は 店員に 何を して もらいますか。",
            ["アイスコーヒーに ふたを つける", "アイスコーヒーに ミルクを 入れる", "ストローを つける"],
            "medium",
            "দুধ নিজে কাউন্টার থেকে নেবেন এবং স্ট্র লাগবে না, শুধু ঢাকনা (ふた) লাগিয়ে দিতে বলেছেন।"
        )]
    },
    {
        "id": "L2531",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_m", "あのう、モーニングセットは 何時まで ですか。"),
            ("staff_m", "朝の 七時から 十時までです。いま 十時五分なので、すみません、終わって しまいました。"),
            ("young_m", "あちゃー、五分 おそかったか。じゃあ、普通の トーストを お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "男の人は どうして モーニングセットを 頼めませんでしたか。",
            ["10時を 5分 すぎて いたから", "売り切れて いたから", "日曜日だったから"],
            "medium",
            "মর্নিং সেট ১০টা পর্যন্ত, কিন্তু এখন ১০টা বেজে ৫ মিনিট (10時5分) হওয়ায় অর্ডার করতে পারেননি।"
        )]
    },
    {
        "id": "L2532",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T8",
        "turns": [
            ("young_f", "あ、カップを 持って くると 二十円 引きに なるんですね。"),
            ("staff_f", "はい、マイボトルを お持ちの お客様は 二十円引きです。"),
            ("young_m", "へえ、いいね。僕は 今日 忘れたから 普通の カップで いいや。"),
            ("young_f", "私は かばんに 入ってるよ！ これで お願いします。")
        ],
        "qs": [(
            "Listen to the two friends at a cafe.",
            "二人は どう しますか。",
            ["女の人だけ 二十円引きに なる", "二人とも 二十円引きに なる", "二人とも 普通の 値段で 買う"],
            "medium",
            "ছেলেটি বোতল ভুলে এসেছে, কিন্তু মেয়েটির ব্যাগে মাই-বোতল আছে তাই শুধু মেয়েটি (女の人だけ) ২০ ইয়েন ছাড় পাবেন।"
        )]
    },
    {
        "id": "L2533",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_m", "すみません、この カフェは 予約できますか。あしたの 土曜日に 四人で 来たいんですが。"),
            ("staff_m", "平日は お電話で 予約できますが、土曜日と 日曜日は 予約を 受け付けて いないんです。並んだ 順番に ご案内して います。"),
            ("young_m", "そうなんですね。土日は かなり 混みますか。"),
            ("staff_m", "ええ、特に 午後 二時から 四時ごろは 二十分くらい 待つことが 多いです。午前中なら すぐ 入れますよ。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "男の人が あした この カフェに 入るには どう しますか。",
            ["お店に 行って 順番に 並ぶ", "今日 電話で 予約する", "平日に 予約を 変える"],
            "hard",
            "সপ্তাহের দিনগুলোতে ফোনে বুক করা গেলেও শনি ও রবিবারে রিজার্ভেশন নেই, তাই কাল শনিবার লাইনে দাঁড়িয়ে (順番に並ぶ) ঢুকতে হবে।"
        )]
    },
    {
        "id": "L2534",
        "sfx": "cafe",
        "opt_type": "photo",
        "photo_prompts": [
            "a sandwich made with white bread, lettuce, egg salad, and ham",
            "two thick slices of toasted white bread with butter and jam",
            "a hot dog bun with a grilled sausage and ketchup"
        ],
        "trap": "none",
        "turns": [
            ("staff_f", "パンの メニューは トーストと サンドイッチと ホットドッグが ございます。"),
            ("young_f", "朝ごはんを 食べて いないので、野菜も 入っている サンドイッチに します。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "女の人は 何を 注文しますか。",
            ["サンドイッチ", "トースト", "ホットドッグ"],
            "easy",
            "সবজিও আছে বলে স্যান্ডউইচ (サンドイッチ) অর্ডার করেছেন।"
        )]
    },
    {
        "id": "L2535",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_m", "すみません、さっき ここで 白い 帽子を 忘れなかったでしょうか。レジの 横に 置いたと 思うんですが。"),
            ("staff_m", "レジの 横には ありませんでしたね……あ、窓の 近くの いすの 下に 落ちて いましたよ。ちょっと 待って くださいね。"),
            ("young_m", "あ、それです！ たすかりました。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "男の人の 帽子は どこに ありましたか。",
            ["窓の 近くの いすの 下", "レジの 横", "トイレの 中"],
            "medium",
            "রেজিস্টারের পাশে রেখেছিলেন ভেবেছিলেন, কিন্তু সেটি জানালার কাছের চেয়ারের নিচে (窓の近くのいすの下) পড়ে ছিল।"
        )]
    },
    {
        "id": "L2536",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "この ケーキセット、すごく お得だよ。好きな ケーキと 飲み物で 七百円だって。"),
            ("young_m", "ほんとだ。でも、僕は さっき お昼を たくさん 食べたから ケーキは いいかな。"),
            ("young_f", "あ、でも 飲み物 だけでも 四百五十円するよ。それなら セットの ほうが 得じゃない？"),
            ("young_m", "うーん、じゃあ 僕は 紅茶だけに するよ。コーヒーを 飲むと 夜 眠れなくなるんだ。"),
            ("young_f", "わかった。じゃあ 私だけ ケーキセットに するね。")
        ],
        "qs": [(
            "Listen to the two friends at a cafe.",
            "男の人は 何を 注文しますか。",
            ["紅茶だけ", "コーヒーだけ", "ケーキセット"],
            "hard",
            "দুপুরে বেশি খেয়েছেন বলে কেক নেবেন না, আর কফি খেলে রাতে ঘুম হয় না বলে শুধু চা (紅茶だけ) অর্ডার করবেন।"
        )]
    },
    {
        "id": "L2537",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_f", "お客さま、すみません。いま お席が 混み合って おりますので、ご利用は 二時間までと なって おります。"),
            ("young_f", "あ、はい。いま 一時ですから、三時までですね。"),
            ("staff_f", "はい、ご協力 よろしく お願いします。なお、おかわりを ご注文された 場合でも 時間は 同じです。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "女の人は 何時まで この お店に いられますか。",
            ["午後 3時まで", "午後 2時まで", "おかわりを すれば 5時まで"],
            "medium",
            "সর্বোচ্চ ২ ঘণ্টা বসা যায়, এখন ১টা বাজে তাই ৩টা পর্যন্ত (午後3時まで) থাকতে পারবেন; রিফিল নিলেও সময় বাড়বে না।"
        )]
    },
    {
        "id": "L2538",
        "sfx": "cafe",
        "opt_type": "card",
        "card_spec": "shop_hours_board",
        "trap": "T3",
        "turns": [
            ("young_m", "あ、この カフェ、あした 休みですよ。"),
            ("young_f", "えっ、水曜日が 定休日なの？ 毎週？"),
            ("young_m", "うん、でも 祝日の 場合は 開いて いて、その 次の 日が 休みに なるって 書いて ある。"),
            ("young_f", "あしたは 普通の 水曜日だから、お休みだね。")
        ],
        "qs": [(
            "Listen to the two friends looking at a cafe sign.",
            "この カフェの 普通の 定休日は 何曜日ですか。",
            ["水曜日", "木曜日", "祝日"],
            "medium",
            "সাধারণত প্রতি বুধবার (水曜日) বন্ধ থাকে; ছুটির দিন হলে পরদিন বন্ধ হয়।"
        )]
    },
    {
        "id": "L2539",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("young_f", "すみません、お湯を すこし いただけますか。"),
            ("staff_m", "はい、こちらですね。熱いので お気をつけ ください。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "女の人は 何が ほしかったですか。",
            ["お湯", "冷たい 水", "氷"],
            "easy",
            "মহিলা একটু গরম পানি (お湯) চেয়েছেন।"
        )]
    },
    {
        "id": "L2540",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("young_m", "すみません、さっき 頼んだ カフェオレ、まだ でしょうか。"),
            ("staff_f", "申し訳ございません！ すぐ お作りします。あのう、ホットでしたよね？"),
            ("young_m", "いいえ、アイスです。氷を 少なめで お願いしました。"),
            ("staff_f", "大変 失礼いたしました。氷 少なめの アイスカフェオレ、すぐ お持ちします。")
        ],
        "qs": [(
            "Listen to the conversation at a cafe.",
            "男の人は 何を 注文して いましたか。",
            ["氷が 少ない アイスカフェオレ", "ホットカフェオレ", "氷が 多い アイスコーヒー"],
            "medium",
            "পুরুষটি কম বরফসহ আইস ক্যাফে ওলে (氷少なめのアイスカフェオレ) অর্ডার করেছিলেন।"
        )]
    },
    # --- KONBINI & SUPERMARKETS (L2541-L2555) ---
    {
        "id": "L2541",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_f", "いらっしゃいませ。お弁当は 温めますか。"),
            ("young_m", "あ、会社の レンジで 温めるので、そのままで いいです。"),
            ("staff_f", "かしこまりました。お箸は おつけしますか。"),
            ("young_m", "はい、同僚の 分も あるので、二膳 お願いします。あと、おしぼりも 二つ いただけますか。"),
            ("staff_f", "はい。袋は いかがなさいますか。"),
            ("young_m", "袋は マイバッグが ありますから いりません。")
        ],
        "qs": [(
            "Listen to the conversation at a convenience store.",
            "店員は 男の人に 何を 渡しますか。",
            ["お箸 二膳と おしぼり 二つ", "お箸 一膳と レジ袋", "温めた お弁当と お箸 二膳"],
            "hard",
            "বেন্তো গরম করবেন না এবং ব্যাগও নেবেন না, সহকর্মীর জন্য ২ জোড়া চপস্টিক ও ২টি ওশিবোরি (お箸二膳とおしぼり二つ) নেবেন।"
        )]
    },
    {
        "id": "L2542",
        "sfx": "konbini",
        "opt_type": "photo",
        "photo_prompts": [
            "a steamed white nikuman pork bun in a small convenience store paper wrapper",
            "a triangle tuna mayonnaise onigiri rice ball wrapped in plastic",
            "a cup of hot oden stew with daikon radish, egg, and konjac"
        ],
        "trap": "T1",
        "turns": [
            ("young_f", "すみません、レジの 横の 肉まんを 一つ ください。"),
            ("staff_m", "はい、肉まん お一つですね。あ、いま おでんも 二十円引きですよ。"),
            ("young_f", "えっ、本当ですか？ じゃあ、肉まんは やめて、おでんの だいこんと たまごに しようかな。"),
            ("staff_m", "はい、おでん 二つですね。")
        ],
        "qs": [(
            "Listen to the conversation at a convenience store.",
            "女の人は 何を 買いますか。",
            ["おでん", "肉まん", "おにぎり"],
            "medium",
            "প্রথমে নিকুমান চাইলেও ওদেন ২০ ইয়েন ছাড় শুনে ওদেন (おでん) কিনছেন।"
        )]
    },
    {
        "id": "L2543",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_m", "すみません、荷物を 送りたいんですが。"),
            ("staff_f", "はい、こちらに 伝票が ございますので、住所と お名前を 書いて ください。"),
            ("young_m", "あ、もう 家で 書いて きました。これです。"),
            ("staff_f", "ありがとうございます。では、大きさを 測りますね。あ、中に われものや スプレーなどは 入って いませんか。"),
            ("young_m", "いいえ、本と 服だけです。")
        ],
        "qs": [(
            "Listen to the conversation at a convenience store.",
            "男の人は これから 何を しますか。",
            ["店員が 荷物の 大きさを 測るのを 待つ", "店内で 伝票を 書く", "われもの注意の シールを 貼る"],
            "medium",
            "স্লিপ বাড়ি থেকে লিখে এনেছেন এবং ভেতরে ভঙ্গুর বা স্প্রে জাতীয় কিছু নেই, তাই কর্মচারীর মাপ নেওয়া (大きさを測る) পর্যন্ত অপেক্ষা করবেন।"
        )]
    },
    {
        "id": "L2544",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "すみません、この コピー機で 住民票は 出せますか。"),
            ("staff_m", "はい、マイナンバーカードが あれば 出せますよ。画面の 「行政サービス」を タッチして ください。"),
            ("young_f", "あ、これですね。二枚 ほしいんですが、いくらですか。"),
            ("staff_m", "一枚 二百円なので 四百円です。ただ、その 機械は 千円札が 使えないので、ここで くずして いきましょうか。"),
            ("young_f", "あ、ちょうど 百円玉しか 持って ないんです。お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a convenience store.",
            "女の人は コピー機を 使う 前に 何を しますか。",
            ["レジで 千円札を 小銭に かえる", "パスポートを 取りに 帰る", "機械に 千円札を 入れる"],
            "hard",
            "২ কপি বের করতে ৪০০ ইয়েন লাগবে, কিন্তু মেশিনে ১০০০ ইয়েনের নোট চলে না বলে আগে রেজিস্টারে খুচরো করে নেবেন (千円札を小銭にかえる)।"
        )]
    },
    {
        "id": "L2545",
        "sfx": "none",
        "opt_type": "card",
        "card_spec": "supermarket_sale_sign",
        "trap": "T2",
        "turns": [
            ("young_f", "あ、この お刺身、半額の シールが 貼って あるよ！"),
            ("young_m", "ほんとだ。もとは 六百円だから、三百円だね。買おうよ。"),
            ("young_f", "うん。あと、この 野菜サラダは 百八十円が 五十円引きに なってる。"),
            ("young_m", "じゃあ、両方 カゴに 入れよう。")
        ],
        "qs": [(
            "Listen to the couple at a supermarket.",
            "二人は お刺身と サラダで いくら はらいますか。",
            ["430円", "780円", "350円"],
            "hard",
            "সাশিমি ৬০০-এর অর্ধেক ৩০০円 + সালাদ ১৮০ থেকে ৫০ ছাড়ে ১৩০円 = মোট ৪৩০円।"
        )]
    },
    {
        "id": "L2546",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a carton of fresh milk with an expiry date label on top",
            "a loaf of sliced white sandwich bread in a clear plastic bag",
            "a carton of ten white chicken eggs in a clear plastic tray"
        ],
        "trap": "T5",
        "turns": [
            ("young_m", "牛乳を 買うときは、奥の ほうから 取った ほうが いいよ。"),
            ("young_f", "どうして？"),
            ("young_m", "手前に あるのは 賞味期限が 近い ものが 多いからね。でも、今日 すぐ 飲むなら 手前でも いいんだけど。"),
            ("young_f", "うちは 三日くらい かかるから、奥のを 取ろう。")
        ],
        "qs": [(
            "Listen to the couple at a supermarket.",
            "二人は どの 牛乳を 買いますか。",
            ["奥に ある 新しい 牛乳", "手前に ある 牛乳", "一番 安い 牛乳"],
            "medium",
            "৩ দিনের মতো লাগবে খেতে, তাই পেছনের দিকে থাকা মেয়াদ বেশি এমন দুধ (奥にある牛乳) নেবে।"
        )]
    },
    {
        "id": "L2547",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "elimination",
        "turns": [
            ("staff_f", "すみません、こちらの レジは 現金専用です。PayPayや クレジットカードは あちらの セルフレジを お使い ください。"),
            ("young_m", "あ、そうなんですか。PayPayで はらいたいので、あっちへ 行きます。……あれ、すみません、スマホの 充電が 切れて しまいました。"),
            ("staff_f", "お困りですね。現金は お持ちですか。"),
            ("young_m", "いま 現金は 足りないので、やっぱり セルフレジで クレジットカードで はらいます。")
        ],
        "qs": [(
            "Listen to the conversation at a supermarket.",
            "男の人は どこで 何で はらいますか。",
            ["セルフレジで クレジットカードで はらう", "セルフレジで PayPayで はらう", "現金専用の レジで 現金で はらう"],
            "hard",
            "ফোনের চার্জ শেষ হয়ে যাওয়ায় PayPay ব্যবহার করতে পারবেন না এবং নগদ টাকাও কম, তাই সেলফ-চেকআউটে ক্রেডিট কার্ডে (セルフレジでクレジットカード) দেবেন।"
        )]
    },
    {
        "id": "L2548",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_f", "すみません、コンサートの チケットを 受け取りたいんですが。"),
            ("staff_m", "はい、あちらの 機械で 予約番号を 入れて、出てきた 紙を レジへ お持ち ください。"),
            ("young_f", "あ、紙は もう 出しました。これです。"),
            ("staff_m", "ありがとうございます。では、こちらに サインを お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a convenience store.",
            "女の人は これから 何を しますか。",
            ["紙に サインを する", "機械で 予約番号を 入れる", "お金を もう 一度 はらう"],
            "medium",
            "মেশিন থেকে কাগজ আগেই বের করে এনেছেন, এখন স্লিপে সাইন (サインをする) করবেন।"
        )]
    },
    {
        "id": "L2549",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a bunch of yellow bananas in a supermarket produce section",
            "a bag of red apples in a supermarket produce section",
            "a net bag of orange mikan tangerines in a supermarket"
        ],
        "trap": "elimination",
        "turns": [
            ("young_f", "果物を 買って 帰ろうか。りんごは どう？"),
            ("young_m", "りんごは きのう 友達に もらったのが まだ 冷蔵庫に あるよ。"),
            ("young_f", "あ、そうだった。じゃあ、みかんか バナナだね。"),
            ("young_m", "みかんは 皮を むくのが ラクだし、いま 旬で 甘いよ。みかんに しよう。")
        ],
        "qs": [(
            "Listen to the couple at a supermarket.",
            "二人は どの 果物を 買いますか。",
            ["みかん", "りんご", "バナナ"],
            "medium",
            "আপেল ফ্রিজে আছে, আর এখন মিকানের মৌসুম ও খোসা ছাড়ানো সহজ বলে মিকান (みかん) কিনবে।"
        )]
    },
    {
        "id": "L2550",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_m", "すみません、電気代の 支払いは ここで できますか。"),
            ("staff_f", "はい、できますよ。ただ、お支払いは 現金のみに なります。"),
            ("young_m", "えっ、スイカや クレジットカードは 使えないんですか。"),
            ("staff_f", "申し訳ございません、公共料金は 現金だけなんです。なお、ポイントも つきません。")
        ],
        "qs": [(
            "Listen to the conversation at a convenience store.",
            "電気代を はらうときに 気をつける ことは 何ですか。",
            ["現金だけで はらえて、ポイントは つかない", "スイカでも はらえる", "ポイントが 二倍 つく"],
            "medium",
            "বিদ্যুৎ বিল কেবল নগদ টাকায় (現金だけ) দেওয়া যায় এবং এতে কোনো পয়েন্ট পাওয়া যায় না।"
        )]
    },
    {
        "id": "L2551",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T6",
        "turns": [
            ("young_f", "すみません、しょうゆと お酢は どこに ありますか。"),
            ("staff_m", "しょうゆは 五番の 通路の 真ん中あたりに ございます。みそと お酒と 同じ 棚です。"),
            ("young_f", "五番ですね。お酢も そこですか。"),
            ("staff_m", "いいえ、先週から お酢は 四番の 通路の サラダドレッシングの となりに 移りました。")
        ],
        "qs": [(
            "Listen to the conversation at a supermarket.",
            "お酢は どこに ありますか。",
            ["4番の 通路", "5番の 通路", "お酒と 同じ 棚"],
            "hard",
            "সয়া সস ৫ নম্বর আইলে থাকলেও ভিনেগার গত সপ্তাহ থেকে ৪ নম্বর আইলে (4番の通路) সালাদ ড্রেসিংয়ের পাশে সরানো হয়েছে।"
        )]
    },
    {
        "id": "L2552",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_f", "いらっしゃいませ。ホットコーヒーの レギュラーですね。百二十円です。"),
            ("young_m", "あ、やっぱり アイスコーヒーの Lサイズに します。二百円ですよね。あと、この 百五十円の チョコパンも。"),
            ("staff_f", "はい、全部で 三百五十円です。アイスコーヒーは 冷凍庫から 氷入りの カップを ご自分で 取って、あちらの マシンで 入れて ください。"),
            ("young_m", "わかりました。レシートも ください。")
        ],
        "qs": [(
            "Listen to the conversation at a convenience store.",
            "男の人は これから アイスコーヒーを どう しますか。",
            ["冷凍庫から 氷入りの カップを 取って マシンで 入れる", "店員から 白い カップを もらって 入れる", "店員に 作って もらう"],
            "hard",
            "আইস কফি L-সাইজে বদলে নিয়েছেন, এবং নিজে ফ্রিজার থেকে বরফসহ কাপ নিয়ে মেশিনে (冷凍庫から氷入りのカップを取ってマシンで入れる) ভরবেন।"
        )]
    },
    {
        "id": "L2553",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a large plastic bottle of green tea 2 liters in a supermarket",
            "a small 500ml plastic bottle of mineral water",
            "a six-pack of canned beer on a supermarket shelf"
        ],
        "trap": "T8",
        "turns": [
            ("young_m", "週末、みんなで バーベキューするんだよね。飲み物は 僕が 買って 行くよ。"),
            ("young_f", "ありがとう。二リットルの お茶を 三本 お願いできる？ ビールは 鈴木さんが 持って くるって。"),
            ("young_m", "了解！ お水は いらない？"),
            ("young_f", "うん、お茶だけで いいよ。")
        ],
        "qs": [(
            "Listen to the two friends planning a barbecue.",
            "男の人は 何を 買って 行きますか。",
            ["2リットルの お茶", "ビール", "小さい お水"],
            "medium",
            "বিয়ার সুজুকি আনবেন, পানি লাগবে না, তাই ছেলেটি ২ লিটারের চা (2リットルのお茶) কিনে নিয়ে যাবে।"
        )]
    },
    {
        "id": "L2554",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("young_f", "すみません、宅急便を 出したいんですが、一番 小さい 箱は ありますか。"),
            ("staff_m", "はい、六十サイズが 百二十円です。でも、ご自分で 袋や 箱に 入れて 持って 来ても いいですよ。"),
            ("young_f", "あ、もう 紙袋に 入れて あるんです。これで 送れますか。"),
            ("staff_m", "はい、しっかり 閉じて あれば 大丈夫ですよ。")
        ],
        "qs": [(
            "Listen to the conversation at a convenience store.",
            "女の人は 箱を 買いますか。",
            ["いいえ、自分の 紙袋で 送る", "はい、120円の 箱を 買う", "いいえ、送るのを やめる"],
            "medium",
            "নিজের কাগজের ব্যাগে আগেই ভরে এনেছেন, তাই বক্স না কিনে ওই ব্যাগেই পাঠাবেন (自分の紙袋で送る)।"
        )]
    },
    {
        "id": "L2555",
        "sfx": "none",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("young_m", "すみません、ポイントカードを 忘れたんですが、あとから ポイントを つけられますか。"),
            ("staff_f", "はい、一週間以内に この レシートと カードを サービスカウンターへ お持ち ください。")
        ],
        "qs": [(
            "Listen to the conversation at a supermarket.",
            "あとから ポイントを つけるには 何が 必要ですか。",
            ["レシートと ポイントカード", "レシートだけ", "身分証明書"],
            "easy",
            "১ সপ্তাহের মধ্যে রসিদ ও পয়েন্ট কার্ড (レシートとポイントカード) সার্ভিস কাউন্টারে আনতে হবে।"
        )]
    },

    # --- PUBLIC ANNOUNCEMENTS A3 (L2556-L2569) ---
    {
        "id": "L2556",
        "sfx": "station",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("announcer_m", "まもなく、三番線に 東京行きの 急行電車が まいります。黄色い 点字ブロックの 内側まで お下がり ください。なお、この 電車は 品川には 止まりませんので ご注意ください。")
        ],
        "qs": [
            (
                "Listen to the station announcement.",
                "電車は 何番線に 来ますか。",
                ["3番線", "1番線", "2番線"],
                "easy",
                "ট্রেন ৩ নম্বর প্ল্যাটফর্মে (3番線) আসবে।"
            ),
            (
                "Listen again.",
                "この 電車に ついて 正しいのは どれですか。",
                ["品川には 止まらない", "品川に 止まる", "各駅停車である"],
                "medium",
                "এই এক্সপ্রেস ট্রেনটি শিনাগাওয়াতে থামবে না (品川には止まりません)।"
            )
        ]
    },
    {
        "id": "L2557",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("announcer_f", "本日も さくらデパートに ご来店いただき、誠に ありがとうございます。ただいま 地下一階の 食品売り場では、焼きたての パンの タイムセールを 行って おります。パンの セールは 夜 六時までです。また、お弁当の 割引は 夜 七時から 始まりますので、ぜひ お立ち寄り ください。")
        ],
        "qs": [
            (
                "Listen to the department store announcement.",
                "タイムセールは どこで やって いますか。",
                ["地下 1階", "1階", "屋上"],
                "easy",
                "টাইম সেল বেসমেন্ট ১ তলায় (地下1階) ফুড সেকশনে চলছে।"
            ),
            (
                "Listen again.",
                "お弁当が 安くなるのは 何時からですか。",
                ["夜 7時から", "夜 6時まで", "夜 6時から"],
                "medium",
                "রুটির সেল সন্ধ্যা ৬টা পর্যন্ত চলবে, আর বেন্তোর ডিসকাউন্ট শুরু হবে রাত ৭টা থেকে (夜7時から)।"
            )
        ]
    },
    {
        "id": "L2558",
        "sfx": "station",
        "opt_type": "card",
        "card_spec": "train_board",
        "trap": "T12",
        "turns": [
            ("announcer_m", "お客様に お知らせ いたします。ただいま 大雨の ため、北線の 電車が 十五分ほど おくれて おります。お急ぎの ところ 大変 ご迷惑を おかけいたします。なお、南線は 平常通り 運転して おります。")
        ],
        "qs": [(
            "Listen to the station announcement.",
            "どうして 北線の 電車が おくれて いますか。",
            ["大雨が 降って いるから", "強い 風が 吹いて いるから", "事故が あったから"],
            "medium",
            "ভারী বৃষ্টির কারণে (大雨のため) উত্তর লাইনের ট্রেন ১৫ মিনিট দেরি হচ্ছে।"
        )]
    },
    {
        "id": "L2559",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("announcer_f", "迷子の お知らせを いたします。白い くつを はいた、青い ぼうしの 男の子を 一階の サービスカウンターで お預かりして おります。お心当たりの 方は、一階の サービスカウンターまで お越し ください。")
        ],
        "qs": [(
            "Listen to the store announcement.",
            "迷子の 男の子は どんな ものを 身に つけて いますか。",
            ["青い ぼうしと 白い くつ", "白い ぼうしと 青い くつ", "赤い ぼうしと 白い くつ"],
            "medium",
            "হারিয়ে যাওয়া ছেলেটির পরনে নীল টুপি ও সাদা জুতা (青いぼうし、白いくつ) আছে।"
        )]
    },
    {
        "id": "L2560",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("announcer_m", "お客様に ご案内 申し上げます。当スーパーは、まもなく 閉店時間の 夜 九時と なります。なお、二階の 売り場は 八時半で 閉まって おりますので ご注意ください。あしたは 朝 九時から 営業いたしますが、来週の 月曜日は お休みと なります。")
        ],
        "qs": [(
            "Listen to the supermarket announcement.",
            "この お知らせに ついて 正しいのは どれですか。",
            ["二階の 売り場は もう 閉まって いる", "あしたは お休みである", "二階も 夜 9時まで 開いて いる"],
            "hard",
            "দোকান রাত ৯টায় বন্ধ হলেও ২ তলার সেকশন সাড়ে ৮টায় বন্ধ হয়ে গেছে; আগামীকাল সকাল ৯টায় খুলবে এবং পরের সোমবার বন্ধ থাকবে।"
        )]
    },
    {
        "id": "L2561",
        "sfx": "station",
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("announcer_f", "乗り場の 変更を お知らせ いたします。八時十分発、大阪行きの バスは、いつもの 四番乗り場では なく、六番乗り場から 出発いたします。お乗り遅れの ないよう ご注意 ください。")
        ],
        "qs": [(
            "Listen to the bus terminal announcement.",
            "大阪行きの バスは どこから 出発しますか。",
            ["6番乗り場", "4番乗り場", "8番乗り場"],
            "medium",
            "স্বাভাবিক ৪ নম্বর গেটের বদলে আজ ৬ নম্বর গেট (6番乗り場) থেকে ছাড়বে।"
        )]
    },
    {
        "id": "L2562",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("announcer_m", "本日は みどり市民病院を ご利用いただき、ありがとうございます。受付時間は 午前 八時半から 十一時半まで、午後は 二時から 五時までです。ただし、水曜日の 午後は 休診です。初めて 受診される 方は、受付終了の 三十分前までに お越し ください。")
        ],
        "qs": [(
            "Listen to the hospital announcement.",
            "初めて 来た 人は、午前の 受付に 何時までに 来なければ なりませんか。",
            ["11時まで", "11時半まで", "8時半まで"],
            "hard",
            "সকালের রিসেপশন সাড়ে ১১টা পর্যন্ত হলেও নতুন রোগীদের ৩০ মিনিট আগে অর্থাৎ ১১টার মধ্যে (11時まで) আসতে হবে।"
        )]
    },
    {
        "id": "L2563",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("announcer_f", "お客様に お願い 申し上げます。三階の 駐車場は ただいま 満車と なって おります。お車を お停めの お客様は、屋上 または 地下の 駐車場を ご利用 ください。")
        ],
        "qs": [(
            "Listen to the shopping mall announcement.",
            "いま 車を 停められないのは どこですか。",
            ["3階の 駐車場", "屋上の 駐車場", "地下の 駐車場"],
            "medium",
            "৩ তলার পার্কিং এখন পূর্ণ (満車), তাই ছাদে বা বেসমেন্টে পার্ক করতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2564",
        "sfx": "station",
        "opt_type": "photo",
        "photo_prompts": [
            "a black leather wallet lying on a train station bench",
            "a smartphone with a blue case on a station counter",
            "a silver house key with a small red keychain"
        ],
        "trap": "none",
        "turns": [
            ("announcer_m", "忘れ物の お知らせです。さきほど 東口の 改札の 近くで、青い ケースに 入った スマートフォンが 見つかりました。お心当たりの 方は、駅員室まで お越し ください。")
        ],
        "qs": [(
            "Listen to the station announcement.",
            "見つかった 忘れ物は 何ですか。",
            ["青い ケースの スマートフォン", "黒い 財布", "赤い キーホルダーの かぎ"],
            "easy",
            "পূর্ব গেটের কাছে নীল কেসওয়ালা স্মার্টফোন (青いケースに入ったスマートフォン) পাওয়া গেছে।"
        )]
    },
    {
        "id": "L2565",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("announcer_f", "市役所からのお知らせです。来週の 月曜日から 金曜日まで、水道工事の ため、駅前の 道路が 通行止めに なります。お車を お使いの 方は、南側の 道路を お通り ください。なお、歩行者は 通れますが、自転車は 降りて 押して お通り ください。")
        ],
        "qs": [
            (
                "Listen to the city announcement.",
                "自転車に 乗って いる 人は どう しますか。",
                ["自転車から 降りて 押して 通る", "そのまま 自転車に 乗って 通る", "南側の 道路へ 回る"],
                "hard",
                "পানির পাইপের কাজের কারণে গাড়ি চলতে পারবে না, আর সাইকেল আরোহীদের সাইকেল থেকে নেমে ঠেলে নিয়ে যেতে (降りて押して通る) হবে।"
            ),
            (
                "Listen again.",
                "工事は いつまでですか。",
                ["来週の 金曜日まで", "今週の 金曜日まで", "来週の 月曜日まで"],
                "medium",
                "কাজ আগামী সপ্তাহের সোমবার থেকে শুক্রবার পর্যন্ত (来週の金曜日まで) চলবে।"
            )
        ]
    },
    {
        "id": "L2566",
        "sfx": "none",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("announcer_m", "ただいまより 二階の イベント広場で、地元の 新鮮な 野菜の 販売を 始めます。数に 限りが ございますので、お早めに お越し ください。")
        ],
        "qs": [(
            "Listen to the shopping center announcement.",
            "二階の イベント広場で 何を 売って いますか。",
            ["地元の 新鮮な 野菜", "焼きたての パン", "安い 服"],
            "easy",
            "২ তলার ইভেন্ট প্লাজায় স্থানীয় তাজা শাকসবজি (地元の新鮮な野菜) বিক্রি শুরু হয়েছে।"
        )]
    },
    {
        "id": "L2567",
        "sfx": "station",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("announcer_f", "お客様に お願いいたします。ただいま ラッシュアワーの ため、車内が 大変 混雑して おります。リュックサックを お持ちの お客様は、体の 前に お持ち いただくか、網棚の 上に お載せ ください。")
        ],
        "qs": [(
            "Listen to the train announcement.",
            "リュックサックを 持って いる 人は どう しますか。",
            ["体の 前に 持つか、網棚に 載せる", "背中に 背負った ままにする", "床に 置く"],
            "medium",
            "ভিড়ের সময় ব্যাকপ্যাক শরীরের সামনে রাখতে অথবা উপরের তাকের (網棚) ওপর রাখতে বলা হয়েছে।"
        )]
    },
    {
        "id": "L2568",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("announcer_m", "さくら図書館から お知らせします。来週の 火曜日は 館内の 整理の ため、お休みと なります。本を 返す 方は、入口の 横の ブックポストを ご利用 ください。ただし、DVDと CDは こわれやすいため、ポストには 入れずに、水曜日以降に カウンターへ お返し ください。")
        ],
        "qs": [(
            "Listen to the library announcement.",
            "休みの 日に DVDを 返したい 人は どう しますか。",
            ["水曜日以降に カウンターへ 返す", "入口の 横の ブックポストに 入れる", "二階の 窓口に 置く"],
            "hard",
            "বই বুকপোস্টে ফেলা গেলেও DVD ও CD ভেঙে যাওয়ার ভয়ে পোস্টে ফেলা যাবে না, বুধবার বা তার পর কাউন্টারে ফেরত দিতে হবে।"
        )]
    },
    {
        "id": "L2569",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("announcer_f", "本日、ポイントカード会員様 限定で、全品 十パーセント 引きと なって おります。ただし、お酒と 雑誌は 対象外です。まだ カードを お持ちで ない方も、いつもは 百円 かかりますが、本日だけ 無料でお作り できますので、ぜひ お声かけ ください。")
        ],
        "qs": [(
            "Listen to the store announcement.",
            "きょうの サービスに ついて 正しいのは どれですか。",
            ["カードが 無料で 作れて、お酒以外は 10%引きになる", "お酒も 雑誌も 10%引きになる", "カードを 作るのに 100円 かかる"],
            "hard",
            "সাধারণত কার্ড বানাতে ১০০ ইয়েন লাগলেও আজ বিনামূল্যে বানানো যায়, এবং মদ ও ম্যাগাজিন ছাড়া সব পণ্যে ১০% ছাড় পাওয়া যাবে।"
        )]
    },

    # --- IMMEDIATE RESPONSE A4, 1-TURN (L2570-L2581) ---
    {
        "id": "L2570",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("staff_f", "いらっしゃいませ。レジ袋は ご利用ですか。")
        ],
        "qs": [(
            "Listen to the convenience store clerk. Choose the best response.",
            "どう 返事しますか。",
            ["いいえ、マイバッグが あります。", "はい、温めて ください。", "ええ、カードで お願いします。"],
            "easy",
            "ব্যাগ লাগবে কিনা জিজ্ঞেস করলে 'না, আমার মাই-ব্যাগ আছে' (いいえ、マイバッグがあります) বলাই স্বাভাবিক উত্তর।"
        )]
    },
    {
        "id": "L2571",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("staff_m", "ご注文は 以上で よろしいですか。")
        ],
        "qs": [(
            "Listen to the cafe clerk. Choose the best response.",
            "どう 返事しますか。",
            ["はい、以上で お願いします。", "ええ、持ち帰りで。", "はい、冷たいので。"],
            "easy",
            "'অর্ডার কি এগুলোই?' জিজ্ঞেস করলে 'হ্যাঁ, এগুলোই' (はい、以上でお願いします) বলতে হয়।"
        )]
    },
    {
        "id": "L2572",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_f", "すみません、この 席、空いて いますか。")
        ],
        "qs": [(
            "Listen to the customer at a cafe. Choose the best response.",
            "どう 返事しますか。",
            ["はい、どうぞ。誰も いませんよ。", "いいえ、もう 注文しました。", "はい、私も コーヒーです。"],
            "easy",
            "'এই সিটটা কি খালি আছে?' জিজ্ঞেস করলে 'হ্যাঁ, বসুন, কেউ নেই' (はい、どうぞ。誰もいませんよ) বলতে হয়।"
        )]
    },
    {
        "id": "L2573",
        "sfx": "none",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("staff_f", "お待たせ いたしました。試着室は あちらに ございます。")
        ],
        "qs": [(
            "Listen to the clothing store clerk. Choose the best response.",
            "どう 返事しますか。",
            ["ありがとうございます。使わせて いただきます。", "すみません、袋を ください。", "いいえ、現金で はらいます。"],
            "easy",
            "ট্রায়াল রুম দেখিয়ে দিলে 'ধন্যবাদ, ব্যবহার করছি' (ありがとうございます) বলা স্বাভাবিক।"
        )]
    },
    {
        "id": "L2574",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T5",
        "turns": [
            ("young_m", "あ、財布を 忘れちゃった。お金、貸して くれない？")
        ],
        "qs": [(
            "Listen to your friend at a restaurant. Choose the best response.",
            "どう 返事しますか。",
            ["いいよ、いくら 必要？", "うん、おいしかったね。", "どういたしまして。"],
            "easy",
            "বন্ধু মানিব্যাগ ভুলে টাকা ধার চাইলে 'ঠিক আছে, কত লাগবে?' (いいよ、いくら必要？) বলা স্বাভাবিক।"
        )]
    },
    {
        "id": "L2575",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("staff_m", "ポイントカードは お持ちですか。")
        ],
        "qs": [(
            "Listen to the store clerk. Choose the best response.",
            "どう 返事しますか。",
            ["あ、すみません、持って いません。", "はい、お箸を ください。", "いいえ、袋は いりません。"],
            "easy",
            "পয়েন্ট কার্ড আছে কিনা জিজ্ঞেস করলে 'দুঃখিত, আমার কাছে নেই' (持っていません) বলা সঠিক।"
        )]
    },
    {
        "id": "L2576",
        "sfx": "station",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("young_f", "すみません、駅へ 行く 道を 教えて いただけませんか。")
        ],
        "qs": [(
            "Listen to the person on the street. Choose the best response.",
            "どう 返事しますか。",
            ["はい、この 道を まっすぐ 行くと 右に ありますよ。", "はい、私も 電車で 帰ります。", "いいえ、切符は 買って いません。"],
            "medium",
            "স্টেশনে যাওয়ার রাস্তা জিজ্ঞেস করলে সোজা গিয়ে ডানে যাওয়ার নির্দেশ (まっすぐ行くと右にあります) দেওয়া সঠিক।"
        )]
    },
    {
        "id": "L2577",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T4",
        "turns": [
            ("staff_f", "お飲み物は お食事と 一緒に お持ちしますか。")
        ],
        "qs": [(
            "Listen to the restaurant server. Choose the best response.",
            "どう 返事しますか。",
            ["はい、一緒に お願いします。", "いいえ、ここは 禁煙です。", "はい、二人です。"],
            "medium",
            "'পানীয় কি খাবারের সাথে আনব?' জিজ্ঞেস করলে 'হ্যাঁ, সাথেই দিন' (はい、一緒にお願いします) বলা স্বাভাবিক।"
        )]
    },
    {
        "id": "L2578",
        "sfx": "none",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("staff_m", "申し訳ございません、そちらの 商品は ただいま 売り切れなんです。")
        ],
        "qs": [(
            "Listen to the shop clerk. Choose the best response.",
            "どう 返事しますか。",
            ["そうですか。じゃあ、また 今度に します。", "ありがとうございます。とても おいしいです。", "はい、ここで 食べます。"],
            "medium",
            "জিনিসটা শেষ হয়ে গেছে বললে 'তাই নাকি, তাহলে আরেকদিন নেব' (そうですか。じゃあ、また今度にします) বলাই স্বাভাবিক।"
        )]
    },
    {
        "id": "L2579",
        "sfx": "phone",
        "turn_meta": {0: {"phone": True}},
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_m", "あ、もしもし、佐藤さんですか。いま お時間 よろしいですか。")
        ],
        "qs": [(
            "Listen to the phone caller. Choose the best response.",
            "どう 返事しますか。",
            ["はい、大丈夫ですよ。どうしましたか。", "はい、ごちそうさまでした。", "いいえ、まだ 届いて いません。"],
            "medium",
            "ফোনে 'এখন কি কথা বলা যাবে?' জিজ্ঞেস করলে 'হ্যাঁ, সমস্যা নেই, কী হয়েছে?' (はい、大丈夫ですよ。どうしましたか) বলা স্বাভাবিক।"
        )]
    },
    {
        "id": "L2580",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("staff_f", "お会計は 別々に なさいますか。")
        ],
        "qs": [(
            "Listen to the restaurant cashier. Choose the best response.",
            "どう 返事しますか。",
            ["いいえ、まとめて お願いします。", "はい、ホットコーヒーです。", "ええ、予約して いません。"],
            "medium",
            "'বিল কি আলাদা আলাদা দেবেন?' জিজ্ঞেস করলে 'না, একসাথেই দিন' (いいえ、まとめてお願いします) বলা স্বাভাবিক।"
        )]
    },
    {
        "id": "L2581",
        "sfx": "none",
        "opt_type": "text",
        "trap": "none",
        "turns": [
            ("young_f", "この ズボン、ちょっと 長すぎませんか。")
        ],
        "qs": [(
            "Listen to your friend at a clothing store. Choose the best response.",
            "どう 返事しますか。",
            ["うーん、たしかに 少し 長いね。直して もらったら？", "うん、とても 安いよね。", "あ、三階に あるよ。"],
            "medium",
            "'এই প্যান্টটা কি একটু বেশি লম্বা?' জিজ্ঞেস করলে 'হ্যাঁ, একটু লম্বা, অল্টার করিয়ে নাও' বলা স্বাভাবিক।"
        )]
    },

    # --- HARD ELIMINATION & MULTI-TRAP PASSAGES (L2582-L2595) ---
    {
        "id": "L2582",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}, 5: {"phone": True}},
        "opt_type": "card",
        "card_spec": "delivery_slip",
        "trap": "multi",
        "turns": [
            ("staff_m", "はい、はやぶさ宅配便です。"),
            ("young_f", "すみません、不在票が 入っていたんですが、今日 再配達を お願いできますか。"),
            ("staff_m", "はい、できますよ。お時間帯は 何時ごろが よろしいですか。"),
            ("young_f", "えーと、午後の 二時から 四時の 間は 家に いません。四時から 六時なら います。"),
            ("staff_m", "申し訳ございません、四時から 六時は いっぱいでして……六時から 八時では いかがですか。"),
            ("young_f", "あ、夜 六時以降も ずっと 家に いますので、それで お願いします。")
        ],
        "qs": [
            (
                "Listen to the phone call with a delivery company.",
                "荷物は 何時に 届きますか。",
                ["夜 6時から 8時の 間", "午後 4時から 6時の 間", "午後 2時から 4時の 間"],
                "hard",
                "২-৪টায় বাড়িতে নেই, ৪-৬টায় ডেলিভারি ফুল, তাই সন্ধ্যা ৬টা থেকে ৮টার মধ্যে (夜6時から8時の間) ডেলিভারি হবে।"
            ),
            (
                "Listen again.",
                "女の人は どうして この 電話を かけましたか。",
                ["荷物を もう 一度 持って 来て もらう ため", "荷物を キャンセルする ため", "住所を 変える ため"],
                "medium",
                "অনুপস্থিত থাকার স্লিপ (不在票) পেয়ে আবার ডেলিভারি (再配達) চাইতে ফোন করেছেন।"
            )
        ]
    },
    {
        "id": "L2583",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a black rectangular microwave oven on a kitchen counter",
            "a small white toaster oven with a glass door",
            "a silver electric rice cooker on a kitchen counter"
        ],
        "trap": "elimination",
        "turns": [
            ("young_m", "引っ越し祝い、何に しようか。電子レンジは もう 持って いるよね。"),
            ("young_f", "うん、この前 買ったって 言ってた。炊飯器も 実家から 持って 来たらしいよ。"),
            ("young_m", "じゃあ、朝 パンを 焼く トースターは どう？"),
            ("young_f", "あ、それ いいね！ まだ 持って ないって 言ってたし。")
        ],
        "qs": [(
            "Listen to the two friends choosing a housewarming gift.",
            "二人は 何を プレゼントしますか。",
            ["トースター", "電子レンジ", "炊飯器"],
            "hard",
            "মাইক্রোওয়েভ আর রাইস কুকার আগে থেকেই আছে, তাই টোস্টার (トースター) উপহার দেবেন।"
        )]
    },
    {
        "id": "L2584",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "ねえ、明日の 昼ごはん、どこで 食べる？"),
            ("young_m", "駅前の カレー屋さんは どう？ 水曜日は 休みだけど、明日は 木曜日だから 開いて いるよ。"),
            ("young_f", "あ、でも あそこ 十二時は すごく 並ぶよ。十二時十分前に 行けるなら いいけど。"),
            ("young_m", "うーん、午前の 会議が 十二時すぎまで かかりそうなんだ。じゃあ、すぐ 座れる 地下の うどん屋に しようか。"),
            ("young_f", "そうだね、そう しよう。")
        ],
        "qs": [
            (
                "Listen to the two coworkers talking.",
                "二人は 明日 どこで 昼ごはんを 食べますか。",
                ["地下の うどん屋", "駅前の カレー屋", "会社の 食堂"],
                "hard",
                "মিটিং ১২টার পর পর্যন্ত চলবে বলে কারি শপে লাইন পড়বে, তাই সহজে বসা যায় এমন বেসমেন্টের উদোন দোকানে (地下のうどん屋) যাবেন।"
            ),
            (
                "Listen again.",
                "どうして カレー屋に 行きませんか。",
                ["12時すぎは 混んで いて 並ぶから", "明日は 定休日だから", "カレーが 売り切れだから"],
                "hard",
                "১২টার পর কারি শপে খুব লাইন (すごく並ぶ) পড়ে বলে যাবেন না।"
            )
        ]
    },
    {
        "id": "L2585",
        "sfx": "none",
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("young_m", "すみません、この シャツ 二枚と、ネクタイ 一本を お願いします。"),
            ("staff_f", "はい。シャツは 一枚 二千円ですが、二枚 買うと 一枚 千八百円に なります。"),
            ("young_m", "あ、安くなりますね。ネクタイは 千五百円ですよね。"),
            ("staff_f", "はい。それと、きょうは 千円 引きの クーポンを お使いに なりますか。"),
            ("young_m", "はい、おねがいします。")
        ],
        "qs": [(
            "Listen to the conversation at a men's clothing shop.",
            "男の人は 全部で いくら はらいますか。",
            ["4100円", "5100円", "4500円"],
            "hard",
            "২টি শার্ট ১৮০০×২ = ৩৬০০ + টাই ১৫০০ = ৫১০০, এর থেকে ১০০০ ইয়েন কুপন বাদ দিলে ৪১০০ ইয়েন (4100円)।"
        )]
    },
    {
        "id": "L2586",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "T1",
        "turns": [
            ("staff_f", "はい、青空クリニックです。"),
            ("young_m", "すみません、予約を 変更したいんですが。木曜日の 午前 十時に 予約して いる 田中です。"),
            ("staff_f", "田中様ですね。いつが よろしいですか。"),
            ("young_m", "金曜日の 午後は 空いて いますか。できれば 三時ごろ。"),
            ("staff_f", "すみません、金曜日の 午後は 休診なんです。土曜日の 午前 十時なら 空いて おりますが。"),
            ("young_m", "あ、土曜日は 仕事なんです。じゃあ、金曜日の 午前中は どうですか。十一時ごろ。"),
            ("staff_f", "はい、金曜日の 十一時ですね。大丈夫ですよ。")
        ],
        "qs": [(
            "Listen to the phone call with a clinic.",
            "田中さんの 予約は いつに なりましたか。",
            ["金曜日の 午前 11時", "土曜日の 午前 10時", "金曜日の 午後 3時"],
            "hard",
            "শুক্রবার বিকেল বন্ধ, শনিবার সকালে কাজ আছে, তাই শুক্রবার সকাল ১১টায় (金曜日の午前11時) অ্যাপয়েন্টমেন্ট ঠিক হয়েছে।"
        )]
    },
    {
        "id": "L2587",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_f", "みんなの 飲み物を 買いに 行くけど、何が いい？"),
            ("young_m", "僕は アイスコーヒー。佐藤さんは 温かい 紅茶が いいって 言ってたよ。"),
            ("young_f", "わかった。高橋さんは？"),
            ("young_m", "高橋さんは さっき 自分で 買って 飲んでいたから、いらないって。"),
            ("young_f", "あ、そうなんだ。じゃあ、私の オレンジジュースと あわせて 三つだね。")
        ],
        "qs": [
            (
                "Listen to the two coworkers talking.",
                "女の人は 全部で いくつ 飲み物を 買いますか。",
                ["3つ", "4つ", "2つ"],
                "hard",
                "তাকাহাশি নিজে কিনে খেয়েছেন, তাই আইস কফি, গরম চা ও অরেঞ্জ জুস মিলে মোট ৩টি (3つ) কিনবেন।"
            ),
            (
                "Listen again.",
                "佐藤さんは 何を 飲みますか。",
                ["温かい 紅茶", "アイスコーヒー", "オレンジジュース"],
                "easy",
                "সাতো সান গরম চা (温かい紅茶) খাবেন।"
            )
        ]
    },
    {
        "id": "L2588",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a white ceramic plate with three slices of strawberry shortcake",
            "a whole round chocolate birthday cake with candles",
            "a box of six colorful macarons in a bakery box"
        ],
        "trap": "elimination",
        "turns": [
            ("young_m", "母の日に 何を 買って 帰ろうか。ショートケーキ？ チョコレートケーキ？"),
            ("young_f", "お母さん、甘い チョコレートは あまり 食べないよ。それに、ホールケーキは 大きすぎるかな。"),
            ("young_m", "たしかに。マカロンは どう？ 見た目も きれいだし。"),
            ("young_f", "うーん、やっぱり イチゴが 好きだから、イチゴの ショートケーキを 三つ 買おうよ。家族 三人分。")
        ],
        "qs": [(
            "Listen to the brother and sister talking.",
            "二人は 何を 買いますか。",
            ["イチゴの ショートケーキを 3つ", "丸い チョコレートケーキ", "マカロンの 箱"],
            "hard",
            "মা চকলেট কম খান ও হোল কেক বড় হয়ে যাবে, আর স্ট্রবেরি পছন্দ করেন বলে ৩ পিস স্ট্রবেরি শর্টকেক (イチゴのショートケーキを3つ) কিনবেন।"
        )]
    },
    {
        "id": "L2589",
        "sfx": "station",
        "opt_type": "text",
        "trap": "T12",
        "turns": [
            ("young_f", "すみません、東京美術館へ 行きたいんですが、この バスで 行けますか。"),
            ("staff_m", "いいえ、この バスは 反対方向ですよ。美術館へ 行くなら、向こう側の 二番乗り場から 十二番の バスに 乗って ください。"),
            ("young_f", "あ、二番乗り場の 十二番ですね。次の バスは 何分後ですか。"),
            ("staff_m", "あと 五分で 来ますよ。")
        ],
        "qs": [(
            "Listen to the conversation at a bus stop.",
            "女の人は どの バスに 乗りますか。",
            ["向こう側の 2番乗り場の 12番の バス", "いま 目の前に いる バス", "2番乗り場の 2番の バス"],
            "hard",
            "উল্টো দিকের ২ নম্বর স্ট্যান্ড থেকে ১২ নম্বর বাসে (向こう側の2番乗り場の12番のバス) উঠতে হবে।"
        )]
    },
    {
        "id": "L2590",
        "sfx": "none",
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("young_m", "あ、この スポーツジム、入会金が 無料の キャンペーンを やって いるよ。"),
            ("young_f", "本当だ！ でも、よく 読んで みて。「六か月 以上 続ける 方 限定」って 小さく 書いて あるよ。"),
            ("young_m", "えっ、そうなの？ 僕、三か月で 引っ越す 予定なんだよね。"),
            ("young_f", "じゃあ、入会金 五千円が かかるって ことだね。")
        ],
        "qs": [(
            "Listen to the two friends looking at a gym poster.",
            "男の人が この ジムに 入ると、入会金は いくら かかりますか。",
            ["5000円", "無料 (0円)", "3000円"],
            "hard",
            "৬ মাসের বেশি থাকলে ফ্রি, কিন্তু ৩ মাস পর বাসা বদলাবেন বলে এনরোলমেন্ট ফি ৫০০০ ইয়েন (5000円) লাগবে।"
        )]
    },
    {
        "id": "L2591",
        "sfx": "cafe",
        "opt_type": "text",
        "trap": "T3",
        "turns": [
            ("young_f", "すみません、ランチの あとに デザートを 頼みたいんですが。"),
            ("staff_m", "かしこまりました。本日の デザートは アイスクリームと プリンが ございます。"),
            ("young_f", "じゃあ、プリンを お願いします。コーヒーも 一緒に。"),
            ("staff_m", "すみません、プリンは ただいま 終わって しまいまして……アイスクリームなら ございます。"),
            ("young_f", "そうですか。じゃあ、アイスクリームは いいので、コーヒーだけ お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a restaurant.",
            "女の人は 何を 注文しましたか。",
            ["コーヒーだけ", "アイスクリームと コーヒー", "プリンと コーヒー"],
            "hard",
            "পুডিং শেষ হয়ে যাওয়ায় আইসক্রিম না নিয়ে শুধু কফি (コーヒーだけ) অর্ডার করেছেন।"
        )]
    },
    {
        "id": "L2592",
        "sfx": "none",
        "opt_type": "photo",
        "photo_prompts": [
            "a small potted green cactus plant on a windowsill",
            "a bouquet of bright yellow sunflowers wrapped in brown paper",
            "a small white orchid flower in a ceramic pot"
        ],
        "trap": "elimination",
        "turns": [
            ("young_m", "先生の お見舞いに お花を 持って 行こうと 思うんだけど。"),
            ("young_f", "病院へ 行くなら、鉢植えの 花は やめた ほうが いいよ。「根付く」から よくないと 言われるんだ。"),
            ("young_m", "あ、そうなんだ。じゃあ、サボテンも だめだね。切り花の 花束に しよう。"),
            ("young_f", "うん、明るい 黄色の ひまわりの 花束なら 元気に なりそうだね。")
        ],
        "qs": [(
            "Listen to the two students at a flower shop.",
            "二人は 何を 買いますか。",
            ["黄色の ひまわりの 花束", "白い 鉢植えの 花", "小さい サボテン"],
            "hard",
            "হাসপাতালে টবের গাছ নেওয়া ঠিক নয়, তাই হলুদ সূর্যমুখীর তোড়া (黄色のひまわりの花束) কিনবে।"
        )]
    },
    {
        "id": "L2593",
        "sfx": "konbini",
        "opt_type": "text",
        "trap": "T2",
        "turns": [
            ("young_f", "すみません、この 百五十円の おにぎりを 二つと、二百円の お茶を 一本 ください。"),
            ("staff_m", "はい、全部で 五百円ですね。あ、おにぎり 二つと お茶で、セット割引 五十円引きに なりますよ。"),
            ("young_f", "えっ、うれしい！ じゃあ、四百五十円ですね。千円札で お願いします。")
        ],
        "qs": [(
            "Listen to the conversation at a convenience store.",
            "おつりは いくらですか。",
            ["550円", "500円", "450円"],
            "hard",
            "১৫০×২ + ২০০ = ৫০০, সেট ছাড় ৫০ বাদ দিলে ৪৫০ ইয়েন; ১০০০ ইয়েন দিলে ফেরত পাবেন ৫৫০ ইয়েন (550円)।"
        )]
    },
    {
        "id": "L2594",
        "sfx": "phone",
        "turn_meta": {1: {"phone": True}, 3: {"phone": True}},
        "opt_type": "text",
        "trap": "multi",
        "turns": [
            ("staff_m", "はい、さくらホテルでございます。"),
            ("young_m", "すみません、来週の 土曜日から 二泊、禁煙の シングルルームを 予約したいんですが。あ、やっぱり 日曜日に 用事が できたので 一泊に します。"),
            ("staff_m", "かしこまりました。ただ、土曜日は 禁煙の シングルが 満室でして……喫煙の シングルか、禁煙の ツインなら 空いて おります。"),
            ("young_m", "うーん、タバコの においは 苦手なんですよね。ツインだと いくら 高く なりますか。"),
            ("staff_m", "お一人様ですと、プラス 二千円に なります。"),
            ("young_m", "わかりました。じゃあ、禁煙の ツインで お願いします。")
        ],
        "qs": [
            (
                "Listen to the phone call with a hotel.",
                "男の人は どの 部屋を 予約しましたか。",
                ["禁煙の ツインルーム", "禁煙の シングルルーム", "喫煙の シングルルーム"],
                "hard",
                "ধূমপানমুক্ত সিঙ্গেল রুম খালি নেই এবং ধূমপানের গন্ধ পছন্দ নয় বলে ২০০০ ইয়েন বেশি দিয়ে ধূমপানমুক্ত টুইন রুম (禁煙のツインルーム) বুক করেছেন।"
            ),
            (
                "Listen again.",
                "男の人は 何泊 しますか。",
                ["1泊", "2泊", "3泊"],
                "medium",
                "প্রথমে ২ রাত চেয়েছিলেন, কিন্তু রবিবারে কাজ থাকায় ১ রাত (1泊) বুক করেছেন।"
            )
        ]
    },
    {
        "id": "L2595",
        "sfx": "none",
        "opt_type": "text",
        "trap": "off_topic",
        "turns": [
            ("young_f", "すみません、この 荷物、今日中に 届きますか。"),
            ("staff_f", "送り先は 大阪ですね。いま 午後 二時ですので、きょうの 便は もう 出て しまいました。明日の 午前中に 届きますよ。"),
            ("young_f", "そうですか。午前中なら 大丈夫です。あ、われものが 入って います。"),
            ("staff_f", "わかりました。「われもの注意」の シールを 貼りますね。「冷蔵」では ありませんよね。"),
            ("young_f", "はい、普通便で 大丈夫です。あと、「上積み厳禁」も お願いできますか。")
        ],
        "qs": [
            (
                "Listen to the conversation at a post office.",
                "荷物は いつ 大阪に 届きますか。",
                ["明日の 午前中", "今日の 夜", "明日の 午後"],
                "medium",
                "আজ দুপুর ২টা বেজে যাওয়ায় আজকের গাড়ি চলে গেছে, তাই আগামীকাল সকালে (明日の午前中) পৌঁছাবে।"
            ),
            (
                "Listen again.",
                "店員は 荷物に どの シールを 貼りますか。",
                ["「われもの注意」と 「上積み厳禁」", "「われもの注意」だけ", "「われもの注意」と 「冷蔵」"],
                "medium",
                "ভঙ্গুর জিনিস ও ওপরে কিছু না রাখার স্টিকার (われもの注意と上積み厳禁) লাগাবেন, রেফ্রিজারেটেড নয়।"
            )
        ]
    },
]
