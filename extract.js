// Liest eine Halverton-Sicherung und rechnet alle Spielerwerte mit den echten Spielfunktionen aus.
const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
(async () => {
  const src = process.argv[2], out = process.argv[3];
  const txt = fs.readFileSync(src, 'utf8'); const raw = JSON.parse(txt.slice(txt.indexOf('RAW:') + 4));
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file:///home/claude/work/live.html'); await p.waitForTimeout(600);
  await p.evaluate(raw => { localStorage.clear(); for (const k in raw) if (k.startsWith('hal-')) localStorage.setItem(k, typeof raw[k] === 'string' ? raw[k] : JSON.stringify(raw[k])); }, raw);
  await p.reload(); await p.waitForTimeout(800); await p.click('#pickCombo'); await p.waitForTimeout(2500);
  const data = await p.evaluate(() => {
    const J = k => { try { return JSON.parse(localStorage.getItem(k) || 'null'); } catch (e) { return null; } };
    const C = SEASON.career || {}, names = new Set([...Object.keys(C.mins || {}), ...Object.keys(SEASON.mins || {})]);
    const hats = J('hal-hats') || {}, B = J('hal-badges') || {}, days = J('hal-days') || {}, nums = J('hal-nums') || {};
    const mem = (J('hal-members') || []).map(x => ({ k: nk(x.n), no: x.no, d: x.d }));
    const legends = J('hal-legends') || [];
    const ptsFor = o => { let lo = 0, hi = 200000; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (ratingOf(m) >= o) hi = m; else lo = m; } return hi; };
    const streak = ds => { const a = [...new Set(ds || [])].sort(); let best = 0, cur = 0, prev = null; a.forEach(d => { const t = Date.parse(d); cur = prev != null && t - prev <= 86400000 * 1.5 ? cur + 1 : 1; best = Math.max(best, cur); prev = t; }); return best; };
    const P = [];
    names.forEach(n => {
      if (!n || n === '???') return; const st = pStats(n), k = nk(n); if (st.ap < 1 && st.mn < 1) return;
      const nx = st.ovr0 < 99 ? ptsFor(st.ovr0 + 1) : null, cur = ptsFor(st.ovr0);
      const m = mem.find(x => x.k === k), bd = B[k] || {};
      P.push({ n, k, ex: ((SEASON.mins || {})[n] || 0) * 1000 + ((C.mins || {})[n] || 0), ovr: st.ovr0, tier: TIERS[tierOf(st.ovr0)][1], pts: Math.round(st.pts), next: nx, cur,
        gl: st.gl, as: st.as, sv: st.sv, ap: st.ap, mn: st.mn, wn: st.wn, tk: st.tk, csd: st.csd || 0, blk: cget('blk', n) || 0,
        s: { gl: sget(SEASON.scorers, n), as: sget(SEASON.assists, n), sv: sget(SEASON.saves, n), ap: sget(SEASON.apps, n), mn: Math.floor(sget(SEASON.mins, n)) },
        num: nums[k] || null, hats: hats[k] || 0, cup: bd.cup || 0, hero: bd.hero || 0, bench: bd.bench || 0, titles: bd.t || {},
        lives: (days[k] || []).length, last: (days[k] || []).slice(-1)[0] || null, streak: streak(days[k]),
        mem: m ? m.no : 0, mod: isMod(n), ms: msCount(st), conq: isConq(n),
        allr: st.gl >= 20 && st.as >= 10 && st.tk >= 80 && st.sv >= 40,
        boots: legends.filter(l => nk(l.n) === k).length });
    });
    const tb = (typeof tableRows === 'function') ? tableRows().map(r => ({ n: r.n, p: r.p, w: r.w, d: r.d, l: r.l, gf: r.gf, ga: r.ga, pts: r.pts })) : [];
    const res = (SEASON.results || []).filter(r => r[0] === 'Halverton Athletic' || r[2] === 'Halverton Athletic').slice(-10).reverse();
    return { at: new Date().toISOString(), tier: SEASON.tier, season: SEASON.season, md: SEASON.md, league: leagueName(), players: P, table: tb, results: res,
      legends, trophies: J('hal-trophies') || [], cuphist: J('hal-cuphist') || [], firsts: J('hal-firsts') || {}, shame: J('hal-shame') || [], mascot: J('hal-mascot') };
  });
  fs.writeFileSync(out, JSON.stringify(data)); console.log('Spieler', data.players.length, 'Tabelle', data.table.length, 'Ergebnisse', data.results.length, 'Saison', data.season, 'Tier', data.tier);
  await b.close();
})();
