const fs = require('fs');
const path = require('path');
const puppeteer = require('puppeteer-core');

const ROOT = '/data/data/com.termux/files/home/jft-mock-cbt';
const DATA_DIR = path.join(ROOT, 'data');
const OUT_DIR = path.join(ROOT, 'images', 'cards');
fs.mkdirSync(OUT_DIR, { recursive: true });

// Preload local repo images as base64 data URIs so coupons/posters have real photos & Mondai 3 illustrations!
const IMG_CACHE = {};
function loadImg(name) {
  if (IMG_CACHE[name] !== undefined) return IMG_CACHE[name];
  const fp = path.join(ROOT, 'images', name);
  if (fs.existsSync(fp)) {
    IMG_CACHE[name] = 'data:image/png;base64,' + fs.readFileSync(fp).toString('base64');
  } else {
    IMG_CACHE[name] = '';
  }
  return IMG_CACHE[name];
}

function svgDataUri(svg) {
  return "data:image/svg+xml;utf8," + encodeURIComponent(svg);
}

function pickCardPhoto(text, type) {
  // Specific distinct photos / Mondai-3 art / custom colored Japanese vector illustrations (NO ramen spam!)
  if (/ラーメン/.test(text)) return loadImg("ramen_photo.png");
  if (/天ぷら/.test(text)) return svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="14" fill="#fff7ed"/><ellipse cx="60" cy="68" rx="44" ry="24" fill="#1e293b"/><ellipse cx="60" cy="65" rx="38" ry="19" fill="#334155"/><path d="M34 62 Q48 36 68 50 Q56 68 34 62 Z" fill="#f59e0b" stroke="#b45309" stroke-width="2"/><path d="M54 66 Q70 38 88 54 Q76 72 54 66 Z" fill="#fbbf24" stroke="#b45309" stroke-width="2"/><circle cx="30" cy="86" r="14" fill="#fff" stroke="#cbd5e1" stroke-width="2"/><circle cx="92" cy="86" r="12" fill="#991b1b"/></svg>`);
  if (/パン|ベーカリー|ケーキ/.test(text)) return svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="14" fill="#fef3c7"/><ellipse cx="60" cy="70" rx="38" ry="22" fill="#d97706" stroke="#78350f" stroke-width="2.5"/><ellipse cx="60" cy="62" rx="30" ry="14" fill="#fbbf24"/><line x1="45" y1="54" x2="52" y2="66" stroke="#92400e" stroke-width="3" stroke-linecap="round"/><line x1="60" y1="52" x2="67" y2="64" stroke="#92400e" stroke-width="3" stroke-linecap="round"/><line x1="74" y1="54" x2="80" y2="66" stroke="#92400e" stroke-width="3" stroke-linecap="round"/></svg>`);
  if (/カレー/.test(text)) return svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="14" fill="#fffbeb"/><ellipse cx="60" cy="64" rx="44" ry="30" fill="#fff" stroke="#cbd5e1" stroke-width="2.5"/><path d="M22 64 A38 24 0 0 0 98 64 Z" fill="#b45309"/><path d="M22 64 A38 24 0 0 1 62 40 L60 64 Z" fill="#f8fafc"/><circle cx="75" cy="56" r="5" fill="#ea580c"/><circle cx="48" cy="72" r="4" fill="#facc15"/></svg>`);
  if (/弁当|定食|料理|レストラン|食事|居酒屋|焼肉|やき肉/.test(text)) return loadImg("serve_food.png");
  if (/くだもの|果物|りんご|スーパー|野菜|みかん/.test(text)) return loadImg("fruits.png");
  if (/おかし|ビスケット/.test(text)) return loadImg("biscuits.png");
  if (/おちゃ|お茶|ドリンク|コーヒー|ジュース|喫茶/.test(text)) return loadImg("oolong_tea.png");
  if (/バーベキュー|BBQ/.test(text)) return loadImg("bbq.png");
  if (/スポーツ|ジム|クラブ/.test(text)) return svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="14" fill="#eff6ff"/><rect x="22" y="54" width="76" height="12" rx="4" fill="#334155"/><rect x="26" y="34" width="14" height="52" rx="4" fill="#2563eb"/><rect x="80" y="34" width="14" height="52" rx="4" fill="#2563eb"/><rect x="14" y="42" width="10" height="36" rx="3" fill="#1d4ed8"/><rect x="96" y="42" width="10" height="36" rx="3" fill="#1d4ed8"/></svg>`);
  if (/家電|ポイント|でんしレンジ/.test(text)) return svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="14" fill="#fef2f2"/><rect x="18" y="30" width="84" height="60" rx="10" fill="#dc2626"/><text x="60" y="58" text-anchor="middle" font-size="18" font-weight="900" fill="#fef08a">POINT</text><text x="60" y="79" text-anchor="middle" font-size="16" font-weight="900" fill="#fff">10%還元</text></svg>`);
  if (/洗濯|コインランドリー|寮/.test(text)) return svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="14" fill="#ecfeff"/><rect x="28" y="20" width="64" height="80" rx="8" fill="#fff" stroke="#0284c7" stroke-width="3"/><circle cx="60" cy="66" r="21" fill="#bae6fd" stroke="#0284c7" stroke-width="3"/><circle cx="42" cy="32" r="4" fill="#0284c7"/><circle cx="54" cy="32" r="4" fill="#38bdf8"/></svg>`);
  if (/荷物|宅配|不在/.test(text)) return svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="14" fill="#fffbeb"/><rect x="26" y="34" width="68" height="54" rx="4" fill="#d97706" stroke="#78350f" stroke-width="2.5"/><line x1="26" y1="50" x2="94" y2="50" stroke="#78350f" stroke-width="2.5"/><rect x="52" y="34" width="16" height="24" fill="#fef3c7"/></svg>`);
  if (/サッカー|体育館|練習/.test(text)) return svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="14" fill="#f0fdf4"/><circle cx="60" cy="60" r="36" fill="#fff" stroke="#1e293b" stroke-width="3"/><polygon points="60,42 74,52 69,68 51,68 46,52" fill="#1e293b"/></svg>`);
  if (/旅行|箱根|温泉|ホテル|観光|祭り/.test(text)) return loadImg("japan_travel.png");
  if (/バス|乗り場/.test(text)) return loadImg("bus.png");
  if (/電車|駅|新幹線|台風/.test(text)) return loadImg("train_accident.png");
  if (/病院|クリニック|健康|風邪|熱|くすり/.test(text)) return loadImg("cough_breath.png");
  if (/工場|安全|ヘルメット|作業/.test(text)) return loadImg("morning_briefing.png");
  if (/火災|火事|消防|避難|訓練/.test(text)) return loadImg("fire_extinguisher.png");
  if (/ごみ|ゴミ|ペットボトル/.test(text)) return loadImg("trash_bin.png");
  if (/エアコン|冷房|暖房|空調/.test(text)) return loadImg("ac_broken.png");
  if (/送別会|パーティー|交流/.test(text)) return loadImg("party.png");
  if (/図書館|教室|本|テスト|勉強/.test(text)) return loadImg("reading_sofa.png");
  if (/旅館|フロント|チェックイン/.test(text)) return loadImg("ryokan_desk.png");
  if (/カメラ|写真/.test(text)) return loadImg("camera.png");
  if (type === "coupon") return svgDataUri(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><rect width="120" height="120" rx="14" fill="#fef2f2"/><circle cx="60" cy="60" r="42" fill="#dc2626"/><text x="60" y="57" text-anchor="middle" font-size="22" font-weight="900" fill="#fef08a">割引</text><text x="60" y="78" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">COUPON</text></svg>`);
  return "";
}

