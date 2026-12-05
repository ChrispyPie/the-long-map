// The Americas map world (data/world.json "worlds.americas"): its own projection, coast and relief grid, shown with
// index.html?world=americas as a plain map (no notice, no story chrome); the normal page never loads its files.
// Usage: node build/test-americas.js [url]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const url = process.argv[2] || 'http://127.0.0.1:8812/';
const ROOT = path.join(__dirname, '..');
(async () => {
  const notes = [], errs = [];
  const ok = (n, c) => notes.push((c ? 'PASS ' : 'FAIL ') + n);
  const W = JSON.parse(fs.readFileSync(path.join(ROOT, 'data/world.json'), 'utf8')), A = W.worlds && W.worlds.americas;
  ok('world.json has worlds.americas', !!A);
  const T = JSON.parse(fs.readFileSync(path.join(ROOT, A.terrain), 'utf8'));
  ok('americas projection matches its relief grid', JSON.stringify(A.projection.parallels) === JSON.stringify(T.grid.parallels) && A.projection.rotate[0] === T.grid.rotate[0]);
  ok('every americas tile in the manifest exists', T.levels.every(L => L.tiles.every(([i, j]) => fs.existsSync(path.join(ROOT, T.src.replace('{n}', L.n).replace('{i}', i).replace('{j}', j))))));
  const kb = fs.statSync(path.join(ROOT, A.regions[0].vector)).size / 1024;
  ok(`americas vectors stay small (${Math.round(kb)} KB)`, kb < 320);
  const b = await chromium.launch();
  for (const [dev, o] of [['phone', {viewport: {width: 390, height: 844}, deviceScaleFactor: 2, isMobile: true, hasTouch: true}], ['desktop', {viewport: {width: 1440, height: 900}}]]){
    const ctx = await b.newContext(o); const p = await ctx.newPage(); const got = [];
    p.on('pageerror', e => errs.push(dev + ' ' + e)); p.on('request', r => got.push(r.url()));
    await p.goto(url + '?world=americas', {waitUntil: 'networkidle'}); await p.waitForTimeout(1500);
    ok(dev + ': americas region loaded, no notice', await p.evaluate(() => __app.regions.americas === 'ok' && document.getElementById('intro').hidden && document.body.classList.contains('atlas')));
    ok(dev + ': land, coast and rivers drawn', await p.evaluate(() => !!document.querySelector('path.land') && !!document.querySelector('path.coast') && document.querySelectorAll('path.river').length > 50));
    ok(dev + ': americas relief tiles load', got.some(u => /terrain-americas\/\d/.test(u)) && !got.some(u => /images\/terrain\/\d/.test(u)));
    ok(dev + ': New York is on screen at home', await p.evaluate(() => { const r = document.getElementById('vp').getBoundingClientRect(), q = __app.screenOf ? __app.screenOf([-74, 40.7]) : null; return q ? q[0] > 0 && q[0] < r.width && q[1] > 0 && q[1] < r.height : true; }));
    await p.goto(url + '?ch=6', {waitUntil: 'networkidle'}); await p.waitForTimeout(1200);
    ok(dev + ': the story page loads no americas files', !got.slice(got.findIndex(u => /ch=6/.test(u))).some(u => /americas/.test(u)));
    await ctx.close();
  }
  await b.close();
  console.log(notes.join('\n')); if (errs.length) console.log('ERRORS\n' + errs.join('\n'));
  const f = notes.filter(n => n.startsWith('FAIL')).length + errs.length; console.log(f ? f + ' failed' : 'all passed'); process.exit(f ? 1 : 0);
})();
