// Multi-book routing, Book Switcher, and Book Two Chapter 1 (550 BC — Cyrus the Great)
// Tests mobile (390x844) and desktop (1280x800): Book One backward compatibility, Book Two playback,
// zones, vignettes, sources popup, share links, and separate localStorage progress.
// Usage: node build/test-book-switch.js [url]
const { chromium } = require('playwright');
const base = (process.argv[2] || 'http://127.0.0.1:8941/').replace(/\/?$/, '/');
const D = process.argv[3] || '';

(async () => {
  const notes = [], errs = [];
  const ok = (n, c) => notes.push((c ? 'PASS ' : 'FAIL ') + n);
  const b = await chromium.launch();

  async function runViewport(name, viewport) {
    const ctx = await b.newContext({ viewport });
    await ctx.addInitScript(() => { localStorage.setItem('tlm.notice', '1'); localStorage.setItem('tlm.intro', '1'); });
    const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(name + ': ' + e.message));

    // 1. Default "/" loads Book One (jews, 28 chapters)
    await p.goto(base, { waitUntil: 'networkidle' });
    await p.evaluate(() => { localStorage.setItem('tlm.intro', '1'); document.getElementById('intro').hidden = true; });
    const b1 = await p.evaluate(() => ({
      bookId: __app.bookId,
      sbook: document.getElementById('sbook').textContent,
      stitle: document.getElementById('stitle').textContent,
      parts: __app.parts().length,
      ref: __app.reportNow ? true : false,
    }));
    ok(name + ' / loads Book One (jews, 28 chapters)', b1.bookId === 'jews' && b1.sbook === 'Book I' && b1.stitle === 'Story of the Jews' && b1.parts === 28);

    // 2. ?ch=1 without ?book= still loads Book One & keeps clean ?ch=1 share URL
    await p.goto(base + '?ch=1', { waitUntil: 'networkidle' });
    await p.evaluate(() => { document.getElementById('intro').hidden = true; });
    const ch1Ref = await p.evaluate(() => ({
      bookId: __app.bookId,
      cur: __app.cur,
      hasBookParam: /book=/.test(__app.reportNow() || '')
    }));
    ok(name + ' ?ch=1 stays Book One without book= in links', ch1Ref.bookId === 'jews' && !ch1Ref.hasBookParam);

    // 3. Unknown ?book=unknown falls back to Book One
    await p.goto(base + '?book=nonexistent', { waitUntil: 'networkidle' });
    await p.evaluate(() => { const i = document.getElementById('intro'); if (i) i.hidden = true; });
    const fb = await p.evaluate(() => __app.bookId);
    ok(name + ' unknown ?book falls back to jews', fb === 'jews');

    // 4. Open the compact Index via Book icon (#bookbtn): Intro / About + both books collapsed except the current one
    await p.click('#bookbtn');
    await p.waitForSelector('#bkpage .cxbook[data-book="persians"] .cxhead', { timeout: 6000 });
    await p.waitForTimeout(1200);
    const ix = await p.evaluate(() => {
      const heads = [...document.querySelectorAll('#bkpage li.cxtop > .cxhead')], nav = (() => { const q = document.getElementById('bkpage').getBoundingClientRect(); return {top: q.bottom}; })();
      return { labels: heads.map(h => h.querySelector('.cxbt').textContent), exp: heads.map(h => h.getAttribute('aria-expanded')), bottoms: heads.map(h => h.getBoundingClientRect().bottom), hs: heads.map(h => h.getBoundingClientRect().height), navTop: nav.top,
        chRows: document.querySelectorAll('#bkpage .cxbook[data-book="jews"] li.cxch:not(.cxpre)').length, open: [...document.querySelectorAll('#bkpage li.cxch.open')].map(l => l.querySelector('.cxrow').dataset.key),
        oneLine: [...document.querySelectorAll('#bkpage li.cxch:not(.open) .cxrow')].every(r => r.getBoundingClientRect().height <= 44), sum: (document.querySelector('#bkpage li.cxch.open .cxsum') || {}).textContent || '',
        acts: [...document.querySelectorAll('#bkpage li.cxch.open .cxacts button')].map(b => b.textContent) };
    });
    ok(name + ' Index: Intro / About first, then both books (' + ix.labels.join(' | ') + ')', ix.labels.length === 3 && ix.labels[0] === 'Intro / About' && /Story of the Jews/.test(ix.labels[1]) && /Story of the Persians/.test(ix.labels[2]));
    ok(name + ' only the current book is expanded; Intro/About + other book collapsed', ix.exp.join() === 'false,true,false');
    ok(name + ' compact rows: all top-level rows short (' + ix.hs.map(Math.round).join(',') + ')', ix.hs.every(h => h <= 64));
    ok(name + ' current book lists its 28 chapters as compact one-line rows', ix.chRows === 28 && ix.oneLine);
    ok(name + ' current chapter (Ch 1) is expanded inline with a description + Play/Explore', ix.open.join() === 'jews:1' && ix.sum.length > 20 && ix.acts.length === 2 && /Play/.test(ix.acts[0]) && /Explore map/.test(ix.acts[1]));
    ok(name + ' single-page Index: no red INDEX ribbon, no page-turner footer', await p.evaluate(() => !document.getElementById('bkribbon') && getComputedStyle(document.querySelector('.bknav')).display === 'none' && document.getElementById('bkbook').dataset.page === '0'));
    await p.keyboard.press('ArrowRight'); await p.waitForTimeout(800);
    ok(name + ' arrow keys do not turn to a chapter page', await p.evaluate(() => document.getElementById('bkbook').dataset.page === '0' && !!document.querySelector('#bkpage li.cxch.open')));
    // collapse Book One -> Intro/About and both books visible at a glance
    await p.click('#bkpage .cxbook[data-book="jews"] > .cxhead');
    const glance = await p.evaluate(() => { const nav = (() => { const q = document.getElementById('bkpage').getBoundingClientRect(); return {top: q.bottom}; })(); return [...document.querySelectorAll('#bkpage li.cxtop > .cxhead')].every(h => h.getBoundingClientRect().bottom <= nav.top) && !document.querySelector('#bkpage .cxbook[data-book="jews"] li.cxch'); });
    ok(name + ' tapping the expanded book collapses it; all rows visible without scrolling', glance);
    // Intro / About expands in place
    await p.click('#bkpage .cxabout > .cxhead');
    ok(name + ' Intro / About: clean series-wide About text (What this is / is not, source labels), no nested book list + one clean Play button, no checkboxes, no sideways scroll', await p.evaluate(() => { const b = document.querySelector('#bkpage .cxab'); const bs = b ? [...b.querySelectorAll('button')] : []; const t = b ? b.textContent : ''; const pg = document.getElementById('bkpage'); return !!b && b.querySelector('p').textContent.length > 20 && /What this is/.test(t) && /What this is not/.test(t) && /Attested/.test(t) && /Disputed/.test(t) && /Tradition/.test(t) && /Imagine/.test(t) && /independent passion project/.test(t) && !/Book One|Book Two|Switch book|You are here|Coming later|Israel|Jewish history/i.test(t) && !b.querySelector('.books, .nseries, [data-book]') && !/Before you begin/.test(t) && bs.length === 1 && bs[0].textContent.trim() === '▶ Play' && bs[0].matches('.play.cxplay[data-act="about"]') && !b.querySelector('input') && !/About The Long Map/.test(t) && !document.getElementById('bkwrap').hidden && pg.scrollWidth <= pg.clientWidth + 1 && document.documentElement.scrollWidth <= innerWidth + 1 && [...b.querySelectorAll('*')].every(e => e.getBoundingClientRect().right <= innerWidth + 1); }));
    if (D && name === '390') { await p.evaluate(() => document.querySelector('#bkpage .cxab').scrollIntoView({block: 'start'})); await p.screenshot({ path: D + '/inline-about-390.png' }); }
    // Play inside Intro / About: closes the Index, never shows "Before you begin", starts playing right away
    await p.click('#bkpage .cxab [data-act="about"]'); await p.waitForTimeout(1500);
    ok(name + ' Intro / About Play closes the Index, no "Before you begin" notice, playback starts', await p.evaluate(() => document.getElementById('bkwrap').hidden && document.getElementById('intro').hidden && document.body.classList.contains('playing')));
    await p.goto(p.url(), {waitUntil: 'networkidle'}); await p.waitForTimeout(2500);
    if (await p.evaluate(() => { const i = document.getElementById('intro'); return i && !i.hidden; })) { await p.click('#begin'); await p.waitForTimeout(3600); }
    await p.click('#bookbtn'); await p.waitForTimeout(900);
    await p.click('#bkpage .cxbook[data-book="jews"] > .cxhead');
    // 4b. tapping Book Two expands its chapters underneath; drawer stays open, URL and map unchanged
    const url0 = await p.evaluate(() => location.href);
    await p.click('#bkpage .cxbook[data-book="persians"] > .cxhead');
    await p.waitForSelector('#bkpage .cxbook[data-book="persians"] li.cxch', { timeout: 6000 });
    const pv = await p.evaluate(() => ({ open: !document.getElementById('bkwrap').hidden, url: location.href, bookId: __app.bookId, sbook: document.getElementById('sbook').textContent,
      rows: [...document.querySelectorAll('#bkpage .cxbook[data-book="persians"] li.cxch:not(.cxpre) .cxrow')].map(r => r.textContent) }));
    ok(name + ' Book Two tap keeps drawer open, lists its 4 chapters compactly, URL/map unchanged', pv.open && pv.url === url0 && pv.bookId === 'jews' && pv.sbook === 'Book I' && pv.rows.length === 4 && /^Ch 1c\. 2700.* · Elam, the Iranian Plateau/.test(pv.rows[0]));
    // tapping another chapter expands it and collapses the previous one; Play reveals Short / Long
    await p.click('#bkpage .cxbook[data-book="persians"] .cxrow[data-key="persians:2"]');
    const sw2 = await p.evaluate(() => [...document.querySelectorAll('#bkpage li.cxch.open')].map(l => l.querySelector('.cxrow').dataset.key).join());
    ok(name + ' tapping Book Two Ch 2 expands it alone (' + sw2 + ')', sw2 === 'persians:2');
    await p.click('#bkpage li.cxch.open [data-act="cplay"]');
    const len = await p.evaluate(() => [...document.querySelectorAll('#bkpage li.cxch.open .cxlen button')].map(b => b.querySelector('b').textContent));
    ok(name + ' Play reveals Short / Long version (' + len.join(' / ') + ')', len.length === 2 && /Short version/.test(len[0]) && /Long version/.test(len[1]));
    const opt = await p.evaluate(() => { const li = document.querySelector('#bkpage li.cxch.open'), L = li.querySelector('.cxlen'), O = li.querySelector('.cxopts'); if (!O) return null; const pg = document.getElementById('bkpage').getBoundingClientRect(); const labs = [...O.querySelectorAll('label')]; return { si: !!O.querySelector('input[data-skipintro]'), rc: !!O.querySelector('input[data-recaps]'), txt: labs.map(l => l.textContent.trim()), below: O.getBoundingClientRect().top >= L.getBoundingClientRect().bottom - 1, fit: labs.every(l => { const r = l.getBoundingClientRect(); return r.left >= pg.left - 1 && r.right <= pg.right + 1 && l.scrollWidth <= l.clientWidth + 1; }), docOv: document.documentElement.scrollWidth <= innerWidth }; });
    ok(name + ' Play also shows Skip intros + Story so far checkboxes below, no overflow', !!opt && opt.si && opt.rc && /Skip chapter intros/.test(opt.txt[0]) && /The story so far/.test(opt.txt[1]) && opt.below && opt.fit && opt.docOv);
    const tg = await p.evaluate(() => { const c = document.querySelector('#bkpage li.cxch.open .cxopts input[data-skipintro]'); const was = c.checked; c.click(); const now = localStorage.getItem('tlm.skipintro'); c.click(); return { ok: now === (was ? 'off' : 'on'), back: localStorage.getItem('tlm.skipintro') === (was ? 'on' : 'off') }; });
    ok(name + ' Skip intros checkbox in Play picker toggles the saved setting', tg.ok && tg.back);
    await p.click('#bkpage .cxrow[data-key="persians:1"]');
    await Promise.all([
      p.waitForNavigation({ waitUntil: 'networkidle' }),
      p.click('#bkpage li.cxch.open [data-w="explore"]')
    ]);
    await p.waitForFunction(() => document.getElementById('sbook').textContent === 'Book II' && document.querySelectorAll('path.zone').length >= 3, { timeout: 10000 });
    await p.evaluate(() => { const i = document.getElementById('intro'); if (i) i.hidden = true; });
    const b2 = await p.evaluate(() => ({
      url: location.search,
      bookId: __app.bookId,
      sbook: document.getElementById('sbook').textContent,
      stitle: document.getElementById('stitle').textContent,
      zones: [...document.querySelectorAll('path.zone')].map(e => e.dataset.zone || e.getAttribute('class')),
      parts: __app.parts().length,
    }));
    ok(name + ' switched to Book Two (persians, 3 live chapters)', b2.bookId === 'persians' && b2.sbook === 'Book II' && b2.stitle === 'Story of the Persians' && b2.parts === 3 && b2.zones.length >= 3);

    // 5. Direct ?book=persians&ch=1 deep link + play intro, play, quick + verify all 9 vignettes & sources popup
    await p.goto(base + '?book=persians&ch=1', { waitUntil: 'networkidle' });
    await p.waitForFunction(() => document.getElementById('sbook').textContent === 'Book II' && __app.cur >= 0, { timeout: 10000 });
    await p.evaluate(() => { const i = document.getElementById('intro'); if (i) i.hidden = true; });

    // Start intro reel
    await p.evaluate(() => __app.playStart('intro'));
    await p.waitForFunction(() => __app.play && __app.play.reel === 'intro', { timeout: 6000 });
    const introRef = await p.evaluate(() => __app.timeRef());
    ok(name + ' Book Two intro plays & share link includes book=persians', /book=persians&ch=1/.test(introRef));

    // Pill is hidden during film playback
    const pillHiddenInCine = await p.evaluate(() => getComputedStyle(document.getElementById('bookpill')).display === 'none');
    ok(name + ' header bookpill hidden during film playback', pillHiddenInCine);

    // Start play reel and verify all 9 vignettes load cleanly (naturalWidth > 0) + sources popup opens
    await p.evaluate(() => __app.playStart('play'));
    await p.waitForFunction(() => __app.play && __app.play.reel === 'play', { timeout: 6000 });
    const vigIndices = await p.evaluate(async () => {
      const d = await (await fetch('data/stories/persians/2700bc.json')).json();
      return d.play.beats.map((bt, i) => bt.vignette ? i : -1).filter(i => i >= 0);
    });
    let vigOk = 0;
    for (const vi of vigIndices) {
      await p.evaluate(i => __app.seek(i), vi);
      const loaded = await p.waitForFunction(() => {
        const el = document.getElementById('vig');
        const im = el && el.querySelector('img');
        return !!(el && !el.hidden && im && im.complete && im.naturalWidth > 0);
      }, { timeout: 4500 }).then(() => true, () => false);
      if (loaded) vigOk++;
    }
    ok(name + ' all ' + vigIndices.length + ' Ch1 (Elam) vignettes loaded (' + vigOk + '/' + vigIndices.length + ')', vigIndices.length >= 10 && vigOk === vigIndices.length);

    // 5b. Check Ch 2 (Zarathustra & Media) vignettes & zones
    await p.goto(base + '?book=persians&ch=2', { waitUntil: 'networkidle' });
    await p.waitForFunction(() => document.getElementById('sbook').textContent === 'Book II' && document.querySelectorAll('path.zone').length >= 5, { timeout: 10000 });
    await p.evaluate(() => { const i = document.getElementById('intro'); if (i) i.hidden = true; });
    await p.evaluate(() => __app.playStart('play'));
    await p.waitForFunction(() => __app.play && __app.play.reel === 'play', { timeout: 6000 });
    const vig2 = await p.evaluate(async () => {
      const d = await (await fetch('data/stories/persians/1000bc.json')).json();
      return d.play.beats.map((bt, i) => bt.vignette ? i : -1).filter(i => i >= 0);
    });
    let vig2Ok = 0;
    for (const vi of vig2) {
      await p.evaluate(i => __app.seek(i), vi);
      const loaded = await p.waitForFunction(() => {
        const el = document.getElementById('vig');
        const im = el && el.querySelector('img');
        return !!(el && !el.hidden && im && im.complete && im.naturalWidth > 0);
      }, { timeout: 4500 }).then(() => true, () => false);
      if (loaded) vig2Ok++;
    }
    ok(name + ' all ' + vig2.length + ' Ch2 (Zarathustra) vignettes loaded (' + vig2Ok + '/' + vig2.length + ')', vig2.length >= 11 && vig2Ok === vig2.length);
    await p.evaluate(() => __app.playStop());

    // 5c. Check Ch 3 (Cyrus the Great) vignettes & 5 zones
    await p.goto(base + '?book=persians&ch=3', { waitUntil: 'networkidle' });
    await p.waitForFunction(() => document.getElementById('sbook').textContent === 'Book II' && document.querySelectorAll('path.zone').length >= 5, { timeout: 10000 });
    await p.evaluate(() => { const i = document.getElementById('intro'); if (i) i.hidden = true; });
    await p.evaluate(() => __app.playStart('play'));
    await p.waitForFunction(() => __app.play && __app.play.reel === 'play', { timeout: 6000 });
    const vig3 = await p.evaluate(async () => {
      const d = await (await fetch('data/stories/persians/550bc.json')).json();
      return d.play.beats.map((bt, i) => bt.vignette ? i : -1).filter(i => i >= 0);
    });
    let vig3Ok = 0;
    for (const vi of vig3) {
      await p.evaluate(i => __app.seek(i), vi);
      const loaded = await p.waitForFunction(() => {
        const el = document.getElementById('vig');
        const im = el && el.querySelector('img');
        return !!(el && !el.hidden && im && im.complete && im.naturalWidth > 0);
      }, { timeout: 4500 }).then(() => true, () => false);
      if (loaded) vig3Ok++;
    }
    ok(name + ' all ' + vig3.length + ' Ch3 (Cyrus) vignettes loaded (' + vig3Ok + '/' + vig3.length + ')', vig3.length >= 14 && vig3Ok === vig3.length);
    await p.evaluate(() => __app.playStop());

    // Return to Ch 1 for sources popup & quick reel checks
    await p.goto(base + '?book=persians&ch=1', { waitUntil: 'networkidle' });
    await p.waitForFunction(() => document.getElementById('sbook').textContent === 'Book II' && __app.cur >= 0, { timeout: 10000 });
    await p.evaluate(() => { const i = document.getElementById('intro'); if (i) i.hidden = true; });
    await p.evaluate(() => __app.playStart('play'));
    await p.waitForFunction(() => __app.play && __app.play.reel === 'play', { timeout: 6000 });

    // Open sources popup on a play beat
    await p.click('#capsrc');
    await p.waitForFunction(() => __app.srcIsOpen, { timeout: 4000 });
    const srcEntries = await p.locator('#srcbody .sre').count();
    ok(name + ' Book Two sources popup opens (' + srcEntries + ' entries)', srcEntries >= 1);
    await p.click('#srcx');

    // Quick reel plays
    await p.evaluate(() => __app.playStart('quick'));
    await p.waitForFunction(() => __app.play && __app.play.reel === 'quick', { timeout: 6000 });
    const qRef = await p.evaluate(() => __app.timeRef());
    ok(name + ' Book Two quick reel plays with book=persians&ch=1&quick=1', /book=persians&ch=1&quick=1/.test(qRef));
    await p.evaluate(() => __app.playStop());

    // 6. Verify localStorage progress keys are separate (jews vs persians)
    const keys = await p.evaluate(() => {
      localStorage.setItem('tlm.done.jews.-1207', '1');
      localStorage.setItem('tlm.done.persians.-550', '1');
      return {
        jews: localStorage.getItem('tlm.done.jews.-1207'),
        persians: localStorage.getItem('tlm.done.persians.-550'),
        seenKey: __app.seenKey(-550),
      };
    });
    ok(name + ' localStorage keys isolated per book', keys.jews === '1' && keys.persians === '1' && keys.seenKey === 'tlm.seen.persians.-550');

    // 7. Back to Book One via the Index and verify Book One progress intact
    await p.click('#bookbtn');
    await p.waitForSelector('#bkpage .cxbook[data-book="jews"] > .cxhead', { timeout: 6000 });
    const url2 = await p.evaluate(() => location.href);
    await p.click('#bkpage .cxbook[data-book="jews"] > .cxhead');
    await p.waitForSelector('#bkpage .cxbook[data-book="jews"] li.cxch', { timeout: 6000 });
    const rv = await p.evaluate(() => ({ open: !document.getElementById('bkwrap').hidden, url: location.href, bookId: __app.bookId, n: document.querySelectorAll('#bkpage .cxbook[data-book="jews"] li.cxch:not(.cxpre)').length, pOpen: document.querySelector('#bkpage .cxbook[data-book="persians"] > .cxhead').getAttribute('aria-expanded') }));
    ok(name + ' from Book Two: Book One tap stays open and lists 28 chapters', rv.open && rv.url === url2 && rv.bookId === 'persians' && rv.pOpen === 'true' && rv.n === 28);
    await p.click('#bkx'); await p.waitForTimeout(700);
    ok(name + ' closing the drawer without a chapter keeps Book Two', await p.evaluate(() => __app.bookId === 'persians' && document.getElementById('sbook').textContent === 'Book II'));
    await p.click('#bookbtn');
    await p.click('#bkpage .cxbook[data-book="jews"] > .cxhead');
    await p.click('#bkpage .cxrow[data-key="jews:28"]');
    await Promise.all([
      p.waitForNavigation({ waitUntil: 'networkidle' }),
      p.click('#bkpage li.cxch.open [data-w="explore"]')
    ]);
    await p.waitForFunction(() => { try { return __app.bookId === 'jews' && __app.parts().length === 28 && __app.cur === __app.parts()[27].k; } catch(e){ return false; } }, { timeout: 15000 });
    ok(name + ' Book One chapter 28 opens from the preview', true);
    await p.waitForFunction(() => document.getElementById('sbook').textContent === 'Book I', { timeout: 10000 });
    const back = await p.evaluate(() => ({
      bookId: __app.bookId,
      jewsDone: localStorage.getItem('tlm.done.jews.-1207'),
      persiansDone: localStorage.getItem('tlm.done.persians.-550'),
    }));
    ok(name + ' switch back to Book One preserves both books progress', back.bookId === 'jews' && back.jewsDone === '1' && back.persiansDone === '1');

    await ctx.close();
  }

  await runViewport('phone360', { width: 360, height: 780 });
  await runViewport('phone', { width: 390, height: 844 });
  await runViewport('desktop', { width: 1280, height: 800 });
  await b.close();

  console.log(notes.join('\n'));
  console.log('ERRORS', errs);
  const failed = notes.filter(n => n.startsWith('FAIL')).length + errs.length;
  console.log(failed === 0 ? 'ALL PASS' : 'FAILED: ' + failed);
  process.exit(failed === 0 ? 0 : 1);
})();
