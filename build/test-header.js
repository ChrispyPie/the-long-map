// Header v5: banner bg, 'THE LONG MAP' + active book title (no Book I/II line), centred SVG gear. v4: big centered 'The Long Map', 'Book I/II' below, full-width title line, bare icons, no About, '?' map key. (was v3: settings gear (text size inside), eyebrow "The Long Map - Book I/II", one-line title, "Chapter N - title", year in the corner
// Usage: node build/test-header.js [url] [shotDir]
const { chromium } = require('playwright');
const base = (process.argv[2] || 'http://127.0.0.1:8941/').replace(/\/?$/, '/');
const D = process.argv[3] || '';
(async () => {
  const notes = [], errs = []; const ok = (n, c) => notes.push((c ? 'PASS ' : 'FAIL ') + n);
  const b = await chromium.launch();
  for (const [name, vp, mobile] of [['360', {width:360, height:780}, 1], ['390', {width:390, height:844}, 1], ['desktop', {width:1280, height:800}, 0]]) {
    const ctx = await b.newContext({ viewport: vp, hasTouch: !!mobile, isMobile: !!mobile, deviceScaleFactor: mobile ? 2 : 1 });
    await ctx.addInitScript(() => { localStorage.setItem('tlm.notice', '1'); localStorage.setItem('tlm.intro', '1'); });
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(name + ': ' + e.message));
    const tap = s => mobile ? p.tap(s) : p.click(s);
    for (const [bk, q, eb, tt, chRe] of [['b1', '?ch=1', 'THE LONG MAP', 'Story of the Jews', /^Chapter 1 - \S/], ['b2', '?book=persians&ch=1', 'THE LONG MAP', 'Story of the Persians', /^Chapter 1 - Elam, the Iranian Plateau, and the Indo-Iranian Migration$/]]) {
      const n = name + ' ' + bk;
      await p.goto(base + q, {waitUntil: 'networkidle'}); await p.waitForTimeout(2500);
      if (await p.evaluate(() => { const i = document.getElementById('intro'); return i && !i.hidden; })) { await tap('#begin'); await p.waitForTimeout(3000); }
      const h = await p.evaluate(() => {
        const r = s => { const e = document.querySelector(s); const q = e.getBoundingClientRect(); return {l:q.left, t:q.top, r:q.right, b:q.bottom, h:q.height, w:q.width}; };
        const lh = s => parseFloat(getComputedStyle(document.querySelector(s)).lineHeight) || parseFloat(getComputedStyle(document.querySelector(s)).fontSize) * 1.25;
        const bk = r('#bookbtn'), pill = r('#bookpill'), st = r('#stitle'), gear = r('#setbtn'), yr = r('#pill'), ch = r('#chapter'), hd = r('header'), vpq = r('#vp');
        const ov = (a, c) => !(a.r <= c.l || c.r <= a.l || a.b <= c.t || c.b <= a.t);
        return { eb: document.getElementById('bookpill').innerText.replace(/\s*▾\s*$/, '').replace(/\s+/g, ' ').trim(), title: document.getElementById('stitle').textContent,
          ch: document.getElementById('chapter').textContent, year: document.getElementById('pill').textContent,
          ebOneLine: (() => { const fs = x => parseFloat(getComputedStyle(document.querySelector(x)).fontSize); const nm = r('#bookpill .sname'), bk = r('#sbook'), mid = innerWidth / 2; return fs('#bookpill .sname') > fs('#stitle') && Math.abs((nm.l + nm.r) / 2 - mid) < 6 && Math.abs((st.l + st.r) / 2 - mid) < 6 && getComputedStyle(document.querySelector('#bookpill .sbrow')).display === 'none' && st.t > nm.b - 2 && /header-banner\.webp/.test(getComputedStyle(document.querySelector('header > .brand'), '::before').backgroundImage) && !/header-banner/.test(getComputedStyle(document.querySelector('header')).backgroundImage) && (() => { const c = document.querySelector('#setbtn svg circle'); return c && c.getAttribute('cx') === '12' && c.getAttribute('cy') === '12' && document.querySelector('#setbtn svg').getAttribute('fill') === 'none'; })() && st.l >= 0 && st.r <= innerWidth && !document.getElementById('about') && getComputedStyle(document.getElementById('setbtn')).borderTopWidth === '0px' && getComputedStyle(document.getElementById('bookbtn')).borderTopWidth === '0px' && getComputedStyle(document.querySelector('#chapter b')).fontWeight === '700' && document.querySelector('#chapter b').textContent === 'Chapter 1' && getComputedStyle(document.getElementById('chapter')).fontStyle === 'italic'; })(), titleOneLine: st.h < lh('#stitle') * 1.5, titleFull: document.getElementById('stitle').scrollWidth <= document.getElementById('stitle').clientWidth + 1,
          closed: document.getElementById('setpop').hidden, noTsInHeader: !document.querySelector('header > .ts'),
          split: (() => { const br = r('header > .brand'), cs = getComputedStyle(document.querySelector('header > .brand')), hs = getComputedStyle(document.querySelector('header'));
            const inBr = q => q.t < br.b - 1 && q.b > br.t + 1; const mid = x => (x.t + x.b) / 2;
            return { bannerOnBrand: /header-banner/.test(getComputedStyle(document.querySelector('header > .brand'), '::before').backgroundImage), headerNoBanner: !/header-banner/.test(hs.backgroundImage), brandFull: br.w >= innerWidth - 2 || br.w >= Math.min(innerWidth, 1500) - 2,
              iconsOut: !inBr(bk) && !inBr(gear) && !inBr(yr) && !inBr(ch), row: bk.l < innerWidth * .2 && gear.r > innerWidth * .8 && Math.abs((yr.l + yr.r) / 2 - innerWidth / 2) < 8 && Math.abs(mid(bk) - mid(yr)) < 8 && Math.abs(mid(gear) - mid(yr)) < 8,
              chBelow: ch.t >= Math.max(bk.b, gear.b, yr.b) - 1 && ch.w >= innerWidth - (innerWidth > 900 ? 60 : 40), chLines: Math.round(ch.h / lh('#chapter')), border: parseFloat(cs.borderBottomWidth) > 0 }; })(),
          noOverlap: !ov(yr, ch) && !ov(gear, st) && !ov(pill, gear) && !ov(bk, yr) && !ov(gear, yr) && !ov(bk, pill) && !ov(bk, st),
          hdrH: Math.round(hd.h), mapTop: Math.round(vpq.t), sw: document.documentElement.scrollWidth <= innerWidth };
      });
      ok(n + ' eyebrow "' + h.eb + '"', h.eb === eb);
      ok(n + ' title "' + h.title + '"', h.title === tt);
      ok(n + ' chapter line "' + h.ch + '"', chRe.test(h.ch));
      ok(n + ' hierarchy: The Long Map largest & centred, banner bg, no Book line, title centred line 2, centred gear, no circles, no About, bold Chapter N', h.ebOneLine && h.titleOneLine && h.titleFull);
      ok(n + ' banner only on header (2 lines, no icons inside), gold hairline ' + JSON.stringify(h.split), h.split.bannerOnBrand && h.split.headerNoBanner && h.split.brandFull && h.split.iconsOut && h.split.border);
      ok(n + ' brown strip: Book left, date centre, Gear right; settings closed', h.split.row && h.closed && h.noTsInHeader);
      ok(n + ' full-width chapter title below (' + h.split.chLines + ' lines), nothing overlaps', h.split.chBelow && h.split.chLines <= 2 && h.noOverlap);
      ok(n + ' compact header (' + h.hdrH + 'px, map at ' + h.mapTop + 'px), no sideways scroll', (mobile ? h.hdrH <= 200 : h.hdrH <= 190) && h.sw);
      if (bk === 'b2' && name === '360' && D) await p.screenshot({path: D + '/mobile_map_header_book2.png'});
      if (mobile) {
        const k0 = await p.evaluate(() => { const b = document.getElementById('legbtn'), q = b.getBoundingClientRect(); return {txt: b.innerText.trim(), w: q.width, open: document.getElementById('legend').classList.contains('open')}; });
        await tap('#legbtn'); await p.waitForTimeout(200);
        const k1 = await p.evaluate(() => ({open: document.getElementById('legend').classList.contains('open'), body: getComputedStyle(document.getElementById('legbody')).display !== 'none', items: [...document.querySelectorAll('#legbody > div')].map(d => d.textContent.trim()), note: (document.querySelector('#legbody .lnote') || {}).textContent || '', fits: (() => { const q = document.getElementById('legbody').getBoundingClientRect(); return q.left >= 0 && q.right <= innerWidth + .5; })()}));
        await tap('#legbtn'); await p.waitForTimeout(150);
        ok(n + ' "?" map key button opens the legend ' + JSON.stringify([k0, k1]), k0.txt === '?' && k0.w <= 40 && !k0.open && k1.open && k1.body);
        ok(n + ' map key lists 3 zones + 4 map symbols + coastline note, no source labels ' + JSON.stringify(k1.items), k1.items.join('|') === 'Core, well documented|Extent uncertain|A people, no border|Capital / city|Unexplored place, tap to read|Route, march or migration|⚔Battle or siege' && k1.note === 'Modern coastlines shown for orientation.' && k1.fits && !/Attested|Disputed|Tradition|Imagine/.test(k1.items.join() + k1.note));
        if (bk === 'b2' && name === '390' && D) { await tap('#legbtn'); await p.waitForTimeout(200); await p.screenshot({path: D + '/mobile390_legend_open.png'}); await tap('#legbtn'); await p.waitForTimeout(150); await p.screenshot({path: D + '/mobile390_book2.png'}); }
      }
      // settings: open with gear, change size, persists, close via X, outside click, Escape
      await tap('#setbtn'); await p.waitForTimeout(250);
      const o = await p.evaluate(() => { const s = document.getElementById('setpop'), q = s.getBoundingClientRect(); return {open: !s.hidden && q.width > 0, inScreen: q.left >= 0 && q.right <= innerWidth + .5, btns: [...s.querySelectorAll('.ts button[data-ts]')].map(x => x.textContent).join(' '), exp: document.getElementById('setbtn').getAttribute('aria-expanded')}; });
      ok(n + ' gear opens Settings with A− A A+ A++ ' + JSON.stringify(o), o.open && o.inScreen && o.btns === 'A− A A+ A++' && o.exp === 'true');
      if (bk === 'b2' && name === '360' && D) await p.screenshot({path: D + '/mobile_settings_open.png'});
      if (bk === 'b1') {
        for (const v of ['s', 'l', 'xl', 'm']) {
          await tap('#setpop .ts button[data-ts="' + v + '"]'); await p.waitForTimeout(150);
          ok(n + ' size ' + v + ' applied & saved', await p.evaluate(v => (document.documentElement.getAttribute('data-ts') || 'm') === v && localStorage.getItem('tlm.textsize') === v && document.querySelector('#setpop .ts button[aria-pressed="true"]').dataset.ts === v && !document.getElementById('setpop').hidden, v));
        }
        await tap('#setpop .ts button[data-ts="l"]'); await p.reload({waitUntil: 'networkidle'}); await p.waitForTimeout(1500);
        ok(n + ' size remembered after reload', await p.evaluate(() => document.documentElement.getAttribute('data-ts') === 'l'));
        await tap('#setbtn'); await p.waitForTimeout(150); await tap('#setpop .ts button[data-ts="m"]'); await p.waitForTimeout(150);
      }
      await tap('#setclose'); await p.waitForTimeout(150);
      ok(n + ' close button hides Settings', await p.evaluate(() => document.getElementById('setpop').hidden && document.getElementById('setbtn').getAttribute('aria-expanded') === 'false'));
      await tap('#setbtn'); await p.waitForTimeout(150); await p.keyboard.press('Escape'); await p.waitForTimeout(150);
      ok(n + ' Escape hides Settings', await p.evaluate(() => document.getElementById('setpop').hidden));
      await tap('#setbtn'); await p.waitForTimeout(150); await (mobile ? p.tap('#vp', {position: {x: 12, y: 200}}) : p.click('#vp', {position: {x: 12, y: 200}})); await p.waitForTimeout(150);
      ok(n + ' outside tap hides Settings', await p.evaluate(() => document.getElementById('setpop').hidden));
    }
    // v7: IM Fell English SC metallic gold, bright banner, banner tap opens artwork lightbox (NOT the Book Index); closes via x / Escape / backdrop
    {
      const n = name + ' banner';
      await p.goto(base + '?book=persians&ch=1', {waitUntil: 'networkidle'}); await p.waitForTimeout(1500);
      await p.evaluate(() => { const d = document.getElementById('deep'); if (d) d.hidden = true; });
      const st = await p.evaluate(async () => { await document.fonts.ready; const g = s => getComputedStyle(document.querySelector(s)); const bf = getComputedStyle(document.querySelector('header.hdr > .brand'), '::before');
        return {f1: g('#bookpill .sname').fontFamily, f2: g('#stitle').fontFamily, loaded: document.fonts.check('20px "IM Fell English SC"'), grad: g('#stitle').backgroundImage, fill: g('#stitle').webkitTextFillColor, sh: g('#bookpill .sname').filter, bfilt: bf.filter, bimg: bf.backgroundImage}; });
      ok(n + ' IM Fell English SC on THE LONG MAP + book title ' + JSON.stringify([st.f1, st.f2, st.loaded]), /IM Fell English SC/.test(st.f1) && /IM Fell English SC/.test(st.f2) && st.loaded);
      ok(n + ' 5-stop metallic gold + transparent fill + drop-shadow', /255, 243, 184.*245, 207, 100.*217, 157, 43.*255, 235, 153.*158, 107, 20/.test(st.grad) && st.fill === 'rgba(0, 0, 0, 0)' && /drop-shadow/.test(st.sh));
      ok(n + ' bright banner brightness(1.35) contrast(1.1) ' + st.bfilt, /brightness\(1\.35\)/.test(st.bfilt) && /contrast\(1\.1\)/.test(st.bfilt) && /header-banner\.webp/.test(st.bimg));
      for (const how of ['x', 'Escape', 'backdrop']) {
        await tap(how === 'backdrop' ? '#stitle' : '#bookpill'); await p.waitForTimeout(400);
        const o = await p.evaluate(() => { const i = document.getElementById('banlbimg').getBoundingClientRect(); return {lb: !document.getElementById('banlb').hidden, book: document.body.classList.contains('bookopen') || !document.getElementById('bkwrap').hidden, focus: document.activeElement && document.activeElement.id, w: i.width, h: i.height, sx: document.documentElement.scrollWidth > innerWidth, done: document.getElementById('banlbimg').complete && document.getElementById('banlbimg').naturalWidth}; });
        ok(n + ' tap opens banner lightbox, not Book Index (' + how + ') ' + JSON.stringify(o), o.lb && !o.book && o.focus === 'banlbx' && o.done >= 1500 && Math.abs(o.w / o.h - 3) < .05 && !o.sx);
        if (how === 'x' && name === '390' && D) await p.screenshot({path: D + '/banner-lightbox-mobile.png'});
        if (how === 'x') await tap('#banlbx'); else if (how === 'Escape') await p.keyboard.press('Escape'); else await (mobile ? p.tap('#banlb', {position: {x: 20, y: vp.height - 20}}) : p.click('#banlb', {position: {x: 20, y: vp.height - 20}}));
        await p.waitForTimeout(250);
        ok(n + ' lightbox closes via ' + how, await p.evaluate(() => document.getElementById('banlb').hidden && document.getElementById('bkwrap').hidden !== false));
      }
      if (name === '390' && D) await p.screenshot({path: D + '/im-fell-header-mobile.png', clip: {x: 0, y: 0, width: 390, height: 260}});
    }
    // compact Index launches: current chapter expanded -> Play reveals Short / Long, each starts the chapter; Explore map opens the map
    for (const w of ['quick', 'full', 'explore']) {
      const n = name + ' index ' + w;
      await p.goto(base + '?book=persians&ch=1', {waitUntil: 'networkidle'}); await p.waitForTimeout(1500);
      await p.evaluate(() => { const d = document.getElementById('deep'); if (d) d.hidden = true; });
      await tap('#bookbtn'); await p.waitForSelector('#bkpage li.cxch.open', {timeout: 6000}); await p.waitForTimeout(1300);
      { const ix = await p.evaluate(() => ({page: document.getElementById('bkbook').dataset.page, ribbon: !!document.getElementById('bkribbon'), nav: getComputedStyle(document.querySelector('.bknav')).display, open: [...document.querySelectorAll('#bkpage li.cxch.open .cxrow')].map(r => r.dataset.key), oldPage: /Resume at|page \d+ of/.test(document.getElementById('bkpage').innerText)}));
        ok(n + ' ' + '#bookbtn opens the single-page Index with Ch 1 expanded, no INDEX ribbon ' + JSON.stringify(ix), ix.page === '0' && !ix.ribbon && ix.nav === 'none' && ix.open.join() === 'persians:1' && !ix.oldPage);
        if (w === 'full' && name === '390' && D) await p.screenshot({path: D + '/mobile390_single_index_bookbtn.png'}); }
      if (w !== 'explore') {
        await tap('#bkpage li.cxch.open [data-act="cplay"]'); await p.waitForTimeout(250);
        if (w === 'quick' && name === '390' && D) await p.screenshot({path: D + '/mobile390_compact_index.png'});
      }
      await tap('#bkpage li.cxch.open [data-w="' + w + '"]'); await p.waitForTimeout(2500);
      const s = await p.evaluate(() => ({closed: document.getElementById('bkwrap').hidden || !document.body.classList.contains('bookopen'), playing: document.body.classList.contains('playing'), quick: document.body.classList.contains('reel-quick'), cur: __app.cur, book: __app.bookId}));
      ok(n + ' closes the Index and ' + (w === 'explore' ? 'opens the map' : 'starts playing') + ' ' + JSON.stringify(s), s.closed && s.book === 'persians' && (w === 'explore' ? !s.playing : s.playing && s.quick === (w === 'quick')));
    }
    await ctx.close();
  }
  await b.close();
  notes.forEach(x => console.log(x)); const f = notes.filter(x => x.startsWith('FAIL')).length;
  console.log((f ? f + ' FAIL' : 'ALL PASS') + ' (' + notes.length + ' checks), page errors: ' + errs.length); errs.forEach(e => console.log('  ' + e));
  process.exit(f || errs.length ? 1 : 0);
})();
