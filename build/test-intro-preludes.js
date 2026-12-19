// Verify site-wide Main Intro, Book One & Book Two Preludes, and Book Two chapterEnd Iran pan.
// Usage: node build/test-intro-preludes.js [base] [mainIntroShot] [indexPreludeShot]
const { chromium } = require('playwright');
const base = (process.argv[2] || 'http://127.0.0.1:8960/').replace(/\/?$/, '/');
const shotIntro = process.argv[3] || '';
const shotIndex = process.argv[4] || '';

(async () => {
  const notes = []; let fails = 0;
  const ok = (n, c) => { notes.push((c ? 'PASS ' : 'FAIL ') + n); if (!c) fails++; };
  const b = await chromium.launch({ args: ['--autoplay-policy=no-user-gesture-required'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await ctx.addInitScript(() => {
    localStorage.setItem('tlm.notice.v1', 'seen');
    localStorage.setItem('tlm.notice', '1');
    localStorage.setItem('tlm.intro', '1');
    localStorage.setItem('tlm.recaps', 'off');
  });

  async function checkAudioFiles(p, url) {
    const data = await p.evaluate(async u => (await fetch(u)).json(), url);
    const statuses = await p.evaluate(async files => Promise.all(files.map(async f => (await fetch(f, { method: 'HEAD' })).status)), data.beats.map(x => x.audio));
    return { count: data.beats.length, allOk: statuses.every(s => s === 200), statuses };
  }

  // 1. Main Intro from Book Index -> Intro / About -> Play (from Book Two, proving it does NOT play Book Two Ch 1!)
  {
    const p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    await p.goto(base + '?book=persians&ch=1', { waitUntil: 'networkidle' });
    await p.waitForTimeout(1500);
    const aud = await checkAudioFiles(p, 'data/site-intro.json');
    ok('Main Intro audio files HTTP 200 (' + aud.count + ')', aud.count === 7 && aud.allOk);

    await p.tap('#bookbtn');
    await p.waitForTimeout(600);
    // Capture Book Index showing Prelude above Ch 1 in Book Two
    const b2Rows = await p.evaluate(() => [...document.querySelectorAll('.cxbook[data-book="persians"] .cxchs > li .cxn')].map(e => e.textContent.trim()));
    ok('Book Two Index shows Prelude above Ch 1 (' + b2Rows.slice(0, 3).join(', ') + ')', b2Rows[0] === 'Prelude' && b2Rows[1] === 'Ch 1');
    if (shotIndex) await p.screenshot({ path: shotIndex });

    await p.tap('[data-act="cabout"]');
    await p.waitForTimeout(350);
    await p.tap('[data-act="about"]');
    await p.waitForTimeout(1200);
    const pl = await p.evaluate(() => __app.play);
    ok('Intro / About Play starts siteintro (not Chapter 1)', !!(pl && pl.reel === 'siteintro' && pl.n === 7));
    if (shotIntro) await p.screenshot({ path: shotIntro });

    await p.evaluate(() => { __app.speed = 8; });
    for (let i = 0; i < 160 && !(await p.evaluate(() => __app.ended)); i++) await p.waitForTimeout(200);
    const endState = await p.evaluate(() => ({
      ended: __app.ended,
      q: document.querySelector('#choice .q')?.textContent,
      go: document.getElementById('choicego')?.textContent,
      sub: document.getElementById('choicesub')?.textContent,
    }));
    ok('Main Intro finishes cleanly with Book Index end card', endState.ended && /Welcome to The Long Map/.test(endState.q) && /Book Index/.test(endState.go));
    ok('Main Intro 0 page errors', errs.length === 0);
    if (errs.length) notes.push('ERRS(main-intro): ' + errs.join(' | '));
    await p.close();
  }

  // 2. Book One Prelude: Index row + playback + end card offering Chapter 1 (1207 BC)
  {
    const p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    await p.goto(base + '?ch=1', { waitUntil: 'networkidle' });
    await p.waitForTimeout(1500);
    const aud = await checkAudioFiles(p, 'data/stories/jews/prelude.json');
    ok('Book One Prelude audio files HTTP 200 (' + aud.count + ')', aud.count === 8 && aud.allOk);

    await p.tap('#bookbtn');
    await p.waitForTimeout(600);
    const b1Rows = await p.evaluate(() => [...document.querySelectorAll('.cxbook[data-book="jews"] .cxchs > li .cxn')].map(e => e.textContent.trim()));
    ok('Book One Index shows Prelude above Ch 1 (' + b1Rows.slice(0, 3).join(', ') + ')', b1Rows[0] === 'Prelude' && b1Rows[1] === 'Ch 1');

    await p.tap('.cxbook[data-book="jews"] .cxpre [data-act="cch"]');
    await p.waitForTimeout(350);
    await p.tap('.cxbook[data-book="jews"] [data-act="cpre"]');
    await p.waitForTimeout(1200);
    const pl = await p.evaluate(() => __app.play);
    ok('Book One Prelude plays reel=prelude (8 beats)', !!(pl && pl.reel === 'prelude' && pl.n === 8));

    await p.evaluate(() => { __app.speed = 8; });
    for (let i = 0; i < 180 && !(await p.evaluate(() => __app.ended)); i++) await p.waitForTimeout(200);
    const endState = await p.evaluate(() => ({
      ended: __app.ended,
      q: document.querySelector('#choice .q')?.textContent,
      sub: document.getElementById('choicesub')?.textContent,
      fly: __app.fly,
    }));
    ok('Book One Prelude ends offering Chapter 1 (1207 BC)', endState.ended && /End of Prelude/.test(endState.q) && /Chapter 1 · 1207 BC/.test(endState.sub));
    ok('Book One Prelude 0 page errors', errs.length === 0);
    if (errs.length) notes.push('ERRS(b1-prelude): ' + errs.join(' | '));
    await p.close();
  }

  // 3. Book Two Prelude: playback + end card offering Chapter 1 (c. 2700 BC) + Iran pan
  {
    const p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    await p.goto(base + '?book=persians&ch=1', { waitUntil: 'networkidle' });
    await p.waitForTimeout(1500);
    const aud = await checkAudioFiles(p, 'data/stories/persians/prelude.json');
    ok('Book Two Prelude audio files HTTP 200 (' + aud.count + ')', aud.count === 8 && aud.allOk);

    await p.tap('#bookbtn');
    await p.waitForTimeout(600);
    await p.tap('.cxbook[data-book="persians"] .cxpre [data-act="cch"]');
    await p.waitForTimeout(350);
    await p.tap('.cxbook[data-book="persians"] [data-act="cpre"]');
    await p.waitForTimeout(1200);
    const pl = await p.evaluate(() => __app.play);
    ok('Book Two Prelude plays reel=prelude (8 beats)', !!(pl && pl.reel === 'prelude' && pl.n === 8));

    await p.evaluate(() => { __app.speed = 8; });
    for (let i = 0; i < 200 && !(await p.evaluate(() => __app.ended)); i++) await p.waitForTimeout(200);
    const endState = await p.evaluate(() => ({
      ended: __app.ended,
      q: document.querySelector('#choice .q')?.textContent,
      sub: document.getElementById('choicesub')?.textContent,
      fly: __app.fly,
    }));
    ok('Book Two Prelude ends offering Chapter 1 (c. 2700 BC)', endState.ended && /End of Prelude/.test(endState.q) && /Chapter 1 · c\. 2700 BC/.test(endState.sub));
    ok('Book Two Prelude end pans over Iran (lon=' + (endState.fly && endState.fly.c[0]) + ')', !!(endState.fly && endState.fly.c[0] > 48 && endState.fly.c[0] < 58));
    ok('Book Two Prelude 0 page errors', errs.length === 0);
    if (errs.length) notes.push('ERRS(b2-prelude): ' + errs.join(' | '));
    await p.close();
  }

  // 4. Deep link ?book=persians&ch=2&line=29 still works & chapterEnd pans over Iran
  {
    const p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    await p.goto(base + '?book=persians&ch=2&line=29', { waitUntil: 'networkidle' });
    await p.waitForTimeout(1500);
    await p.tap('#deepgo');
    await p.waitForTimeout(600);
    await p.evaluate(() => { __app.speed = 8; });
    for (let i = 0; i < 120 && !(await p.evaluate(() => __app.ended)); i++) await p.waitForTimeout(200);
    const endState = await p.evaluate(() => ({
      ended: __app.ended,
      sub: document.getElementById('choicesub')?.textContent,
      fly: __app.fly,
    }));
    ok('Deep link ?book=persians&ch=2&line=29 reaches Ch 2 end -> Ch 3', endState.ended && /Chapter 3/.test(endState.sub));
    ok('Book Two chapterEnd pans over Iran (lon=' + (endState.fly && endState.fly.c[0]) + ')', !!(endState.fly && endState.fly.c[0] > 48 && endState.fly.c[0] < 58));
    ok('Deep link 0 page errors', errs.length === 0);
    if (errs.length) notes.push('ERRS(deeplink): ' + errs.join(' | '));
    await p.close();
  }

  await b.close();
  console.log(notes.join('\n'));
  console.log('\n' + (notes.length - fails) + '/' + notes.length + ' passed, ' + fails + ' failed');
  process.exit(fails ? 1 : 0);
})();
