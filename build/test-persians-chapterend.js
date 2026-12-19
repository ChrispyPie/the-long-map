// Book Two chapter ends: Ch2 line 29 -> 30 -> end choice -> Ch3 card; Ch1 end -> Ch2; Ch3 end -> 522 BC coming soon.
// Usage: node build/test-persians-chapterend.js [base] [shot]
const { chromium } = require('playwright');
const base = (process.argv[2] || 'http://127.0.0.1:8955/').replace(/\/?$/, '/');
const shot = process.argv[3];
(async () => {
  const notes = []; let fails = 0; const ok = (n, c) => { notes.push((c ? 'PASS ' : 'FAIL ') + n); if (!c) fails++; };
  const b = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required']});
  const ctx = await b.newContext({viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true});
  await ctx.addInitScript(() => (localStorage.setItem('tlm.notice.v1', 'seen'), localStorage.setItem('tlm.recaps', 'off')));
  const run = async (ch, line, expect, after) => {
    const p = await ctx.newPage(), errs = [];
    p.on('pageerror', e => errs.push('pageerror: ' + e.message));
    p.on('console', m => { if (m.type() === 'error' && !/favicon|ERR_|net::|Failed to load resource/.test(m.text())) errs.push(m.text()); });
    await p.goto(base + '?book=persians&ch=' + ch + '&line=' + line, {waitUntil: 'networkidle'}); await p.waitForTimeout(1500);
    await p.tap('#deepgo'); await p.waitForTimeout(800);
    await p.evaluate(() => { __app.speed = 8; });
    const seen = new Set(); let labels = '';
    for (let i = 0; i < 150 && !(await p.evaluate(() => __app.ended)); i++){
      const s = await p.evaluate(() => [__app.play && __app.play.reel, __app.play && __app.play.i]); if (s[0]) seen.add(s.join(':'));
      labels = await p.evaluate(() => [...document.querySelectorAll('.zlabel')].map(t => t.textContent).join('|'));
      await p.waitForTimeout(300);
    }
    await p.waitForTimeout(1200);
    const choice = await p.evaluate(() => !document.getElementById('choice').hidden && document.getElementById('choice').textContent.replace(/\s+/g, ' ').trim());
    ok('Ch' + ch + ' from line ' + line + ' ends; beats seen ' + [...seen].join(','), await p.evaluate(() => __app.ended));
    ok('Ch' + ch + ' choice ' + JSON.stringify(choice), !!choice && expect.every(r => r.test(choice)));
    if (after) await after(p, seen, labels);
    ok('Ch' + ch + ' 0 page errors ' + JSON.stringify(errs), errs.length === 0);
    return p;
  };
  try {
    await run(2, 29, [/End of Chapter 2\. What next\?/, /Next: Chapter 3 · 550 BC · Cyrus the Great and the Birth of Persia/, /Stay with the story/], async (p, seen, labels) => {
      ok('Ch2 beat #29 and #30 played', seen.has('play:28') && seen.has('play:29'));
      ok('Ch2 Median Empire border drawn ' + labels, /MEDIAN EMPIRE/.test(labels) && await p.evaluate(() => document.querySelectorAll('path.z-media').length > 0));
      if (shot){ await p.waitForTimeout(800); await p.screenshot({path: shot}); }
      await p.tap('#choicego'); await p.waitForTimeout(900);
      ok('Ch2 Stay with the story -> Chapter 3 card', await p.evaluate(() => __app.lenPick && document.getElementById('lenpick').textContent.includes('Chapter 3')));
    });
    await run(1, 27, [/End of Chapter 1\. What next\?/, /Next: Chapter 2 · c\. 1000 BC · Zarathustra/]);
    await run(3, 29, [/End of Chapter 3\. What next\?/, /Next: 522 BC · coming soon/]);
  } catch (e) { ok('exception ' + e.message, false); }
  console.log(notes.join('\n')); console.log(fails ? fails + ' FAIL' : 'ALL PASS');
  await b.close(); process.exit(fails ? 1 : 0);
})();
