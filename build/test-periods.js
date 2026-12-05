// Places with an end year (build/objects.py UNTIL -> "until" in data/objects/near-east.json) leave the maps of later
// chapters; a later chapter that names one draws it dimmed (class ruin). Usage: node build/test-periods.js [url]
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://127.0.0.1:8812/';
(async () => {
  const notes = [], errs = []; const ok = (n, c) => notes.push((c ? 'PASS ' : 'FAIL ') + n);
  const b = await chromium.launch();
  const ctx = await b.newContext({viewport: {width: 390, height: 844}, isMobile: true, hasTouch: true});
  await ctx.addInitScript(() => { localStorage.setItem('tlm.notice.v1', 'seen'); localStorage.setItem('tlm.recaps', 'off'); });
  const p = await ctx.newPage(); p.on('pageerror', e => errs.push(String(e)));
  const drawn = () => p.evaluate(() => Object.fromEntries([...document.querySelectorAll('#map g.obj')].map(g => [g.__data__.o.id, g.classList.contains('ruin')])));
  const at = async ch => { await p.goto(url + '?ch=' + ch, {waitUntil: 'networkidle'}); await p.waitForTimeout(800); return drawn(); };
  let d = await at(1);
  ok('1207 BC: Hattusa, Ugarit, Pi-Ramesses on the map, not dimmed', d.hattusa === false && d.ugarit === false && d.piramesses === false);
  ok('1207 BC: Sea Peoples, Mycenaeans, Canaanites, Shasu on the map', ['seapeoples','mycenaeans','canaanites','shasu'].every(i => d[i] === false));
  d = await at(9);
  ok('167 BC: Hattusa, Ugarit, Ekron, Kalhu, Persepolis gone', !('hattusa' in d) && !('ugarit' in d) && !('ekron' in d) && !('kalhu' in d) && !('persepolis' in d));
  ok('167 BC: Jerusalem, Babylon, Assur still drawn', 'jerusalem' in d && 'babylon' in d && 'assur' in d);
  d = await at(12);
  ok('AD 70: Jotapata and Gamla, named by the chapter, drawn as ruins', d.jotapata === true && d.gamla === true);
  d = await at(13);
  ok('AD 135: Hattusa and Pi-Ramesses not on the map', !('hattusa' in d) && !('piramesses' in d));
  ok('AD 135: no Arameans, Philistines, Mycenaeans, Canaanites, Ammon, Moab, northern Israel', ['arameans','philistines','mycenaeans','canaanites','ammon','moab','israelk'].every(i => !(i in d)));
  d = await at(15);
  ok('AD 638: Assur, Thebes, Dura, Megiddo, Mycenae gone', ['assur','thebes','dura','megiddo','mycenae'].every(i => !(i in d)));
  ok('AD 638: Jerusalem and Ctesiphon still drawn', 'jerusalem' in d && 'ctesiphon' in d);
  d = await at(17);
  ok('1517: no Assur, Thebes, Megiddo, Cyrene, Pelusium, Libyans', ['assur','thebes','megiddo','cyrene','pelusium','libyans'].every(i => !(i in d)));
  ok('1517: no Ways of Horus line', await p.evaluate(() => ![...document.querySelectorAll('#map g.lobj')].some(g => g.__data__.id === 'wayshorus')));
  ok('1517: Jerusalem, Safed, Constantinople drawn', ['jerusalem','safed','constantinople'].every(i => i in d));
  await b.close();
  console.log(notes.join('\n')); if (errs.length) console.log('ERRORS\n' + errs.join('\n'));
  const f = notes.filter(n => n.startsWith('FAIL')).length + errs.length; console.log(f ? f + ' failed' : 'ALL PASS'); process.exit(f ? 1 : 0);
})();
