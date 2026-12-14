const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const ROOT = '/data/data/com.termux/files/home/jft-mock-cbt';
const OUT_DIR = path.join(ROOT, 'images', 'listen_cards');
fs.mkdirSync(OUT_DIR, { recursive: true });

const CSS = `
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: "Noto Sans JP", "Hiragino Kaku Gothic ProN", "Yu Gothic", sans-serif;
    background: #f1f5f9;
    padding: 12px;
    width: 520px;
    color: #0f172a;
  }
  .card {
    background: #ffffff;
    border-radius: 14px;
    border: 2px solid #cbd5e1;
    overflow: hidden;
    box-shadow: 0 4px 14px rgba(15,23,42,0.08);
  }
  .hdr {
    padding: 12px 16px;
    color: #fff;
    font-weight: 800;
    font-size: 18px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .hdr.blue { background: #1d4ed8; }
  .hdr.green { background: #15803d; }
  .hdr.red { background: #b91c1c; }
  .hdr.amber { background: #b45309; }
  .hdr.slate { background: #334155; }
  .hdr.teal { background: #0f766e; }
  .body { padding: 14px 16px; font-size: 15px; line-height: 1.55; }
  .badge {
    display: inline-block;
    padding: 2px 9px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
    background: rgba(255,255,255,0.22);
  }
  table { width: 100%; border-collapse: collapse; margin-top: 8px; font-size: 14px; }
  th, td { border: 1px solid #cbd5e1; padding: 7px 9px; text-align: left; }
  th { background: #f8fafc; font-weight: 700; }
  .note {
    margin-top: 10px;
    background: #fef3c7;
    border-left: 4px solid #d97706;
    padding: 8px 10px;
    font-size: 13px;
    border-radius: 4px;
  }
  .warn {
    margin-top: 10px;
    background: #fee2e2;
    border-left: 4px solid #dc2626;
    padding: 8px 10px;
    font-size: 13px;
    border-radius: 4px;
  }
  .ok {
    margin-top: 10px;
    background: #dcfce7;
    border-left: 4px solid #16a34a;
    padding: 8px 10px;
    font-size: 13px;
    border-radius: 4px;
  }
  .row { display: flex; justify-content: space-between; padding: 6px 0; border-bottom: 1px dashed #cbd5e1; }
  .row:last-child { border-bottom: none; }
  .big { font-size: 22px; font-weight: 800; }
  .slip { background: #fffbeb; border: 2px dashed #94a3b8; }
`;

