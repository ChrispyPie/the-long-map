// Multi-book routing, Book Switcher, and Book Two Chapter 1 (550 BC — Cyrus the Great)
// Tests mobile (390x844) and desktop (1280x800): Book One backward compatibility, Book Two playback,
// zones, vignettes, sources popup, share links, and separate localStorage progress.
// Usage: node build/test-book-switch.js [url]
const { chromium } = require('playwright');
const base = (process.argv[2] || 'http://127.0.0.1:8941/').replace(/\/?$/, '/');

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

    // 4. Open Book Switcher via header pill (#bookpill) and switch to Book Two
    await p.click('#bookpill');
    await p.waitForSelector('#bkpage .bksw-row[data-book="persians"]', { timeout: 6000 });
    const swCount = await p.locator('#bkpage .bksw-row').count();
    ok(name + ' header pill opens Book Switcher with 2 books', swCount === 2);

    await p.waitForTimeout(1200);
    // 4a. compact rows: small book icon + title on one readable line, picker short, nothing under the bottom nav
    const lay = await p.evaluate(() => {
      const rows = [...document.querySelectorAll('#bkpage .bksw-row')].map(r => { const t = r.querySelector('.bksw-t'), ic = r.querySelector('svg.bksw-ic'), rb = r.getBoundingClientRect(), tb = t.getBoundingClientRect(), ib = ic && ic.getBoundingClientRect();
        return { full: t.scrollWidth <= t.clientWidth + 1, h: rb.height, tw: tb.width, th: tb.height, lh: parseFloat(getComputedStyle(t).lineHeight) || 18, icw: ib ? ib.width : 0, txt: t.textContent }; });
      const sw = document.querySelector('#bkpage .bksw').getBoundingClientRect(), nav = document.querySelector('.bknav').getBoundingClientRect();
      const sk = document.querySelector('#bkpage label.skipi').getBoundingClientRect();
      return { rows, swH: sw.height, skBottom: sk.bottom, navTop: nav.top };
    });
    ok(name + ' compact book rows: icon + one-line title (' + lay.rows.map(r => Math.round(r.tw) + 'x' + Math.round(r.th)).join(', ') + ')', lay.rows.length === 2 && lay.rows.every(r => r.full && r.icw > 10 && r.icw <= 24 && r.tw >= 110 && r.th <= r.lh * 1.3 && r.h <= 48));
    ok(name + ' book picker is short (' + Math.round(lay.swH) + 'px) and Skip intros sits above the bottom nav', lay.swH <= 110 && lay.skBottom <= lay.navTop);
    // 4b. tapping Book Two only marks it and lists its chapters; drawer stays open, URL and map unchanged
    const url0 = await p.evaluate(() => location.href);
    await p.click('#bkpage .bksw-row[data-book="persians"]');
    await p.waitForSelector('#bkpage ul.bkother[data-book="persians"] [data-act="gobook"]', { timeout: 6000 });
    const pv = await p.evaluate(() => ({ open: !document.getElementById('bkwrap').hidden, url: location.href, bookId: __app.bookId, sbook: document.getElementById('sbook').textContent,
      sel: document.querySelector('#bkpage .bksw-row.cur').dataset.book, h2: document.querySelector('#bkpage h2').textContent,
      first: document.querySelector('#bkpage [data-act="gobook"] .ct').textContent, n: document.querySelectorAll('#bkpage ul.ix > li').length, nextDis: document.getElementById('bknext').disabled }));
    ok(name + ' Book Two tap keeps drawer open, selected, lists its chapters, URL/map unchanged', pv.open && pv.url === url0 && pv.bookId === 'jews' && pv.sbook === 'Book I' && pv.sel === 'persians' && pv.h2 === 'Book Two: Story of the Persians' && /Elam, the Iranian Plateau/.test(pv.first) && pv.n === 4 && pv.nextDis);
    await p.click('#bknext', { force: true }).catch(() => {});
    ok(name + ' page turn while previewing never mixes books', await p.evaluate(() => !!document.querySelector('#bkpage ul.bkother') && !document.querySelector('#bkpage [data-act="acc"]')));
    // tapping Book One again goes back to its own index
    await p.click('#bkpage .bksw-row[data-book="jews"]');
    ok(name + ' tapping current book restores its 28 chapters', await p.evaluate(() => document.querySelectorAll('#bkpage ul.ix li [data-act="acc"][data-x]:not([data-x="intro"])').length === 28));
    await p.click('#bkpage .bksw-row[data-book="persians"]');
    await p.waitForSelector('#bkpage [data-act="gobook"]');
    await Promise.all([
      p.waitForNavigation({ waitUntil: 'networkidle' }),
      p.click('#bkpage [data-act="gobook"][data-ch="1"]')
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

    // 7. Switch back to Book One via Book Switcher and verify Book One progress intact
    await p.click('#bookpill');
    await p.waitForSelector('#bkpage .bksw-row[data-book="jews"]', { timeout: 6000 });
    const url2 = await p.evaluate(() => location.href);
    await p.click('#bkpage .bksw-row[data-book="jews"]');
    await p.waitForSelector('#bkpage ul.bkother[data-book="jews"]', { timeout: 6000 });
    const rv = await p.evaluate(() => ({ open: !document.getElementById('bkwrap').hidden, url: location.href, bookId: __app.bookId, h2: document.querySelector('#bkpage h2').textContent, n: document.querySelectorAll('#bkpage [data-act="gobook"]').length, sel: document.querySelector('#bkpage .bksw-row.cur').dataset.book }));
    ok(name + ' from Book Two: Book One tap stays open and lists 28 chapters', rv.open && rv.url === url2 && rv.bookId === 'persians' && rv.sel === 'jews' && /^Book One: Story of the Jews$/.test(rv.h2) && rv.n === 28);
    await p.click('#bkx'); await p.waitForTimeout(700);
    ok(name + ' closing the drawer without a chapter keeps Book Two', await p.evaluate(() => __app.bookId === 'persians' && document.getElementById('sbook').textContent === 'Book II'));
    await p.click('#bookpill');
    await p.click('#bkpage .bksw-row[data-book="jews"]');
    await p.waitForSelector('#bkpage [data-act="gobook"][data-ch="28"]');
    await Promise.all([
      p.waitForNavigation({ waitUntil: 'networkidle' }),
      p.click('#bkpage [data-act="gobook"][data-ch="28"]')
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
