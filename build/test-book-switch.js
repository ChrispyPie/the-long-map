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
    ok(name + ' / loads Book One (jews, 28 chapters)', b1.bookId === 'jews' && b1.sbook === 'Book One' && b1.stitle === 'Story of the Jews' && b1.parts === 28);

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

    await Promise.all([
      p.waitForNavigation({ waitUntil: 'networkidle' }),
      p.click('#bkpage .bksw-row[data-book="persians"]')
    ]);
    await p.waitForFunction(() => document.getElementById('sbook').textContent === 'Book Two' && document.querySelectorAll('path.zone').length >= 5, { timeout: 10000 });
    await p.evaluate(() => { const i = document.getElementById('intro'); if (i) i.hidden = true; });
    const b2 = await p.evaluate(() => ({
      url: location.search,
      bookId: __app.bookId,
      sbook: document.getElementById('sbook').textContent,
      stitle: document.getElementById('stitle').textContent,
      zones: [...document.querySelectorAll('path.zone')].map(e => e.dataset.zone || e.getAttribute('class')),
      parts: __app.parts().length,
    }));
    ok(name + ' switched to Book Two (persians, 550 BC)', b2.bookId === 'persians' && b2.sbook === 'Book Two' && b2.stitle === 'Story of the Persians' && b2.parts === 1 && b2.zones.length >= 5);

    // 5. Direct ?book=persians&ch=1 deep link + play intro, play, quick + verify all 9 vignettes & sources popup
    await p.goto(base + '?book=persians&ch=1', { waitUntil: 'networkidle' });
    await p.waitForFunction(() => document.getElementById('sbook').textContent === 'Book Two' && __app.cur >= 0, { timeout: 10000 });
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
      const d = await (await fetch('data/stories/persians/550bc.json')).json();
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
    ok(name + ' all ' + vigIndices.length + ' Ch1 vignettes loaded (' + vigOk + '/' + vigIndices.length + ')', vigIndices.length === 9 && vigOk === vigIndices.length);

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
    await Promise.all([
      p.waitForNavigation({ waitUntil: 'networkidle' }),
      p.click('#bkpage .bksw-row[data-book="jews"]')
    ]);
    await p.waitForFunction(() => document.getElementById('sbook').textContent === 'Book One', { timeout: 10000 });
    const back = await p.evaluate(() => ({
      bookId: __app.bookId,
      jewsDone: localStorage.getItem('tlm.done.jews.-1207'),
      persiansDone: localStorage.getItem('tlm.done.persians.-550'),
    }));
    ok(name + ' switch back to Book One preserves both books progress', back.bookId === 'jews' && back.jewsDone === '1' && back.persiansDone === '1');

    await ctx.close();
  }

  await runViewport('phone', { width: 390, height: 844 });
  await runViewport('desktop', { width: 1280, height: 800 });
  await b.close();

  console.log(notes.join('\n'));
  console.log('ERRORS', errs);
  const failed = notes.filter(n => n.startsWith('FAIL')).length + errs.length;
  console.log(failed === 0 ? 'ALL PASS' : 'FAILED: ' + failed);
  process.exit(failed === 0 ? 0 : 1);
})();
