// contrast-scan.js – Browser snippet used by tools/theme-audit.mjs: lists text whose colour is almost the same as the colour behind it.
(() => {
  // text that cannot be read: text colour almost equal to the colour behind it (ratio < 1.8). Returns "tag.class | text | ratio".
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const n = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return { r: n[0], g: n[1], b: n[2], a: n.length > 3 ? n[3] : 1 }; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const bgOf = e => {
    for (let n = e; n; n = n.parentElement) {
      const cs = getComputedStyle(n);
      const img = cs.backgroundImage;
      if (img !== 'none') { const all = [...img.matchAll(/rgba?\([^)]+\)/g)].map(m => parse(m[0])).filter(c => c && c.a > 0.5); if (all.length) { const k = all.length; return { r: all.reduce((s, c) => s + c.r, 0) / k, g: all.reduce((s, c) => s + c.g, 0) / k, b: all.reduce((s, c) => s + c.b, 0) / k, a: 1 }; } }
      const c = parse(cs.backgroundColor);
      if (c && c.a > 0.6) return c;
    }
    return { r: 255, g: 255, b: 255, a: 1 };
  };
  const out = [], seen = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let t;
  while ((t = walker.nextNode())) {
    const txt = t.nodeValue.trim(); if (txt.length < 2) continue;
    const e = t.parentElement; if (!e || e.closest('script,style,.sr-only,[hidden],.zt-panel,.zt-handle,.hnroot,.zf,.hp,option,select,[popover]')) continue;
    const cs = getComputedStyle(e);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0 || cs.webkitTextFillColor === 'rgba(0, 0, 0, 0)' || cs.color === 'rgba(0, 0, 0, 0)') continue;
    const r = e.getBoundingClientRect(); if (r.width < 6 || r.height < 6) continue;
    if (e.closest('.dt__table tbody tr:not(:first-child)')) continue;
    const fg = parse(cs.color); if (!fg) continue;
    const bg = bgOf(e);
    const q = ratio(fg, bg);
    if (q < 1.8) {
      const key = e.tagName.toLowerCase() + '.' + String(e.className).trim().split(/\s+/).slice(0, 3).join('.');
      if (seen.has(key)) continue; seen.add(key);
      out.push(key + ' | ' + txt.slice(0, 24) + ' | ' + q.toFixed(2));
    }
  }
  return out;
})()
