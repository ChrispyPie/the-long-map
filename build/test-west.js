// The 10m coast for Iberia and Italy (data/world/west.topo.json) loads only when the view is there and zoomed in,
// then the base coast is clipped out of the box.   Usage: node build/test-west.js [url]
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://127.0.0.1:8812/';
(async () => {
  const notes = [], errs = []; const ok = (n, c) => notes.push((c ? 'PASS ' : 'FAIL ') + n);
  const b = await chromium.launch();
  const ctx = await b.newContext({viewport: {width: 390, height: 844}, isMobile: true, hasTouch: true});
  await ctx.addInitScript(() => { localStorage.setItem('tlm.notice.v1', 'seen'); localStorage.setItem('tlm.recaps', 'off'); });
  const p = await ctx.newPage(); p.on('pageerror', e => errs.push(String(e)));
  const req = []; p.on('request', r => req.push(r.url()));
  await p.goto(url + '?ch=1', {waitUntil: 'networkidle'}); await p.waitForTimeout(800);
  ok('not loaded on the start view', !req.some(u => /west\.topo/.test(u)) && !(await p.evaluate(() => document.body.dataset.west)));
  await p.evaluate(() => __app.fly([3, 40], 1.2)); await p.waitForTimeout(800);
  ok('not loaded zoomed out over Iberia', !req.some(u => /west\.topo/.test(u)));
  await p.evaluate(() => __app.fly([-9.2, 38.7], 30)); await p.waitForTimeout(1500);
  const s = await p.evaluate(() => ({west: document.body.dataset.west, n: document.querySelectorAll('g.r-west path.coast').length,
    clipped: [...document.querySelectorAll('#map g > path.coast')].filter(e => e.getAttribute('clip-path') === 'url(#westout)').length, d: (document.querySelector('g.r-west path.coast') || {getAttribute: () => ''}).getAttribute('d').length}));
  ok('loaded at Lisbon, zoomed in ' + JSON.stringify(s), s.west === 'ok' && s.n === 1 && s.clipped >= 1 && s.d > 1000);
  await b.close();
  console.log(notes.join('\n')); if (errs.length) console.log('ERRORS\n' + errs.join('\n'));
  const f = notes.filter(n => n.startsWith('FAIL')).length + errs.length; console.log(f ? f + ' failed' : 'ALL PASS'); process.exit(f ? 1 : 0);
})();
