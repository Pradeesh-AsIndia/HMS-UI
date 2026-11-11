// dark-scan.js – Browser snippet used by tools/theme-audit.mjs: lists the outermost dark blocks (hero cards, banners) of a page.
(() => {
  // outermost dark blocks (hero cards, banners) of the page, as "tag.class.class"
  const lumOf = s => {
    const m = s.match(/rgba?\([^)]+\)/g) || [], ls = [];
    for (const c of m) {
      const n = c.replace(/rgba?\(|\)/g, '').split(/[ ,\/]+/).map(Number), a = n.length > 3 ? n[3] : 1;
      if (a < 0.5) continue;
      ls.push((0.2126 * n[0] + 0.7152 * n[1] + 0.0722 * n[2]) / 255);
    }
    return ls.length ? ls.reduce((x, y) => x + y) / ls.length : 1;
  };
  const bgOf = e => { const cs = getComputedStyle(e); return cs.backgroundImage !== 'none' ? cs.backgroundImage + ' ' + cs.backgroundColor : cs.backgroundColor; };
  const dark = e => { const b = bgOf(e); return /rgb/.test(b) && lumOf(b) <= 0.32; };
  const inverted = e => { for (let n = e; n && n !== document.documentElement; n = n.parentElement) if (/invert/.test(getComputedStyle(n).filter)) return true; return false; };
  const out = [];
  for (const e of document.querySelectorAll('body *')) {
    if (e.closest('.sidebar,.hnroot,.zt-panel,.zt-handle,.zf,.hp,[popover],button,.pill,.badge,.avatar,svg,.topbar')) continue;
    const cs = getComputedStyle(e);
    if (cs.display === 'none' || cs.visibility === 'hidden') continue;
    const r = e.getBoundingClientRect();
    if (r.width < 150 || r.height < 36 || !dark(e) || inverted(e)) continue; // blocks already turned light by data-surf=light do not count
    let p = e.parentElement, nested = false;
    while (p && p !== document.body) { if (dark(p) && !p.closest('.sidebar')) { nested = true; break; } p = p.parentElement; }
    if (nested) continue;
    out.push(e.tagName.toLowerCase() + '.' + String(e.className).trim().split(/\s+/).slice(0, 3).join('.'));
  }
  return out;
})()
