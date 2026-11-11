// hero-scan.js – Browser snippet used by tools/theme-audit.mjs: lowest text contrast inside the setup-home hero.
(() => {
  // lowest text-to-background contrast inside the setup-home hero (ring labels excluded: they sit on a conic ring)
  const parse = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const n = m[1].split(/[ ,\/]+/).filter(Boolean).map(Number); return { r: n[0], g: n[1], b: n[2], a: n.length > 3 ? n[3] : 1 }; };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const bgOf = e => {
    for (let n = e; n; n = n.parentElement) {
      const cs = getComputedStyle(n), img = cs.backgroundImage;
      if (img !== 'none') { const all = [...img.matchAll(/rgba?\([^)]+\)/g)].map(m => parse(m[0])).filter(c => c && c.a > 0.5); if (all.length) { const k = all.length; return { r: all.reduce((s, c) => s + c.r, 0) / k, g: all.reduce((s, c) => s + c.g, 0) / k, b: all.reduce((s, c) => s + c.b, 0) / k }; } }
      const c = parse(cs.backgroundColor); if (c && c.a > 0.6) return c;
    }
    return { r: 255, g: 255, b: 255 };
  };
  const hero = document.querySelector('.sh__hero'); if (!hero) return { none: true };
  const out = [];
  const w = document.createTreeWalker(hero, NodeFilter.SHOW_TEXT); let t;
  while ((t = w.nextNode())) {
    const txt = t.nodeValue.trim(); if (txt.length < 1) continue;
    const e = t.parentElement; if (e.closest('.sh__ring')) continue;
    const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden' || cs.webkitTextFillColor === 'rgba(0, 0, 0, 0)') continue;
    const fg = parse(cs.color); if (!fg) continue;
    const q = ratio(fg, bgOf(e));
    out.push([q, e.className || e.tagName.toLowerCase(), txt.slice(0, 18)]);
  }
  out.sort((a, b) => a[0] - b[0]);
  return { low: out.slice(0, 3).map(x => x[0].toFixed(2) + ' ' + x[1] + ' "' + x[2] + '"'), min: out[0] ? out[0][0] : 99 };
})()