const cards = [];
const seen = new Map();
for (const fn of fs.readdirSync(DATA_DIR).filter(f => /^m\d+\.json$/.test(f)).sort()) {
  const d = JSON.parse(fs.readFileSync(path.join(DATA_DIR, fn), 'utf8'));
  for (const q of d.sections[3].questions) {
    const c = q.card;
    if (!c) continue;
    const sig = JSON.stringify([c.type || '', c.title || c.subject || c.author || '', c.body || '']);
    if (!seen.has(sig)) {
      const idx = cards.length + 1;
      const file = `r${String(idx).padStart(3, '0')}.png`;
      seen.set(sig, file);
      cards.push({ idx, file, sig, card: c });
    }
  }
}
console.log(`Collected ${cards.length} unique cards.`);

function esc(s) {
  return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function renderPipeTable(body, isWhiteboard = false) {
  const lines = String(body || '').split('\n');
  let html = '';
  let rows = [];
  const flush = () => {
    if (!rows.length) return;
    html += `<table class="grid-tbl">${rows.map((cells, ri) => {
      const tag = ri === 0 ? 'th' : 'td';
      return `<tr>${cells.map(cell => {
        const val = cell.trim() === '●' && isWhiteboard ? `<span class="magnet"></span>` : esc(cell.trim());
        return `<${tag}>${val}</${tag}>`;
      }).join('')}</tr>`;
    }).join('')}</table>`;
    rows = [];
  };
  for (const raw of lines) {
    if (raw.includes('｜')) {
      rows.push(raw.split('｜'));
    } else {
      flush();
      if (raw.trim()) html += `<div class="line">${esc(raw.trim())}</div>`;
    }
  }
  flush();
  return html;
}

function formatStructuredBody(body) {
  if (String(body || '').includes('｜')) return renderPipeTable(body, false);
  const lines = String(body || '').split('\n');
  let html = '';
  let tableRows = [];
  const flushTable = () => {
    if (tableRows.length >= 2) {
      html += `<table class="jp-tbl">${tableRows.map(([k, v]) => `<tr><th>${esc(k)}</th><td>${esc(v)}</td></tr>`).join('')}</table>`;
    } else {
      for (const [k, v] of tableRows) html += `<div class="line"><b>${esc(k)}：</b>${esc(v)}</div>`;
    }
    tableRows = [];
  };
  for (const raw of lines) {
    const line = raw.trim();
    if (!line) { flushTable(); html += `<div class="gap"></div>`; continue; }
    const m = line.match(/^(?:[●★・※]\s*)?([^：:]{2,14})[：:]\s*(.+)$/);
    if (m && !line.startsWith('※') && !line.startsWith('http')) {
      tableRows.push([m[1].trim(), m[2].trim()]);
    } else {
      flushTable();
      html += `<div class="line">${esc(line)}</div>`;
    }
  }
  flushTable();
  return html;
}

function qrSvg(seed) {
  let cells = '';
  for (let r = 0; r < 9; r++) {
    for (let c = 0; c < 9; c++) {
      const corner = (r < 3 && c < 3) || (r < 3 && c >= 6) || (r >= 6 && c < 3);
      if (corner || (((seed * 31 + r * 17 + c * 13) % 7) < 3)) {
        cells += `<rect x="${c * 4.5}" y="${r * 4.5}" width="4" height="4" fill="#0f172a"/>`;
      }
    }
  }
  return `<svg width="42" height="42" viewBox="0 0 41 41">${cells}</svg>`;
}

function renderCardHtml(item) {
  const c = item.card;
  const t = c.type || 'notice';
  const lay = c.layout || '';
  const titleText = c.title || c.subject || c.author || '';
  const fullText = titleText + ' ' + (c.body || '');
  const photo = pickCardPhoto(fullText, t);

  // 1. WHITEBOARD 行動予定表
  if (lay === 'whiteboard') {
    return `
      <div class="wb-wrap">
        <div class="wb-hd"><span>📋 ${esc(titleText)}</span></div>
        <div class="wb-board">${renderPipeTable(c.body, true)}</div>
      </div>`;
  }

  // 2. 3-MODEL COMPARISON TABLE
  if (lay === 'compare') {
    return `
      <div class="cmp-wrap">
        <div class="cmp-hd">${esc(titleText)}</div>
        <div class="cmp-body">${renderPipeTable(c.body, false)}</div>
      </div>`;
  }

  // 3. LED TRAIN BOARD
  if (lay === 'led' || (/案内板|運行|遅れ|発車/.test(titleText) && /番線|分|発/.test(c.body || ''))) {
    const rows = (c.body || '').split('\n').filter(Boolean).map(l => {
      const parts = l.split('｜');
      if (parts.length > 1) return `<div class="led-row">${parts.map(p => `<span>${esc(p)}</span>`).join('')}</div>`;
      return `<div class="led-row">${esc(l)}</div>`;
    }).join('');
    return `
      <div class="box-wrap">
        <div class="box-title-bar">🚉 ${esc(titleText)}</div>
        <div class="led-board">${rows}</div>
      </div>`;
  }

  // 4. COOL BIZ POSTER
  if (lay === 'coolbiz') {
    return `
      <div class="cool-poster">
        <div class="cool-top">❄ COOL BIZ（クールビズ）</div>
        <div class="cool-title">${esc(titleText)}</div>
        <div class="cool-body">${formatStructuredBody(c.body)}</div>
      </div>`;
  }

  // 5. TRASH COLOR BAGS GUIDE
  if (lay === 'trashgrid') {
    const bagColors = [
      { cls: 'b-blue', lbl: '青い袋', col: '#2563eb' },
      { cls: 'b-red', lbl: '赤い袋', col: '#dc2626' },
      { cls: 'b-yel', lbl: '黄色い袋', col: '#ca8a04' }
    ];
    const lines = (c.body || '').split('\n').filter(Boolean);
    return `
      <div class="trash-poster">
        <div class="trash-hd">♻ ${esc(titleText)}</div>
        <div class="trash-cols">
          ${lines.map((l, i) => {
            const b = bagColors[i % 3];
            return `<div class="trash-col"><div class="bag-badge" style="background:${b.col}">🛍 ${b.lbl}</div><div class="bag-txt">${esc(l)}</div></div>`;
          }).join('')}
        </div>
      </div>`;
  }

  // 6. ALLERGY ONIGIRI
  if (lay === 'allergy') {
    return `
      <div class="allergy-card">
        <div class="onigiri-art">
          <svg width="70" height="66" viewBox="0 0 80 74"><path d="M40 6 Q72 56 66 64 Q40 70 14 64 Q8 56 40 6 Z" fill="#fff" stroke="#1e293b" stroke-width="3"/><rect x="27" y="42" width="26" height="24" rx="3" fill="#1e293b"/><text x="40" y="34" text-anchor="middle" font-size="11" font-weight="800" fill="#ea580c">えび</text></svg>
        </div>
        <div class="allergy-main">
          <div class="allergy-title">${esc(titleText)}</div>
          <div class="allergy-body">${formatStructuredBody(c.body)}</div>
        </div>
      </div>`;
  }

  // 7. SHINKANSEN TICKET
  if (lay === 'shinkansen' || t === 'ticket') {
    return `
      <div class="jr-ticket">
        <div class="jr-top">
          <span class="jr-title">🚄 ${esc(titleText)}</span>
          <span class="jr-no">No.${String(item.idx).padStart(3, '0')}</span>
        </div>
        <div class="jr-flex">
          <div class="jr-body">${formatStructuredBody(c.body)}</div>
          ${photo ? `<img class="card-thumb" src="${photo}">` : ''}
        </div>
        <div class="jr-foot">
          <span>係員にご提示ください</span>
          ${qrSvg(item.idx)}
        </div>
      </div>`;
  }

  // 8. COUPON / FOOD MENU FLYER (with real food photo + starburst seal!)
  if (t === 'coupon') {
    const badge = esc(c.badge || '一割引！');
    return `
      <div class="flyer-card">
        <div class="starburst"><span>${badge}</span></div>
        <div class="flyer-hd">
          <div class="flyer-kicker">🌸 本日のおすすめ・お得情報</div>
          <div class="flyer-title">${esc(titleText)}</div>
        </div>
        <div class="flyer-split">
          <div class="flyer-body">${formatStructuredBody(c.body)}</div>
          ${photo ? `<div class="flyer-photo-box"><img src="${photo}"></div>` : ''}
        </div>
        <div class="flyer-foot">※ お会計時にご提示ください</div>
      </div>`;
  }

  // 9. EMAIL
  if (t === 'email') {
    const subj = esc(c.subject || c.title || 'ご連絡');
    const from = esc(c.from || '担当者');
    const to = esc(c.to || 'あなた');
    return `
      <div class="jp-mail">
        <div class="mail-top">
          <div>
            <div class="mail-h">連絡メール</div>
            <div class="mail-s">件名：${subj}</div>
            <div class="mail-f">差出人：${from} ／ 宛先：${to}</div>
          </div>
          <svg width="42" height="30" viewBox="0 0 46 34"><rect x="2" y="2" width="42" height="30" rx="3" fill="#fff" stroke="#0f172a" stroke-width="2"/><polyline points="2,4 23,20 44,4" fill="none" stroke="#0f172a" stroke-width="2"/></svg>
        </div>
        <div class="mail-hr"></div>
        <div class="mail-content">${formatStructuredBody(c.body)}</div>
      </div>`;
  }

  // 10. SNS & LINE
  if (t === 'sns') {
    const author = esc(c.author || c.title || 'メッセージ');
    const date = esc(c.date || '今日');
    const isChat = /LINE|チャット|メッセージ|トーク/.test(fullText);
    if (isChat) {
      return `
        <div class="phone-frame">
          <div class="phone-bar"><span>‹</span><b>${author}</b><span>≡</span></div>
          <div class="phone-date"><span>${date}</span></div>
          <div class="chat-wrap">
            <div class="chat-av">${author.slice(0, 1)}</div>
            <div class="chat-bbl">${esc(c.body).replace(/\n/g, '<br>')}</div>
          </div>
        </div>`;
    }
    return `
      <div class="sns-box">
        <div class="sns-top">
          <div class="sns-av">${author.slice(0, 1)}</div>
          <div><div class="sns-auth">${author}</div><div class="sns-dt">${date}</div></div>
        </div>
        <div class="sns-split">
          <div class="sns-txt">${esc(c.body).replace(/\n/g, '<br>')}</div>
          ${photo ? `<img class="card-thumb" src="${photo}">` : ''}
        </div>
      </div>`;
  }

  // 11. POSTER (with corner Mondai-3 / real photo graphic!)
  if (t === 'poster') {
    const isWarn = /安全|注意|禁止|火災|訓練|ルール|規則/.test(fullText);
    return `
      <div class="poster-box ${isWarn ? 'warn' : 'info'}">
        <div class="poster-pin"></div>
        <div class="poster-hd">${esc(titleText)}</div>
        <div class="poster-inner">
          <div class="poster-txt">${formatStructuredBody(c.body)}</div>
          ${photo ? `<img class="card-thumb" src="${photo}">` : ''}
        </div>
      </div>`;
  }

  // 12. NOTICE (with corner visual!)
  return `
    <div class="notice-box">
      <div class="notice-hd">
        <div class="notice-title">${esc(titleText)}</div>
      </div>
      <div class="notice-hr"></div>
      <div class="notice-split">
        <div class="notice-txt">${formatStructuredBody(c.body)}</div>
        ${photo ? `<img class="card-thumb" src="${photo}">` : ''}
      </div>
    </div>`;
}

const CSS = `
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: "Noto Sans JP", "Hiragino Kaku Gothic ProN", "Yu Gothic", "Meiryo", sans-serif; background: transparent; }
  #stage { display: inline-block; padding: 10px; background: #e5e7eb; }
  .line { margin-bottom: 4px; }
  .gap { height: 7px; }
  .jp-tbl, .grid-tbl { width: 100%; border-collapse: collapse; margin: 6px 0 8px; font-size: 13px; background: #fff; }
  .jp-tbl th, .jp-tbl td, .grid-tbl th, .grid-tbl td { border: 1.5px solid #334155; padding: 5px 8px; text-align: left; }
  .jp-tbl th, .grid-tbl th { background: #f1f5f9; font-weight: 800; color: #0f172a; }
  .magnet { display: inline-block; width: 14px; height: 14px; border-radius: 50%; background: #1d4ed8; box-shadow: inset -2px -2px 3px rgba(0,0,0,.3); }
  .card-thumb { width: 96px; height: 96px; object-fit: cover; border-radius: 8px; border: 1.5px solid #cbd5e1; background: #fff; flex-shrink: 0; }

  /* WHITEBOARD */
  .wb-wrap { width: 480px; background: #f8fafc; border: 3px solid #64748b; border-radius: 8px; padding: 14px; }
  .wb-hd { font-size: 16px; font-weight: 800; margin-bottom: 8px; color: #0f172a; }
  .wb-board { background: #fff; padding: 6px; border: 1px solid #cbd5e1; }

  /* COMPARE */
  .cmp-wrap { width: 490px; background: #fff; border: 2px solid #1e293b; border-radius: 8px; padding: 14px; }
  .cmp-hd { font-size: 17px; font-weight: 800; text-align: center; margin-bottom: 8px; color: #0f172a; border-bottom: 2px solid #0284c7; padding-bottom: 6px; }

  /* COOLBIZ */
  .cool-poster { width: 460px; background: linear-gradient(180deg, #e0f2fe, #f0f9ff); border: 2.5px solid #0284c7; border-radius: 10px; padding: 16px; }
  .cool-top { font-size: 12px; font-weight: 800; color: #0369a1; text-align: center; letter-spacing: 1px; }
  .cool-title { font-size: 18px; font-weight: 900; color: #0c4a6e; text-align: center; margin: 4px 0 10px; }
  .cool-body { background: #fff; padding: 12px; border-radius: 8px; border: 1px solid #bae6fd; font-size: 14px; }

  /* TRASH GRID */
  .trash-poster { width: 480px; background: #fff; border: 2.5px solid #1e293b; border-radius: 8px; padding: 14px; }
  .trash-hd { font-size: 17px; font-weight: 800; text-align: center; margin-bottom: 10px; }
  .trash-cols { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
  .trash-col { background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 8px; font-size: 12.5px; line-height: 1.5; }
  .bag-badge { color: #fff; font-weight: 800; font-size: 12px; padding: 4px 6px; border-radius: 5px; text-align: center; margin-bottom: 6px; }

  /* ALLERGY */
  .allergy-card { width: 460px; background: #fff7ed; border: 2.5px solid #ea580c; border-radius: 10px; padding: 14px 16px; display: flex; gap: 14px; align-items: center; }
  .allergy-title { font-size: 17px; font-weight: 800; color: #9a3412; margin-bottom: 6px; }
  .allergy-body { font-size: 13.5px; line-height: 1.6; }

  /* FLYER COUPON */
  .flyer-card { width: 480px; background: linear-gradient(135deg, #fef3c7 0%, #fff7ed 100%); border: 3px solid #d97706; border-radius: 10px; padding: 16px; color: #0f172a; position: relative; line-height: 1.6; }
  .starburst { position: absolute; top: -8px; right: 12px; background: #dc2626; color: #fef08a; font-weight: 900; font-size: 13px; padding: 9px 14px; border-radius: 999px; border: 2.5px solid #fef08a; box-shadow: 0 3px 6px rgba(0,0,0,.25); transform: rotate(6deg); }
  .flyer-hd { padding-right: 110px; margin-bottom: 10px; border-bottom: 2px dashed #f59e0b; padding-bottom: 6px; }
  .flyer-kicker { font-size: 12px; font-weight: 800; color: #b45309; }
  .flyer-title { font-size: 18px; font-weight: 900; color: #7c2d12; margin-top: 2px; }
  .flyer-split { display: flex; gap: 12px; align-items: center; }
  .flyer-body { flex: 1; font-size: 13.8px; background: rgba(255,255,255,.92); border: 1.5px solid #fcd34d; padding: 10px; border-radius: 8px; }
  .flyer-photo-box img { width: 116px; height: 116px; object-fit: cover; border-radius: 10px; border: 2px solid #fff; box-shadow: 0 3px 8px rgba(0,0,0,.18); }
  .flyer-foot { margin-top: 8px; font-size: 11.5px; font-weight: 700; color: #9a3412; }

  /* JR TICKET */
  .jr-ticket { width: 470px; background: linear-gradient(180deg, #cffafe 0%, #ecfeff 100%); border: 2px solid #0284c7; border-radius: 8px; padding: 14px 16px; color: #0f172a; line-height: 1.55; }
  .jr-top { display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #0369a1; padding-bottom: 6px; margin-bottom: 10px; }
  .jr-title { font-size: 16.5px; font-weight: 800; color: #0c4a6e; }
  .jr-no { font-size: 11.5px; font-weight: 800; background: #0369a1; color: #fff; padding: 2px 8px; border-radius: 4px; }
  .jr-flex { display: flex; gap: 10px; align-items: center; }
  .jr-body { flex: 1; font-size: 13.8px; background: rgba(255,255,255,.84); padding: 9px 11px; border-radius: 6px; border: 1px solid #bae6fd; }
  .jr-foot { display: flex; justify-content: space-between; align-items: center; margin-top: 10px; padding-top: 8px; border-top: 1.5px dashed #38bdf8; font-size: 12px; font-weight: 700; color: #0369a1; }

  /* NOTICE & POSTER & EMAIL & SNS & LED */
  .notice-box { width: 470px; background: #fafaf9; border: 2px solid #1e293b; padding: 15px 17px; color: #0f172a; line-height: 1.6; font-size: 14px; }
  .notice-title { font-size: 17.5px; font-weight: 800; }
  .notice-hr { border-top: 2px solid #334155; margin: 8px 0 10px; }
  .notice-split, .sns-split { display: flex; gap: 12px; align-items: flex-start; }
  .notice-txt, .sns-txt { flex: 1; }

  .poster-box { width: 470px; background: #fefce8; border: 2.5px solid #1e293b; border-radius: 6px; padding: 15px 17px; color: #0f172a; line-height: 1.6; }
  .poster-box.info { background: #f0fdf4; border-color: #166534; }
  .poster-pin { width: 13px; height: 13px; border-radius: 50%; background: #dc2626; border: 2px solid #7f1d1d; margin: 0 auto 6px; }
  .poster-hd { font-size: 17px; font-weight: 800; text-align: center; padding-bottom: 7px; margin-bottom: 9px; border-bottom: 2px dashed #475569; }
  .poster-inner { display: flex; gap: 12px; align-items: flex-end; }
  .poster-txt { flex: 1; font-size: 13.8px; }

  .jp-mail { width: 465px; background: #fff; border: 2px solid #1e293b; padding: 15px 17px; color: #0f172a; line-height: 1.6; }
  .mail-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }
  .mail-h { font-size: 11.5px; font-weight: 800; color: #475569; }
  .mail-s { font-size: 16px; font-weight: 800; }
  .mail-f { font-size: 12px; color: #334155; margin-top: 3px; }
  .mail-hr { border-top: 1.5px solid #475569; margin: 9px 0 11px; }
  .mail-content { font-size: 14px; }

  .box-wrap { width: 465px; background: #f8fafc; border: 2px solid #1e293b; padding: 14px; }
  .box-title-bar { font-size: 16px; font-weight: 800; margin-bottom: 8px; text-align: center; }
  .led-board { background: #111827; border: 4px solid #475569; border-radius: 6px; padding: 12px; color: #fde047; font-weight: 800; font-size: 14.5px; line-height: 1.8; }
  .led-row { display: flex; justify-content: space-between; gap: 10px; border-bottom: 1px solid #1f2937; padding: 3px 0; }

  .phone-frame { width: 390px; background: #7494c0; border: 6px solid #1e293b; border-radius: 18px; overflow: hidden; }
  .phone-bar { background: #1e293b; color: #fff; padding: 9px 14px; display: flex; justify-content: space-between; font-size: 14px; }
  .phone-date { text-align: center; margin: 9px 0 6px; }
  .phone-date span { background: rgba(0,0,0,.25); color: #fff; font-size: 11px; padding: 2px 9px; border-radius: 99px; }
  .chat-wrap { display: flex; gap: 8px; padding: 4px 12px 15px; }
  .chat-av { width: 32px; height: 32px; border-radius: 50%; background: #f8fafc; color: #0f172a; font-weight: 800; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
  .chat-bbl { background: #fff; color: #0f172a; padding: 10px 12px; border-radius: 12px; font-size: 13.5px; line-height: 1.6; }

  .sns-box { width: 470px; background: #fff; border: 2px solid #334155; border-radius: 10px; padding: 14px 16px; color: #0f172a; line-height: 1.6; font-size: 14px; }
  .sns-top { display: flex; align-items: center; gap: 10px; padding-bottom: 8px; margin-bottom: 10px; border-bottom: 1.5px solid #cbd5e1; }
  .sns-av { width: 36px; height: 36px; border-radius: 50%; background: #0284c7; color: #fff; font-weight: 800; display: flex; align-items: center; justify-content: center; }
  .sns-auth { font-size: 15px; font-weight: 800; }
  .sns-dt { font-size: 12px; color: #475569; }
`;

(async () => {
  const browser = await puppeteer.launch({
    executablePath: '/data/data/com.termux/files/usr/bin/chromium-browser',
    headless: 'new',
    args: ['--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage']
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 540, height: 900, deviceScaleFactor: 2 });

  const manifest = {};
  for (const item of cards) {
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body><div id="stage">${renderCardHtml(item)}</div></body></html>`;
    await page.setContent(html, { waitUntil: 'domcontentloaded' });
    const el = await page.$('#stage');
    await el.screenshot({ path: path.join(OUT_DIR, item.file) });
    manifest[item.sig] = `images/cards/${item.file}`;
    if (item.idx % 30 === 0 || item.idx === cards.length) console.log(`Rendered ${item.idx}/${cards.length}...`);
  }
  await browser.close();
  fs.writeFileSync(path.join(OUT_DIR, 'manifest.json'), JSON.stringify(manifest, null, 2));

  // Regenerate cards-review.html with updated count (139)
  const counts = cards.reduce((acc, it) => { const t = it.card.type || 'notice'; acc[t] = (acc[t] || 0) + 1; return acc; }, {});
  const reviewHtml = `<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>JFT Reading Cards (${cards.length})</title><style>body{font-family:system-ui,sans-serif;background:#0f172a;color:#f8fafc;margin:0;padding:18px}h1{font-size:20px;margin:0 0 8px}.sub{color:#94a3b8;font-size:13px;margin-bottom:14px}.tabs{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}.tab{background:#1e293b;color:#e2e8f0;border:1px solid #334155;padding:7px 12px;border-radius:8px;cursor:pointer;font-size:13px;font-weight:600}.tab.act{background:#2563eb;border-color:#3b82f6;color:#fff}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}.tile{background:#1e293b;border:1px solid #334155;border-radius:12px;padding:10px;display:flex;flex-direction:column;gap:8px}.tile.hide{display:none}.meta{font-size:12px;color:#94a3b8;display:flex;justify-content:space-between}.tile img{width:100%;height:auto;border-radius:8px;background:#e5e7eb}</style></head><body><h1>JFT Reading Visual Cards (${cards.length})</h1><div class="sub">With real food photos, Mondai 3 illustrations, whiteboards, comparison tables & LED boards!</div><div class="tabs"><button class="tab act" onclick="flt('all',this)">All (${cards.length})</button>${Object.entries(counts).sort().map(([k,v])=>`<button class="tab" onclick="flt('${k}',this)">${k} (${v})</button>`).join('')}</div><div class="grid">${cards.map(it=>`<div class="tile" data-t="${esc(it.card.type||'notice')}"><div class="meta"><b>#${it.idx} · ${esc(it.file)}</b><span>${esc(it.card.layout||it.card.type||'notice')}</span></div><img src="images/cards/${esc(it.file)}" loading="lazy"></div>`).join('')}</div><script>function flt(t,b){document.querySelectorAll('.tab').forEach(x=>x.classList.remove('act'));b.classList.add('act');document.querySelectorAll('.tile').forEach(el=>el.classList.toggle('hide',t!=='all'&&el.dataset.t!==t));}</script></body></html>`;
  fs.writeFileSync(path.join(ROOT, 'cards-review.html'), reviewHtml);
  console.log('Done! cards-review.html updated with', cards.length, 'cards!');
})();
