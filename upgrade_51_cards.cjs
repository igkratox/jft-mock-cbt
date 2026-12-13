const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');
const puppeteer = require('puppeteer-core');

const ROOT = '/data/data/com.termux/files/home/jft-mock-cbt';
const DATA_DIR = path.join(ROOT, 'data');
const OUT_DIR = path.join(ROOT, 'images', 'cards');

// Protect all 81 Gemini-generated cards so we NEVER overwrite them
const COMMITS = ['30ccf79', 'b6d2ed3', 'e96b495', '7d131de', '558cede'];
const GEMINI_PROTECTED = new Set(['images/cards/r069.png']);
for (const c of COMMITS) {
  const out = execSync(`git -C ${ROOT} show --name-only --pretty=format: ${c}`, { encoding: 'utf8' });
  for (const line of out.split(/\r?\n/)) {
    if (line.startsWith('images/cards/')) GEMINI_PROTECTED.add(line.trim());
  }
}

const IMG_CACHE = {};
function loadImg(name) {
  if (IMG_CACHE[name] !== undefined) return IMG_CACHE[name];
  const fp = path.join(ROOT, 'images', name);
  IMG_CACHE[name] = fs.existsSync(fp) ? 'data:image/png;base64,' + fs.readFileSync(fp).toString('base64') : '';
  return IMG_CACHE[name];
}

