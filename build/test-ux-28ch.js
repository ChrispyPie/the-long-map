// 28-chapter Timeline, BookNav & End-of-Book UX polish (phone 390x844 + desktop 1280x800).
// Verifies:
// - Scrollable timeline rail with >=44px tap targets and 0 overlap across 28 stops (including dense 1917-2023 cluster)
// - Auto-centering of active chapter in #track (start, middle, end)
// - Zero horizontal page overflow on phone & desktop
// - BookNav index scrolls smoothly with 28 chapters, marks active chapter .cur, and auto-scrolls .cur into view
// - End-of-book state (final chapter with no 'soon' next chapter) handles both chapterEnd() and exploreEnd() gracefully
// Usage: node build/test-ux-28ch.js [url] [shotDir]
const { chromium } = require('playwright');
const path = require('path');
const url = process.argv[2] || 'http://127.0.0.1:8796/?ch=21';
const shotDir = process.argv[3] || '';

(async () => {
  const notes = [], errs = [];
  const ok = (n, c) => notes.push((c ? 'PASS ' : 'FAIL ') + n);
  const browser = await chromium.launch();

  for (const [label, viewport, isMobile] of [
    ['phone', { width: 390, height: 844 }, true],
    ['desktop', { width: 1280, height: 800 }, false],
  ]) {
    const ctx = await browser.newContext({
      viewport,
      deviceScaleFactor: isMobile ? 2 : 1,
      isMobile,
      hasTouch: isMobile,
    });
    await ctx.addInitScript(() => {
      try { localStorage.setItem('tlm.notice.v1', 'seen'); localStorage.setItem('tlm.recaps', 'off'); } catch (e) {}
    });
    const page = await ctx.newPage();
    page.on('pageerror', e => errs.push(label + ': ' + e.message));
    await page.goto(url, { waitUntil: 'networkidle' });
    await page.waitForFunction(() => typeof buildTrack === 'function' && typeof bkOpen === 'function' && !!STORY && !!STOP, { timeout: 15000 });
    await page.waitForTimeout(300);

    // First verify live stops have zero overlap & no page horizontal overflow
    const liveCheck = await page.evaluate(() => {
      const mks = [...document.querySelectorAll('#track .mk')];
      let overlaps = 0, minW = Infinity;
      for (let i = 0; i < mks.length; i++) {
        const r = mks[i].getBoundingClientRect();
        minW = Math.min(minW, r.width);
        if (i > 0) {
          const prev = mks[i - 1].getBoundingClientRect();
          if (r.left < prev.right - 0.5) overlaps++;
        }
      }
      const docOverflow = document.documentElement.scrollWidth > window.innerWidth + 1;
      return { count: mks.length, overlaps, minW: Math.round(minW), docOverflow };
    });
    ok(`${label} live stops: ${liveCheck.count} markers, 0 overlap (${liveCheck.overlaps}), minW=${liveCheck.minW}px >= 44, no doc overflow`,
      liveCheck.count >= 21 && liveCheck.overlaps === 0 && liveCheck.minW >= 44 && !liveCheck.docOverflow);

    // Now simulate full 28-chapter Book One (1207 BC -> 2023, NO 'soon' stop after Ch28!)
    const sim28 = await page.evaluate(() => {
      const modern = [
        { year: 1948, label: '1948', title: 'Independence and war', file: 'data/stories/jews/1939ad.json' },
        { year: 1950, label: '1950', title: 'Mass immigration and state-building', file: 'data/stories/jews/1939ad.json' },
        { year: 1967, label: '1967', title: 'The Six-Day War', file: 'data/stories/jews/1939ad.json' },
        { year: 1973, label: '1973', title: 'Yom Kippur and peace with Egypt', file: 'data/stories/jews/1939ad.json' },
        { year: 1982, label: '1982', title: 'Lebanon, aliyah, and Oslo', file: 'data/stories/jews/1939ad.json' },
        { year: 2000, label: '2000', title: 'Second Intifada to Abraham Accords', file: 'data/stories/jews/1939ad.json' },
        { year: 2023, label: '2023', title: 'October 7 and the present', file: 'data/stories/jews/1939ad.json' },
      ];
      STORY.stops = STORY.stops.filter(s => s.file).slice(0, 21).concat(modern);
      STORY.to = 2026;
      buildTrack();

      // Jump cur to last chapter (Ch28, index 27)
      cur = STORY.stops.length - 1;
      timelineState(STORY.stops[cur]);
      centerTrack(true);

      const tr = document.getElementById('track');
      const mks = [...tr.querySelectorAll('.mk')];
      let overlaps = 0;
      for (let i = 1; i < mks.length; i++) {
        if (mks[i].getBoundingClientRect().left < mks[i - 1].getBoundingClientRect().right - 0.5) overlaps++;
      }
      const trRect = tr.getBoundingClientRect();
      const curRect = mks[cur].getBoundingClientRect();
      const curVisible = curRect.left >= trRect.left - 2 && curRect.right <= trRect.right + 2;
      const docOverflow = document.documentElement.scrollWidth > window.innerWidth + 1;

      // Also test centering a middle chapter (index 14)
      cur = 14;
      timelineState(STORY.stops[cur]);
      centerTrack(true);
      const midRect = mks[14].getBoundingClientRect();
      const midCenterDiff = Math.abs((midRect.left + midRect.width / 2) - (trRect.left + trRect.width / 2));

      // Back to Ch28 for screenshot & end-of-book tests
      cur = STORY.stops.length - 1;
      timelineState(STORY.stops[cur]);
      centerTrack(true);

      return {
        stops: mks.length, overlaps, curVisible, docOverflow,
        scrollable: tr.scrollWidth > tr.clientWidth,
        midCenterDiff: Math.round(midCenterDiff),
      };
    });

    ok(`${label} 28ch timeline: ${sim28.stops} stops, 0 overlap, scrollable=${sim28.scrollable}, Ch28 visible=${sim28.curVisible}, mid centered (diff=${sim28.midCenterDiff}px), no overflow`,
      sim28.stops === 28 && sim28.overlaps === 0 && sim28.scrollable && sim28.curVisible && sim28.midCenterDiff < 40 && !sim28.docOverflow);

    if (shotDir) {
      await page.screenshot({ path: path.join(shotDir, `ux28-timeline-${label}.png`) });
    }

    // Test BookNav index with 28 chapters while on Ch28
    const bkRes = await page.evaluate(() => {
      bkOpen(null, 0);
      const pg = document.getElementById('bkpage');
      const chItems = [...pg.querySelectorAll('ul.ix li:not(.bkintro)')];
      const curItem = pg.querySelector('ul.ix li.cur');
      const pgRect = pg.getBoundingClientRect();
      const curRect = curItem ? curItem.getBoundingClientRect() : null;
      const curInView = curRect && curRect.top >= pgRect.top - 4 && curRect.bottom <= pgRect.bottom + 4;
      const hOverflow = pg.scrollWidth > pg.clientWidth + 2;
      return { chItems: chItems.length, hasCur: !!curItem, curInView: !!curInView, hOverflow, scrollTop: Math.round(pg.scrollTop) };
    });
    ok(`${label} 28ch BookNav: ${bkRes.chItems} chapter rows, .cur marked & scrolled into view (scrollTop=${bkRes.scrollTop}), no horiz overflow`,
      bkRes.chItems === 28 && bkRes.hasCur && bkRes.curInView && !bkRes.hOverflow);

    if (shotDir) {
      await page.screenshot({ path: path.join(shotDir, `ux28-booknav-${label}.png`) });
    }

    // Close book & test End-of-Book state (both chapterEnd and exploreEnd when nextOf() < 0)
    const endRes = await page.evaluate(() => {
      bkClose();
      STOP.play = STOP.play || {};
      STOP.play.to = 2099;
      PLAY = { clock: 0, clockOn: false, anims: [], events: [], paused: false, hold: false, wait: false, reel: 'play', i: 0, n: 1 };
      chapterEnd();
      const q = document.querySelector('#choice .q').textContent;
      const goBtn = document.getElementById('choicego').textContent;
      const sub = document.getElementById('choicesub').textContent;

      // Test exploreEnd() end-of-book panel
      XEND = cur;
      PLAY = null;
      document.body.classList.remove('choosing', 'chapend');
      document.getElementById('choice').hidden = true;
      showStep(steps().length - 1, false);
      const hasBookEnd = !!document.querySelector('#evbody .bookend');
      const hasEndBookBtn = !!document.getElementById('xpendbook');
      const hasEndStartBtn = !!document.getElementById('xpendstart');
      return { q, goBtn, sub, hasBookEnd, hasEndBookBtn, hasEndStartBtn };
    });

    ok(`${label} end-of-book chapterEnd(): "${endRes.q}" / "${endRes.goBtn}" / "${endRes.sub}"`,
      /End of Story of the Jews/i.test(endRes.q) && /Open the book/i.test(endRes.goBtn) && /28 chapters/.test(endRes.sub));
    ok(`${label} end-of-book exploreEnd(): .bookend card + Open book & Back to Ch1 buttons`,
      endRes.hasBookEnd && endRes.hasEndBookBtn && endRes.hasEndStartBtn);

    await ctx.close();
  }

  ok('no page errors', errs.length === 0);
  if (errs.length) notes.push('ERRS: ' + errs.join(' | '));
  notes.forEach(n => console.log(n));
  await browser.close();
  process.exit(notes.some(n => n.startsWith('FAIL ')) ? 1 : 0);
})();