const CARDS = {
  L2005: `<div class="card"><div class="hdr amber"><span>☕ カフェ・さくら</span><span class="badge">営業時間</span></div><div class="body">
    <div class="row"><span>月〜土（平日）</span><strong>9:00 〜 21:00</strong></div>
    <div class="row"><span>ラストオーダー</span><strong>20:30</strong></div>
    <div class="row"><span>日・祝日</span><strong>9:00 〜 20:00</strong></div>
    <div class="note">※ 日曜・祝日は平日より1時間早く閉まります。</div>
  </div></div>`,

  L2018: `<div class="card"><div class="hdr red"><span>🛒 さくらスーパー</span><span class="badge">タイムセール</span></div><div class="body">
    <div class="big" style="color:#b91c1c;text-align:center;">本日 16:00 〜 17:00</div>
    <table><tr><th>商品</th><th>割引</th></tr>
    <tr><td>お肉・野菜</td><td><strong>20% OFF</strong></td></tr>
    <tr><td>お魚・お菓子</td><td>割引対象外</td></tr></table>
    <div class="note">※ レジにて自動割引となります。</div>
  </div></div>`,

  L2033: `<div class="card"><div class="hdr blue"><span>🗺️ 駅周辺マップ</span><span class="badge">道案内</span></div><div class="body">
    <svg viewBox="0 0 460 230" width="100%" style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:8px;">
      <rect x="30" y="160" width="400" height="22" fill="#94a3b8"/>
      <rect x="250" y="20" width="22" height="190" fill="#94a3b8"/>
      <circle cx="140" cy="171" r="7" fill="#ef4444"/><text x="115" y="202" font-size="12" fill="#334155">信号①</text>
      <circle cx="261" cy="171" r="7" fill="#ef4444"/><text x="235" y="202" font-size="12" fill="#334155">信号②</text>
      <rect x="35" y="130" width="58" height="26" rx="4" fill="#2563eb"/><text x="42" y="147" font-size="12" fill="#fff">現在地</text>
      <rect x="282" y="55" width="95" height="36" rx="4" fill="#0f766e"/><text x="292" y="77" font-size="13" fill="#fff">大きい銀行</text>
      <rect x="155" y="55" width="85" height="36" rx="4" fill="#f59e0b"/><text x="172" y="77" font-size="13" fill="#fff">？ 施設</text>
      <path d="M 95 171 L 261 171 L 261 95" fill="none" stroke="#dc2626" stroke-width="3" stroke-dasharray="6,4"/>
    </svg>
  </div></div>`,

  L2173: `<div class="card"><div class="hdr teal"><span>📅 来週のシフト表</span><span class="badge">スタッフ用</span></div><div class="body">
    <table><tr><th>曜日</th><th>担当</th><th>時間</th></tr>
    <tr><td>月・火・水</td><td>出勤</td><td>9:00 〜 17:00</td></tr>
    <tr><td>木曜日</td><td><strong>振替・確認中</strong></td><td>—</td></tr>
    <tr><td>金・土曜日</td><td>出勤</td><td>9:00 〜 17:00</td></tr></table>
    <div class="note">※ 休み希望は前週までに店長へ連絡してください。</div>
  </div></div>`,

  L2179: `<div class="card"><div class="hdr red"><span>⚠️ 工場安全ポスター</span><span class="badge">機械操作</span></div><div class="body">
    <div class="row"><span>1. 開始前</span><strong>ヘルメット・手袋確認</strong></div>
    <div class="row"><span>2. 緊急停止</span><strong>赤い停止ボタンを押す</strong></div>
    <div class="row"><span>3. 停止後</span><strong>主電源を切る・班長へ報告</strong></div>
    <div class="warn">※ 動いている機械には絶対に手を入れないでください。</div>
  </div></div>`,

  L2184: `<div class="card"><div class="hdr slate"><span>📝 残業申請書</span><span class="badge">社内様式</span></div><div class="body">
    <div class="row"><span>氏名</span><strong>田中 美咲</strong></div>
    <div class="row"><span>定時</span><strong>17:30</strong></div>
    <div class="row"><span>申請予定時間</span><strong>17:30 〜 19:30（2時間）</strong></div>
    <div class="note">※ 変更がある場合は課長の承認が必要です。</div>
  </div></div>`,

  L2191: `<div class="card"><div class="hdr green"><span>🧼 食品工場 衛生チェック</span><span class="badge">入室前</span></div><div class="body">
    <table><tr><th>順番</th><th>チェック項目</th></tr>
    <tr><td>①</td><td>作業服・帽子・マスク着用</td></tr>
    <tr><td>②</td><td>ローラーでほこりを取る</td></tr>
    <tr><td>③</td><td>手洗い（30秒）・アルコール消毒</td></tr></table>
    <div class="ok">※ すべて完了してから作業室に入ってください。</div>
  </div></div>`,

  L2197: `<div class="card"><div class="hdr red"><span>🚨 避難場所マップ</span><span class="badge">地震対策</span></div><div class="body">
    <svg viewBox="0 0 460 210" width="100%" style="background:#fef2f2;border:1px solid #fca5a5;border-radius:8px;">
      <rect x="25" y="25" width="120" height="70" rx="6" fill="#334155"/><text x="45" y="65" font-size="14" fill="#fff">第一工場</text>
      <rect x="175" y="25" width="110" height="70" rx="6" fill="#475569"/><text x="195" y="65" font-size="14" fill="#fff">駐車場</text>
      <rect x="315" y="25" width="120" height="70" rx="6" fill="#15803d"/><text x="335" y="65" font-size="14" fill="#fff">西側広場</text>
      <rect x="175" y="125" width="110" height="60" rx="6" fill="#b45309"/><text x="198" y="160" font-size="14" fill="#fff">食堂棟</text>
    </svg>
    <div class="warn">※ エレベーターは使用禁止。階段を使って避難してください。</div>
  </div></div>`,

  L2205: `<div class="card"><div class="hdr green"><span>🌱 農作業ボード</span><span class="badge">本日の予定</span></div><div class="body">
    <table><tr><th>時間帯</th><th>作業内容</th></tr>
    <tr><td>午前（8:30〜12:00）</td><td>トマトの収穫・箱詰め</td></tr>
    <tr><td>午後（13:00〜16:30）</td><td>ハウス内の草取り・水やり</td></tr></table>
    <div class="note">※ 雨天時は倉庫内の出荷準備に変更になります。</div>
  </div></div>`,

  L2213: `<div class="card"><div class="hdr teal"><span>🛁 介護入浴スケジュール</span><span class="badge">山本様</span></div><div class="body">
    <table><tr><th>月</th><th>火</th><th>水</th><th>木</th><th>金</th><th>土</th></tr>
    <tr><td>—</td><td style="background:#dbeafe;font-weight:700;">変更前</td><td>—</td><td>—</td><td style="background:#dbeafe;font-weight:700;">変更前</td><td>—</td></tr></table>
    <div class="note">※ ご家族・体調の都合により曜日が調整される場合があります。</div>
  </div></div>`,

  L2220: `<div class="card"><div class="hdr slate"><span>🔐 更衣室ロッカー規則</span><span class="badge">注意事項</span></div><div class="body">
    <div class="ok">⭕ 保管可能：作業服・私服・靴・マイバッグ</div>
    <div class="warn">❌ 保管禁止：生鮮食品・危険物・高額な貴重品</div>
    <div class="note">※ 退勤時は必ず鍵を閉めてください。</div>
  </div></div>`,

  L2229: `<div class="card slip"><div class="hdr amber"><span>📦 配達伝票（控え）</span><span class="badge">要確認</span></div><div class="body">
    <div class="row"><span>お届け先</span><strong>鈴木商事 3階 受付</strong></div>
    <div class="row"><span>品名</span><strong>精密部品（ワレモノ注意）</strong></div>
    <div class="row"><span>指定時間</span><strong>14:00 〜 16:00</strong></div>
    <div class="note">※ 不在時は裏口・総務部へ確認してください。</div>
  </div></div>`,

  L2249: `<div class="card"><div class="hdr blue"><span>🔔 工場 休憩時間変更のお知らせ</span><span class="badge">来週から</span></div><div class="body">
    <table><tr><th>区分</th><th>変更前</th><th>変更後</th></tr>
    <tr><td>昼休み</td><td>12:00〜12:45</td><td>12:00〜12:45</td></tr>
    <tr><td>午後休憩</td><td>15:00〜15:15</td><td><strong>会話にて確認</strong></td></tr></table>
  </div></div>`,

  L2278: `<div class="card"><div class="hdr teal"><span>🏥 さくら内科クリニック</span><span class="badge">診療時間</span></div><div class="body">
    <table><tr><th>時間</th><th>月火水金</th><th>木</th><th>土</th><th>日祝</th></tr>
    <tr><td>9:00〜12:30</td><td>⭕</td><td>⭕</td><td>⭕</td><td>休</td></tr>
    <tr><td>14:30〜18:00</td><td>⭕</td><td>休</td><td>休</td><td>休</td></tr></table>
    <div class="note">※ 土曜日は午前診療のみです。</div>
  </div></div>`,

  L2294: `<div class="card"><div class="hdr blue"><span>👁️ 視力検査表</span><span class="badge">眼科</span></div><div class="body" style="text-align:center;padding:18px;">
    <svg viewBox="0 0 360 140" width="100%">
      <path d="M 80 35 A 35 35 0 1 0 80 105" fill="none" stroke="#0f172a" stroke-width="14" transform="rotate(180 65 70)"/>
      <circle cx="180" cy="70" r="22" fill="none" stroke="#0f172a" stroke-width="9" stroke-dasharray="110 30"/>
      <circle cx="280" cy="70" r="14" fill="none" stroke="#0f172a" stroke-width="6" stroke-dasharray="70 20"/>
    </svg>
    <div class="note">検査員の指示に合わせて上下左右を答えてください。</div>
  </div></div>`,

  L2300: `<div class="card"><div class="hdr green"><span>💊 お薬手帳</span><span class="badge">服用メモ</span></div><div class="body">
    <div class="row"><span>処方薬</span><strong>抗生物質・痛み止め</strong></div>
    <div class="row"><span>飲み方</span><strong>1日3回 食後30分以内</strong></div>
    <div class="warn">※ 症状がよくなっても自己判断でやめないでください。</div>
  </div></div>`,

  L2310: `<div class="card"><div class="hdr blue"><span>🏧 銀行ATM案内画面</span><span class="badge">ご案内</span></div><div class="body" style="background:#eff6ff;border-radius:8px;padding:12px;">
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
      <div style="background:#2563eb;color:#fff;padding:12px;border-radius:8px;text-align:center;font-weight:700;">お引き出し</div>
      <div style="background:#2563eb;color:#fff;padding:12px;border-radius:8px;text-align:center;font-weight:700;">お預け入れ</div>
      <div style="background:#1d4ed8;color:#fff;padding:12px;border-radius:8px;text-align:center;font-weight:700;">お振り込み</div>
      <div style="background:#64748b;color:#fff;padding:12px;border-radius:8px;text-align:center;font-weight:700;">通帳記入</div>
    </div>
    <div class="note">※ 現金の引き出し上限を超える場合は窓口へお越しください。</div>
  </div></div>`,

  L2320: `<div class="card slip"><div class="hdr red"><span>📮 ご不在連絡票</span><span class="badge">郵便局</span></div><div class="body">
    <div class="row"><span>お届け先</span><strong>田中 様</strong></div>
    <div class="row"><span>保管期限</span><strong>今月18日まで</strong></div>
    <div class="row"><span>受取に必要な物</span><strong>本人確認書類（在留カード等）・この票</strong></div>
  </div></div>`,

  L2331: `<div class="card"><div class="hdr green"><span>♻️ ごみ収集カレンダー</span><span class="badge">市役所</span></div><div class="body">
    <table><tr><th>ごみの種類</th><th>収集日</th><th>時間</th></tr>
    <tr><td>燃えるごみ</td><td>火・金曜日</td><td>朝8:30まで</td></tr>
    <tr><td>プラスチック</td><td>水曜日</td><td>朝8:30まで</td></tr>
    <tr><td>缶・びん</td><td>第2・第4木曜日</td><td>朝8:30まで</td></tr></table>
  </div></div>`,

  L2339: `<div class="card"><div class="hdr red"><span>🏃 市役所 避難場所マップ</span><span class="badge">防災</span></div><div class="body">
    <svg viewBox="0 0 460 200" width="100%" style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:8px;">
      <rect x="20" y="25" width="120" height="65" rx="6" fill="#2563eb"/><text x="38" y="62" font-size="13" fill="#fff">みどり小学校</text>
      <rect x="170" y="25" width="120" height="65" rx="6" fill="#15803d"/><text x="195" y="62" font-size="13" fill="#fff">中央公園</text>
      <rect x="320" y="25" width="120" height="65" rx="6" fill="#b45309"/><text x="342" y="62" font-size="13" fill="#fff">市民体育館</text>
      <rect x="170" y="120" width="120" height="55" rx="6" fill="#475569"/><text x="192" y="152" font-size="13" fill="#fff">さくら団地</text>
    </svg>
    <div class="note">※ 災害の種類（地震・大雨）によって避難先が異なります。</div>
  </div></div>`,

  L2342: `<div class="card slip"><div class="hdr blue"><span>🏛️ 住民税 納付書</span><span class="badge">市役所</span></div><div class="body">
    <div class="row"><span>お支払い場所</span><strong>市役所窓口・銀行・コンビニ</strong></div>
    <div class="row"><span>納期限</span><strong>今月末日まで</strong></div>
    <div class="note">※ コンビニでは原則「現金」でのお支払いとなります。</div>
  </div></div>`,

  L2354: `<div class="card"><div class="hdr blue"><span>🪪 在留カード 有効期限</span><span class="badge">出入国在留管理局</span></div><div class="body">
    <div class="row"><span>在留期間満了日</span><strong>2027年 6月 30日</strong></div>
    <div class="ok">※ 更新申請は「満了日の3か月前」から受け付けています。</div>
  </div></div>`,

  L2365: `<div class="card"><div class="hdr teal"><span>📞 病院 留守番電話案内</span><span class="badge">休診日</span></div><div class="body">
    <table><tr><th>曜日</th><th>午前</th><th>午後</th></tr>
    <tr><td>月・火・水・金</td><td>9:00〜12:00</td><td>14:00〜17:30</td></tr>
    <tr><td>木曜日</td><td>9:00〜12:00</td><td>休診</td></tr>
    <tr><td>土・日・祝</td><td>休診</td><td>休診</td></tr></table>
  </div></div>`,

  L2377: `<div class="card"><div class="hdr teal"><span>🦷 さくら歯科 診察券</span><span class="badge">予約メモ</span></div><div class="body">
    <div class="row"><span>お名前</span><strong>サラ 様</strong></div>
    <div class="row"><span>前回予約</span><strong>明日 午前10:00</strong></div>
    <div class="note">※ 予約変更はお電話にてご連絡ください。</div>
  </div></div>`,

  L2382: `<div class="card"><div class="hdr blue"><span>🏠 賃貸物件情報</span><span class="badge">不動産</span></div><div class="body">
    <table><tr><th>部屋</th><th>家賃</th><th>駅徒歩</th><th>設備</th></tr>
    <tr><td>A (101)</td><td>75,000円</td><td>3分</td><td>2階・オートロック</td></tr>
    <tr><td>B (402)</td><td>58,000円</td><td>5分</td><td>4階・階段のみ</td></tr>
    <tr><td>C (203)</td><td>60,000円</td><td>8分</td><td>2階・スーパー近く</td></tr></table>
  </div></div>`,

  L2390: `<div class="card"><div class="hdr slate"><span>📐 1K アパート間取り図</span><span class="badge">物件案内</span></div><div class="body">
    <svg viewBox="0 0 460 220" width="100%" style="background:#fff;border:2px solid #334155;border-radius:8px;">
      <rect x="20" y="20" width="120" height="90" fill="#e2e8f0" stroke="#334155"/><text x="55" y="70" font-size="14">玄関・廊下</text>
      <rect x="20" y="110" width="120" height="90" fill="#dbeafe" stroke="#334155"/><text x="45" y="160" font-size="14">バス・トイレ</text>
      <rect x="140" y="20" width="230" height="180" fill="#fef9c3" stroke="#334155"/><text x="220" y="115" font-size="16" font-weight="bold">洋室 7畳</text>
      <rect x="370" y="20" width="70" height="180" fill="#dcfce7" stroke="#334155"/><text x="376" y="115" font-size="13">ベランダ</text>
    </svg>
  </div></div>`,

  L2393: `<div class="card slip"><div class="hdr amber"><span>⚡ 電気料金のお知らせ</span><span class="badge">今月分</span></div><div class="body">
    <div class="row"><span>先月分</span><span>4,200円</span></div>
    <div class="row"><span>今月分</span><strong>請求金額は音声を確認</strong></div>
    <div class="row"><span>引き落とし日</span><strong>今月27日</strong></div>
  </div></div>`,

  L2403: `<div class="card slip"><div class="hdr blue"><span>🧾 家賃明細表</span><span class="badge">今月分</span></div><div class="body">
    <div class="row"><span>家賃</span><strong>55,000円</strong></div>
    <div class="row"><span>管理費</span><strong>3,000円</strong></div>
    <div class="row"><span>駐車場代（利用時のみ）</span><strong>5,000円</strong></div>
  </div></div>`,

  L2416: `<div class="card"><div class="hdr green"><span>🗑️ 団地 ごみ出し表</span><span class="badge">ルール</span></div><div class="body">
    <table><tr><th>種類</th><th>曜日</th><th>場所</th></tr>
    <tr><td>燃えるごみ</td><td>月・木</td><td>1階ごみ置き場</td></tr>
    <tr><td>資源ごみ</td><td>水</td><td>駅側ネット</td></tr></table>
    <div class="warn">※ 前日の夜に出すことは禁止されています。</div>
  </div></div>`,

  L2422: `<div class="card"><div class="hdr green"><span>🔄 分別ルール変更のお知らせ</span><span class="badge">来月から</span></div><div class="body">
    <div class="row"><span>ペットボトル</span><strong>ラベルとキャップを外す</strong></div>
    <div class="row"><span>プラスチック容器</span><strong>洗ってから資源ごみへ</strong></div>
    <div class="note">※ 詳しい変更点は自治体の音声案内をご確認ください。</div>
  </div></div>`,

  L2428: `<div class="card"><div class="hdr blue"><span>📺 明日の天気予報</span><span class="badge">気象情報</span></div><div class="body">
    <table><tr><th>時間帯</th><th>午前</th><th>午後</th><th>夕方</th></tr>
    <tr><td>天気</td><td>☀️ 晴れ</td><td>☁️ くもり</td><td>☔ 予報確認</td></tr>
    <tr><td>気温</td><td>18℃</td><td>21℃</td><td>15℃</td></tr></table>
  </div></div>`,

  L2441: `<div class="card"><div class="hdr red"><span>⛰️ 地域防災マップ</span><span class="badge">避難先</span></div><div class="body">
    <div class="row"><span>地震のとき</span><strong>広い公園・学校のグラウンド</strong></div>
    <div class="row"><span>大雨・洪水のとき</span><strong>高台の市民会館（2階以上）</strong></div>
    <div class="warn">※ 災害の種類に合わせて安全な場所へ避難してください。</div>
  </div></div>`,

  L2463: `<div class="card slip"><div class="hdr blue"><span>🚅 新幹線 指定席券</span><span class="badge">JR</span></div><div class="body">
    <div class="row"><span>列車名</span><strong>のぞみ 24号（東京 → 京都）</strong></div>
    <div class="row"><span>時刻</span><strong>09:12 発 → 11:27 着</strong></div>
    <div class="row"><span>車両・座席</span><strong>会話で変更を確認</strong></div>
  </div></div>`,

  L2475: `<div class="card"><div class="hdr amber"><span>🍽️ 予約メモ</span><span class="badge">レストラン・さくら</span></div><div class="body">
    <div class="row"><span>お名前</span><strong>アリ 様</strong></div>
    <div class="row"><span>人数</span><strong>4名様</strong></div>
    <div class="row"><span>時間</span><strong>19:00（調整中）</strong></div>
  </div></div>`,

  L2489: `<div class="card"><div class="hdr slate"><span>🏬 さくらデパート フロアガイド</span><span class="badge">店内案内</span></div><div class="body">
    <table><tr><th>階</th><th>売り場</th></tr>
    <tr><td>5階</td><td>レストラン街・書店</td></tr>
    <tr><td>4階</td><td>家電・キッチン用品</td></tr>
    <tr><td>3階</td><td>紳士服・靴・カバン</td></tr>
    <tr><td>2階</td><td>婦人服・化粧品</td></tr>
    <tr><td>B1階</td><td>食料品・お惣菜</td></tr></table>
  </div></div>`,

  L2494: `<div class="card slip"><div class="hdr red"><span>🎟️ 特別割引クーポン</span><span class="badge">10% OFF</span></div><div class="body">
    <div class="big" style="color:#b91c1c;text-align:center;">お会計 10% 割引</div>
    <div class="note">※ ご利用条件：アプリ画面をレジでご提示ください（2,000円以上対象）。</div>
  </div></div>`,

  L2503: `<div class="card"><div class="hdr red"><span>✨ ポイント2倍デー案内</span><span class="badge">来週</span></div><div class="body">
    <table><tr><th>曜日</th><th>特典</th></tr>
    <tr><td>月・水</td><td>野菜10%引き</td></tr>
    <tr><td>火・木</td><td>冷凍食品半額</td></tr>
    <tr><td>金曜日（通常）</td><td>ポイント2倍（変更あり）</td></tr></table>
  </div></div>`,

  L2509: `<div class="card"><div class="hdr amber"><span>🍜 ランチメニュー</span><span class="badge">税込価格</span></div><div class="body">
    <div class="row"><span>ラーメン</span><strong>800円</strong></div>
    <div class="row"><span>チャーハン</span><strong>700円</strong></div>
    <div class="row"><span>ギョーザ（6個）</span><strong>400円</strong></div>
    <div class="row"><span>ウーロン茶</span><strong>200円</strong></div>
  </div></div>`,

  L2517: `<div class="card slip"><div class="hdr slate"><span>🧾 レシート</span><span class="badge">お買い上げ明細</span></div><div class="body">
    <div class="row"><span>お弁当</span><span>550円</span></div>
    <div class="row"><span>お茶</span><span>150円</span></div>
    <div class="row"><span>サラダ</span><span>250円</span></div>
    <div class="note">※ 合計金額の間違いや割引は店員との会話を確認してください。</div>
  </div></div>`,

  L2528: `<div class="card"><div class="hdr amber"><span>📶 カフェ店内案内</span><span class="badge">Free Wi-Fi</span></div><div class="body">
    <div class="row"><span>ネットワーク名</span><strong>Sakura_Cafe_Free</strong></div>
    <div class="row"><span>パスワード</span><strong>案内場所を会話で確認</strong></div>
    <div class="note">※ コンセントは窓側のカウンター席のみご利用いただけます。</div>
  </div></div>`,

  L2538: `<div class="card"><div class="hdr amber"><span>☕ 定休日のお知らせ</span><span class="badge">カフェ</span></div><div class="body">
    <div class="row"><span>営業時間</span><strong>10:00 〜 19:00</strong></div>
    <div class="row"><span>通常定休日</span><strong>毎週水曜日（祝日の場合は変更）</strong></div>
  </div></div>`,

  L2545: `<div class="card"><div class="hdr red"><span>🐟 スーパー鮮魚コーナー</span><span class="badge">本日の特売</span></div><div class="body">
    <div class="row"><span>お刺身盛り合わせ</span><strong>800円</strong></div>
    <div class="row"><span>海藻サラダ</span><strong>300円</strong></div>
    <div class="note">※ 18時以降は割引シールが貼られます。</div>
  </div></div>`,

  L2558: `<div class="card"><div class="hdr blue"><span>🚆 運行情報掲示板</span><span class="badge">JR・私鉄</span></div><div class="body">
    <table><tr><th>路線</th><th>状況</th></tr>
    <tr><td>南線</td><td style="color:#15803d;font-weight:700;">平常運転</td></tr>
    <tr><td>北線</td><td style="color:#b91c1c;font-weight:700;">遅延中（約15分遅れ）</td></tr></table>
  </div></div>`,

  L2582: `<div class="card slip"><div class="hdr amber"><span>🚚 宅配便 お届け予定</span><span class="badge">再配達</span></div><div class="body">
    <div class="row"><span>お荷物番号</span><strong>4820-1193-8802</strong></div>
    <div class="row"><span>時間帯指定</span><strong>① 午前中 ② 14-16 ③ 16-18 ④ 18-20</strong></div>
  </div></div>`
};

(async () => {
  const browser = await puppeteer.launch({
    executablePath: '/data/data/com.termux/files/usr/bin/chromium-browser',
    headless: 'new',
    args: ['--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage']
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 540, height: 800, deviceScaleFactor: 2 });

  let count = 0;
  for (const [id, bodyHtml] of Object.entries(CARDS)) {
    const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body>${bodyHtml}</body></html>`;
    await page.setContent(html, { waitUntil: 'load' });
    const el = await page.$('.card');
    const outPath = path.join(OUT_DIR, `${id}_card.png`);
    await el.screenshot({ path: outPath });
    count++;
  }
  await browser.close();
  console.log(`Rendered ${count} listen cards to ${OUT_DIR}`);
})();