function esc(s) {
  return String(s || '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function formatBody(body) {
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
  for (let r = 0; r < 11; r++) {
    for (let c = 0; c < 11; c++) {
      const tl = r < 3 && c < 3, tr = r < 3 && c >= 8, bl = r >= 8 && c < 3;
      const on = tl || tr || bl || (((seed * 37 + r * 19 + c * 13) % 7) < 3);
      if (on) cells += `<rect x="${c * 4}" y="${r * 4}" width="3.6" height="3.6" fill="#0f172a"/>`;
    }
  }
  return `<svg width="44" height="44" viewBox="0 0 44 44">${cells}</svg>`;
}

function barcodeSvg(seed) {
  let bars = '';
  let x = 0;
  for (let i = 0; i < 26; i++) {
    const w = ((seed + i * 7) % 3) + 1;
    bars += `<rect x="${x}" y="0" width="${w}" height="22" fill="#0f172a"/>`;
    x += w + (((seed + i * 3) % 2) + 1.4);
  }
  return `<svg width="${Math.ceil(x)}" height="22" viewBox="0 0 ${Math.ceil(x)} 22">${bars}</svg>`;
}

function statusBar(dark = false) {
  const col = dark ? '#ffffff' : '#0f172a';
  return `
    <div class="sb" style="color:${col}">
      <span class="sb-time">9:41</span>
      <span class="sb-icons">
        <svg width="15" height="10" viewBox="0 0 15 10"><rect x="0" y="6" width="2.5" height="4" rx=".5" fill="${col}"/><rect x="4" y="4" width="2.5" height="6" rx=".5" fill="${col}"/><rect x="8" y="2" width="2.5" height="8" rx=".5" fill="${col}"/><rect x="12" y="0" width="2.5" height="10" rx=".5" fill="${col}"/></svg>
        <svg width="20" height="10" viewBox="0 0 22 11"><rect x="0.5" y="0.5" width="18" height="10" rx="2.5" fill="none" stroke="${col}" stroke-width="1.2"/><rect x="2" y="2" width="14" height="7" rx="1" fill="${col}"/><rect x="19.5" y="3.5" width="2" height="4" rx=".8" fill="${col}"/></svg>
      </span>
    </div>`;
}

function renderTargetHtml(item) {
  const c = item.card;
  const t = c.type || 'notice';
  const titleText = c.title || c.subject || c.author || '';
  const fullText = titleText + ' ' + (c.body || '');

  // 1. EMAIL -> Realistic Mobile Gmail / Mail App Screen
  if (t === 'email') {
    const subj = esc((c.subject || c.title || 'ご連絡').replace(/^件名[：:]\s*/, ''));
    const from = esc(c.from || '担当者');
    const to = esc(c.to || 'あなた');
    const initial = from.slice(0, 1) || '担';
    const colors = ['#2563eb', '#059669', '#d97706', '#7c3aed', '#0284c7'];
    const avCol = colors[item.idx % colors.length];
    return `
      <div class="desk-pad">
        <div class="phone-shell">
          ${statusBar(false)}
          <div class="gmail-top">
            <span class="g-ic">‹</span>
            <div class="g-acts">
              <span>📥</span><span>🗑</span><span>✉</span><span>⋮</span>
            </div>
          </div>
          <div class="gmail-subj-row">
            <div class="gmail-subj">${subj}</div>
            <span class="inbox-tag">受信トレイ</span>
          </div>
          <div class="gmail-meta">
            <div class="g-av" style="background:${avCol}">${initial}</div>
            <div class="g-from-col">
              <div class="g-from-line"><b>${from}</b> <span class="g-time">10:24</span></div>
              <div class="g-to-line">宛先: ${to} ▾</div>
            </div>
            <span class="g-reply">↩</span>
          </div>
          <div class="gmail-body">${formatBody(c.body)}</div>
          <div class="gmail-foot-btns">
            <div class="g-btn">↩ 返信</div>
            <div class="g-btn">↪ 転送</div>
          </div>
        </div>
      </div>`;
  }

  // 2. SNS -> LINE Chat / Flea Market / X Post
  if (t === 'sns') {
    const author = esc(c.author || c.title || 'メッセージ');
    const date = esc(c.date || '今日');
    const isFlea = /フリマ|出品|炊飯器|電子レンジ|通販/.test(fullText);
    if (isFlea) {
      const pic = /電子レンジ/.test(fullText) ? loadImg('power_button.png') : '';
      return `
        <div class="desk-pad">
          <div class="phone-shell">
            ${statusBar(false)}
            <div class="flea-bar">
              <span>‹</span><b>商品ページ・案内</b><span>↗</span>
            </div>
            <div class="flea-hero">
              <div class="flea-tag">SOLD / 出品中</div>
              ${pic ? `<img src="${pic}" class="flea-img">` : `<div class="flea-icon">📦</div>`}
            </div>
            <div class="flea-body">
              <div class="flea-title">${author}</div>
              <div class="flea-meta"><span>送料込み</span> · <span>匿名配送</span></div>
              <div class="flea-desc">${formatBody(c.body)}</div>
            </div>
          </div>
        </div>`;
    }

    const isPublicPost = /SNS 投稿|さくら市の 暮らし/.test(fullText);
    if (isPublicPost) {
      const handle = /郵便局/.test(fullText) ? '@sakura_post' : /市役所/.test(fullText) ? '@sakura_city' : '@kenji_jp';
      return `
        <div class="desk-pad">
          <div class="phone-shell">
            ${statusBar(false)}
            <div class="x-bar"><span>‹</span><b>ポスト</b><span>⋮</span></div>
            <div class="x-card">
              <div class="x-head">
                <div class="x-av">${author.slice(0, 1)}</div>
                <div>
                  <div class="x-name">${author} <span class="x-ver">✓</span></div>
                  <div class="x-handle">${handle} · ${date}</div>
                </div>
              </div>
              <div class="x-text">${esc(c.body).replace(/\n/g, '<br>')}</div>
              <div class="x-foot">
                <span>💬 4</span><span>🔁 12</span><span>♡ 38</span><span>🔖</span>
              </div>
            </div>
          </div>
        </div>`;
    }

    // Default SNS = Realistic Japanese LINE Chat Screen
    const cleanName = author.replace(/^LINE\s*メッセージ[：:]\s*/, '');
    return `
      <div class="desk-pad">
        <div class="phone-shell line-shell">
          ${statusBar(true)}
          <div class="line-bar">
            <span class="l-back">‹</span>
            <b class="l-name">${cleanName}</b>
            <span class="l-right">📞 &nbsp; ≡</span>
          </div>
          <div class="line-bg">
            <div class="line-date"><span>${date}</span></div>
            <div class="line-row">
              <div class="line-av">${cleanName.slice(0, 1)}</div>
              <div class="line-bbl-col">
                <div class="line-bbl">${esc(c.body).replace(/\n/g, '<br>')}</div>
              </div>
              <div class="line-time">14:15</div>
            </div>
          </div>
          <div class="line-input">
            <span>＋</span><span>📷</span><span>🖼</span>
            <div class="l-pill">メッセージを入力</div>
            <span>🎤</span>
          </div>
        </div>
      </div>`;
  }

  // 3. TICKET -> 5 Authentic Subtypes on Desk
  // 3a. Delivery Absence Slip (ご不在連絡票)
  if (/不在連絡票/.test(titleText)) {
    return `
      <div class="wood-desk">
        <div class="deliv-slip">
          <div class="deliv-hd">
            <span>📦 ご不在連絡票（再配達のご案内）</span>
            <span class="deliv-no">No.${String(item.idx).padStart(3, '0')}</span>
          </div>
          <div class="deliv-body">${formatBody(c.body)}</div>
          <div class="deliv-foot">
            <div>${barcodeSvg(item.idx)}<div class="deliv-sub">お問い合わせ番号: 4920-${1000 + item.idx}-88</div></div>
            ${qrSvg(item.idx)}
          </div>
        </div>
      </div>`;
  }

  // 3b. Pharmacy Medicine Bag (お薬の説明書)
  if (/お薬|おくすり/.test(titleText)) {
    return `
      <div class="wood-desk">
        <div class="med-bag">
          <div class="med-hd">
            <div class="med-cross">＋</div>
            <div>
              <div class="med-sub">さくら調剤薬局・お薬の説明書</div>
              <div class="med-title">${esc(titleText)}</div>
            </div>
          </div>
          <div class="med-body">${formatBody(c.body)}</div>
          <div class="med-foot">※ ご不明な点は薬剤師までお尋ねください</div>
        </div>
      </div>`;
  }

  // 3c. JR / Train / Bus Ticket (JR, のりば, バス, 券売機)
  if (/JR|のりば|バス|乗車券|チケット|券売機/.test(titleText)) {
    const isBus = /バス/.test(titleText);
    return `
      <div class="wood-desk">
        <div class="transit-tkt ${isBus ? 'bus-tkt' : ''}">
          <div class="notch-l"></div><div class="notch-r"></div>
          <div class="tr-top">
            <span class="tr-badge">${isBus ? '🚌 BUS' : '🚆 JR / 鉄道'}</span>
            <span class="tr-title">${esc(titleText)}</span>
            <span class="tr-no">No.${String(item.idx).padStart(3, '0')}</span>
          </div>
          <div class="tr-body">${formatBody(c.body)}</div>
          <div class="tr-foot">
            <div>${barcodeSvg(item.idx)}</div>
            <div class="tr-note">係員にご提示ください</div>
            ${qrSvg(item.idx)}
          </div>
        </div>
      </div>`;
  }

  // 3d. Work Schedule Clipboard (勤務スケジュール)
  if (/勤務|スケジュール/.test(titleText)) {
    return `
      <div class="wood-desk">
        <div class="clip-board">
          <div class="clip-metal"></div>
          <div class="clip-paper">
            <div class="clip-hd">${esc(titleText)}</div>
            <div class="clip-body">${formatBody(c.body)}</div>
          </div>
        </div>
      </div>`;
  }

  // 3e. Clean Japanese Paper Numbered Slip (利用券・整理券) on Warm Wood Desk
  return `
    <div class="wood-desk">
      <div class="paper-slip">
        <div class="ps-frame">
          <div class="ps-title">${esc(titleText)}</div>
          <div class="ps-body">${formatBody(c.body)}</div>
          <div class="ps-foot">
            <span>整理番号 #${String(item.idx).padStart(3, '0')}</span>
            <span>受付へご提示ください</span>
          </div>
        </div>
      </div>
    </div>`;
}

const CSS = `
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: "Noto Sans JP", "Hiragino Kaku Gothic ProN", "Yu Gothic", "Meiryo", sans-serif; background: transparent; }
  #stage { display: inline-block; }

  .line { margin-bottom: 4px; }
  .gap { height: 7px; }
  .jp-tbl { width: 100%; border-collapse: collapse; margin: 6px 0 8px; font-size: 13px; background: #fff; }
  .jp-tbl th, .jp-tbl td { border: 1.5px solid #334155; padding: 5px 8px; text-align: left; }
  .jp-tbl th { background: #f1f5f9; font-weight: 800; color: #0f172a; white-space: nowrap; }

  .desk-pad { padding: 14px; background: linear-gradient(135deg, #e2e8f0, #cbd5e1); }
  .wood-desk { padding: 18px; background: linear-gradient(135deg, #e8d8c3 0%, #dcc7ab 100%); }

  .phone-shell { width: 410px; background: #ffffff; border: 4px solid #1e293b; border-radius: 22px; overflow: hidden; box-shadow: 0 10px 24px rgba(15,23,42,.22); }
  .sb { display: flex; justify-content: space-between; align-items: center; padding: 6px 16px 3px; font-size: 11px; font-weight: 700; }
  .sb-icons { display: flex; align-items: center; gap: 6px; }

  /* GMAIL */
  .gmail-top { display: flex; justify-content: space-between; align-items: center; padding: 6px 14px 8px; border-bottom: 1px solid #e2e8f0; color: #475569; font-size: 15px; }
  .g-ic { font-size: 22px; font-weight: 700; line-height: 1; }
  .g-acts { display: flex; gap: 14px; font-size: 14px; }
  .gmail-subj-row { padding: 12px 16px 8px; display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; }
  .gmail-subj { font-size: 16.5px; font-weight: 800; color: #0f172a; line-height: 1.4; }
  .inbox-tag { background: #e2e8f0; color: #334155; font-size: 10.5px; font-weight: 700; padding: 2px 7px; border-radius: 4px; flex-shrink: 0; margin-top: 2px; }
  .gmail-meta { display: flex; align-items: center; gap: 10px; padding: 4px 16px 10px; border-bottom: 1px solid #f1f5f9; }
  .g-av { width: 34px; height: 34px; border-radius: 50%; color: #fff; font-weight: 800; font-size: 15px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
  .g-from-col { flex: 1; min-width: 0; }
  .g-from-line { font-size: 13.5px; color: #0f172a; }
  .g-time { font-size: 11px; color: #64748b; font-weight: 400; margin-left: 4px; }
  .g-to-line { font-size: 11.5px; color: #64748b; }
  .g-reply { color: #64748b; font-size: 15px; }
  .gmail-body { padding: 12px 16px; font-size: 13.5px; line-height: 1.65; color: #1e293b; }
  .gmail-foot-btns { display: flex; gap: 10px; padding: 8px 16px 14px; }
  .g-btn { flex: 1; text-align: center; border: 1.5px solid #cbd5e1; border-radius: 99px; padding: 6px 0; font-size: 12px; font-weight: 700; color: #475569; }

  /* LINE CHAT */
  .line-shell { background: #243149; }
  .line-bar { display: flex; align-items: center; justify-content: space-between; padding: 6px 14px 10px; color: #fff; background: #243149; }
  .l-back { font-size: 22px; line-height: 1; }
  .l-name { font-size: 14.5px; font-weight: 700; flex: 1; margin-left: 10px; }
  .l-right { font-size: 13px; opacity: .9; }
  .line-bg { background: #7494c0; padding: 10px 12px 18px; min-height: 180px; }
  .line-date { text-align: center; margin-bottom: 12px; }
  .line-date span { background: rgba(15,23,42,.28); color: #fff; font-size: 11px; padding: 2px 10px; border-radius: 99px; }
  .line-row { display: flex; align-items: flex-end; gap: 8px; }
  .line-av { width: 34px; height: 34px; border-radius: 50%; background: #f8fafc; color: #1e293b; font-weight: 800; font-size: 14px; display: flex; align-items: center; justify-content: center; align-self: flex-start; flex-shrink: 0; border: 1.5px solid rgba(255,255,255,.7); }
  .line-bbl-col { flex: 1; }
  .line-bbl { background: #ffffff; color: #0f172a; padding: 10px 13px; border-radius: 14px; border-top-left-radius: 3px; font-size: 13.5px; line-height: 1.6; box-shadow: 0 1px 2px rgba(0,0,0,.1); }
  .line-time { font-size: 10.5px; color: #e2e8f0; white-space: nowrap; }
  .line-input { background: #ffffff; padding: 8px 12px; display: flex; align-items: center; gap: 9px; font-size: 14px; color: #475569; border-top: 1px solid #e2e8f0; }
  .l-pill { flex: 1; background: #f1f5f9; border-radius: 99px; padding: 5px 12px; font-size: 11.5px; color: #94a3b8; }

  /* FLEA & X POST */
  .flea-bar { background: #ef4444; color: #fff; padding: 8px 14px; display: flex; justify-content: space-between; align-items: center; font-size: 14px; }
  .flea-hero { background: #f8fafc; padding: 14px; text-align: center; position: relative; border-bottom: 1px solid #e2e8f0; }
  .flea-tag { position: absolute; top: 8px; left: 10px; background: #ef4444; color: #fff; font-size: 10.5px; font-weight: 800; padding: 2px 7px; border-radius: 4px; }
  .flea-img { width: 88px; height: 88px; object-fit: contain; }
  .flea-icon { font-size: 46px; }
  .flea-body { padding: 12px 15px 16px; }
  .flea-title { font-size: 15.5px; font-weight: 800; color: #0f172a; margin-bottom: 4px; }
  .flea-meta { font-size: 11.5px; color: #dc2626; font-weight: 700; margin-bottom: 8px; }
  .flea-desc { font-size: 13.5px; line-height: 1.6; color: #1e293b; }

  .x-bar { padding: 8px 14px; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0; font-size: 14px; }
  .x-card { padding: 13px 15px 14px; }
  .x-head { display: flex; align-items: center; gap: 10px; margin-bottom: 9px; }
  .x-av { width: 38px; height: 38px; border-radius: 50%; background: #0284c7; color: #fff; font-weight: 800; display: flex; align-items: center; justify-content: center; }
  .x-name { font-size: 14.5px; font-weight: 800; color: #0f172a; }
  .x-ver { display: inline-block; background: #0ea5e9; color: #fff; font-size: 10px; width: 15px; height: 15px; line-height: 15px; text-align: center; border-radius: 50%; }
  .x-handle { font-size: 11.5px; color: #64748b; }
  .x-text { font-size: 14px; line-height: 1.65; color: #0f172a; margin-bottom: 12px; }
  .x-foot { display: flex; justify-content: space-between; padding-top: 8px; border-top: 1px solid #f1f5f9; font-size: 12px; color: #64748b; }

  /* DELIVERY SLIP */
  .deliv-slip { width: 455px; background: #ffffff; border: 2.5px solid #dc2626; border-radius: 6px; overflow: hidden; box-shadow: 0 8px 20px rgba(0,0,0,.18); }
  .deliv-hd { background: #dc2626; color: #fff; padding: 9px 14px; display: flex; justify-content: space-between; align-items: center; font-weight: 800; font-size: 15px; }
  .deliv-no { background: rgba(0,0,0,.22); font-size: 11.5px; padding: 2px 7px; border-radius: 4px; }
  .deliv-body { padding: 12px 14px; font-size: 13.5px; line-height: 1.6; color: #0f172a; }
  .deliv-foot { padding: 8px 14px 10px; border-top: 1.5px dashed #fca5a5; background: #fef2f2; display: flex; justify-content: space-between; align-items: center; }
  .deliv-sub { font-size: 10.5px; color: #7f1d1d; margin-top: 2px; font-weight: 700; }

  /* MEDICINE BAG */
  .med-bag { width: 445px; background: #ffffff; border: 2px solid #059669; border-radius: 8px; overflow: hidden; box-shadow: 0 8px 20px rgba(0,0,0,.16); }
  .med-hd { background: #ecfdf5; border-bottom: 2px solid #10b981; padding: 11px 14px; display: flex; align-items: center; gap: 10px; }
  .med-cross { width: 32px; height: 32px; border-radius: 8px; background: #059669; color: #fff; font-size: 20px; font-weight: 900; display: flex; align-items: center; justify-content: center; }
  .med-sub { font-size: 11px; color: #047857; font-weight: 700; }
  .med-title { font-size: 16.5px; font-weight: 900; color: #064e3b; }
  .med-body { padding: 12px 15px; font-size: 13.5px; line-height: 1.65; color: #0f172a; }
  .med-foot { background: #f0fdf4; border-top: 1px solid #a7f3d0; padding: 7px 14px; font-size: 11.5px; font-weight: 700; color: #047857; }

  /* TRANSIT TICKET */
  .transit-tkt { width: 465px; background: linear-gradient(135deg, #d9f99d 0%, #ecfccb 55%, #d1fae5 100%); border: 2px solid #0f766e; border-radius: 8px; padding: 13px 16px; position: relative; box-shadow: 0 8px 20px rgba(0,0,0,.18); }
  .transit-tkt.bus-tkt { background: linear-gradient(135deg, #e0f2fe 0%, #f0f9ff 100%); border-color: #0369a1; }
  .notch-l, .notch-r { position: absolute; top: 50%; width: 14px; height: 22px; background: #e0cfb8; border: 2px solid #0f766e; border-radius: 99px; transform: translateY(-50%); }
  .bus-tkt .notch-l, .bus-tkt .notch-r { border-color: #0369a1; }
  .notch-l { left: -9px; } .notch-r { right: -9px; }
  .tr-top { display: flex; align-items: center; gap: 8px; border-bottom: 2px solid rgba(15,118,110,.35); padding-bottom: 7px; margin-bottom: 9px; }
  .tr-badge { background: #0f766e; color: #fff; font-size: 11px; font-weight: 800; padding: 2px 7px; border-radius: 4px; }
  .bus-tkt .tr-badge { background: #0369a1; }
  .tr-title { font-size: 15.5px; font-weight: 900; color: #0f172a; flex: 1; }
  .tr-no { font-size: 11px; font-weight: 700; color: #334155; }
  .tr-body { background: rgba(255,255,255,.82); border: 1px solid rgba(15,23,42,.15); border-radius: 6px; padding: 9px 11px; font-size: 13.5px; line-height: 1.6; color: #0f172a; }
  .tr-foot { display: flex; justify-content: space-between; align-items: center; margin-top: 9px; padding-top: 7px; border-top: 1.5px dashed rgba(15,23,42,.25); }
  .tr-note { font-size: 11.5px; font-weight: 700; color: #0f172a; }

  /* CLIPBOARD SCHEDULE */
  .clip-board { width: 465px; background: #1e3a5f; border-radius: 10px; padding: 20px 14px 14px; position: relative; box-shadow: 0 8px 20px rgba(0,0,0,.22); }
  .clip-metal { width: 110px; height: 18px; background: linear-gradient(180deg, #e2e8f0, #94a3b8); border: 1.5px solid #475569; border-radius: 5px; position: absolute; top: 5px; left: 50%; transform: translateX(-50%); }
  .clip-paper { background: #ffffff; border-radius: 3px; padding: 14px; box-shadow: 0 2px 6px rgba(0,0,0,.2); }
  .clip-hd { font-size: 16px; font-weight: 900; color: #0f172a; border-bottom: 2px solid #0f172a; padding-bottom: 6px; margin-bottom: 8px; text-align: center; }
  .clip-body { font-size: 13px; line-height: 1.6; color: #0f172a; }

  /* PAPER NUMBERED SLIP */
  .paper-slip { width: 430px; background: #fdfdfc; padding: 12px; box-shadow: 0 8px 20px rgba(0,0,0,.18); border: 1px solid #e2e8f0; }
  .ps-frame { border: 2px solid #1e293b; padding: 12px 14px; }
  .ps-title { font-size: 17px; font-weight: 900; color: #0f172a; text-align: center; border-bottom: 2px solid #1e293b; padding-bottom: 7px; margin-bottom: 9px; }
  .ps-body { font-size: 13.8px; line-height: 1.65; color: #0f172a; }
  .ps-foot { display: flex; justify-content: space-between; margin-top: 10px; padding-top: 7px; border-top: 1.5px dashed #64748b; font-size: 11.5px; font-weight: 700; color: #334155; }
`;

(async () => {
  const byImg = new Map();
  for (const fn of fs.readdirSync(DATA_DIR).filter(f => /^m\d+\.json$/.test(f)).sort()) {
    const d = JSON.parse(fs.readFileSync(path.join(DATA_DIR, fn), 'utf8'));
    for (const q of d.sections[3].questions) {
      const img = q.cardImg || '';
      const c = q.card;
      if (!img || !c || byImg.has(img)) continue;
      if (GEMINI_PROTECTED.has(img)) continue;
      const t = c.type || 'notice';
      if (t === 'email' || t === 'sns' || t === 'ticket') {
        const idx = parseInt((img.match(/r(\d+)\.png/) || [0, 0])[1], 10);
        byImg.set(img, { idx, img, card: c });
      }
    }
  }

  const targets = Array.from(byImg.values());
  console.log(`Protected Gemini cards: ${GEMINI_PROTECTED.size}`);
  console.log(`Upgrading ${targets.length} non-Gemini email/sns/ticket cards...`);

  const browser = await puppeteer.launch({
    executablePath: '/data/data/com.termux/files/usr/bin/chromium-browser',
    headless: 'new',
    args: ['--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage']
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 540, height: 960, deviceScaleFactor: 2 });

  let count = 0;
  for (const item of targets) {
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body><div id="stage">${renderTargetHtml(item)}</div></body></html>`;
    await page.setContent(html, { waitUntil: 'domcontentloaded' });
    const el = await page.$('#stage');
    await el.screenshot({ path: path.join(ROOT, item.img) });
    count++;
    if (count % 15 === 0 || count === targets.length) console.log(`Rendered ${count}/${targets.length}`);
  }

  await browser.close();
  console.log('Done upgrading all', count, 'cards!');
})();
