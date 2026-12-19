// Air-route / airlift animation (mode: "air" + AIR regex fallback, curved arc, aircraft silhouette & contrail,
// prefers-reduced-motion, backwards compatibility with sea & land routes, smooth frame rate on phone).
// Usage: node build/test-air-route.js [url] [shotDir]
const { chromium } = require('playwright');
const path = require('path');
const url = process.argv[2] || 'http://127.0.0.1:8794/?ch=21';
const shotDir = process.argv[3] || '';

(async () => {
  const notes = [], errs = [];
  const ok = (n, c) => notes.push((c ? 'PASS ' : 'FAIL ') + n);
  const browser = await chromium.launch();

  async function runSuite(label, viewport, reducedMotion) {
    const ctx = await browser.newContext({
      viewport,
      deviceScaleFactor: viewport.width <= 420 ? 2 : 1,
      reducedMotion: reducedMotion ? 'reduce' : 'no-preference',
    });
    await ctx.addInitScript(() => {
      try { localStorage.setItem('tlm.intro', '1'); localStorage.setItem('tlm.notice', '1'); } catch (e) {}
    });
    const page = await ctx.newPage();
    page.on('pageerror', e => errs.push(label + ': ' + e.message));
    await page.goto(url, { waitUntil: 'networkidle' });
    await page.waitForFunction(() => typeof arrow === 'function' && typeof STEP === 'object' && !!gFx && !!STOP, { timeout: 15000 });
    // Dismiss any first-visit notice overlay if still visible
    await page.evaluate(() => {
      const btn = document.querySelector('#begin, .notice button.go, #notice button');
      if (btn) btn.click();
      document.querySelectorAll('.notice, .intro').forEach(el => { el.style.display = 'none'; });
    });
    await page.waitForTimeout(350);

    const res = await page.evaluate(async () => {
      gFx.selectAll('*').remove();
      gFxTop.selectAll('*').remove();
      flyTo([40.0, 23.0], 1.85, 0);
      PLAY = { clock: 0, clockOn: true, anims: [], events: [], paused: false, hold: false, wait: false };

      // 1. Explicit mode: "air" (Aden -> Tel Aviv, 2-point path -> curved arc)
      STEP.migration({ path: [[45.03, 12.78], [34.78, 32.08]], label: 'Operation Magic Carpet', mode: 'air' }, 1400);
      // 2. Regex fallback without explicit mode (Addis Ababa -> Tel Aviv)
      STEP.migration({ path: [[38.74, 9.03], [34.78, 32.08]], label: 'Operation Solomon airlift' }, 1400);
      // 3. Explicit mode: "air" on battle arrow (Tel Aviv -> Cairo West)
      STEP.battle({ at: [31.23, 30.04], arrows: [{ path: [[34.78, 32.08], [31.23, 30.04]], side: 'egypt', mode: 'air' }] }, 1400);
      // 4. Backwards compatibility: sea route
      STEP.migration({ path: [[34.78, 32.08], [33.63, 34.91]], label: 'Refugees by sea' }, 1400);
      // 5. Backwards compatibility: explicit land override even with air word
      STEP.migration({ path: [[35.21, 31.78], [36.29, 33.51]], label: 'Flight to Damascus', mode: 'land' }, 1400);

      // Measure real RAF smoothness while advancing animations over 300ms
      let frames = 0;
      const t0 = performance.now();
      await new Promise(resolve => {
        function step(now) {
          frames++;
          const dt = now - t0;
          PLAY.clock = Math.min(680, dt * 2.1);
          PLAY.anims.forEach(a => a.fn(Math.min(1, (PLAY.clock - a.t0) / a.ms)));
          if (dt < 300) requestAnimationFrame(step); else resolve();
        }
        requestAnimationFrame(step);
      });
      const fps = Math.round(frames / ((performance.now() - t0) / 1000));

      // Freeze at ~55% mid-flight for crisp inspection
      PLAY.clock = 620;
      PLAY.anims.forEach(a => a.fn(Math.min(1, (PLAY.clock - a.t0) / a.ms)));

      const airArrows = [...document.querySelectorAll('.arrow.air')];
      const seaArrows = [...document.querySelectorAll('.arrow.sea')];
      const allArrows = [...document.querySelectorAll('.arrow')];
      const planeCount = document.querySelectorAll('.arrow.air .head .plane').length;
      const contrailCount = document.querySelectorAll('.arrow.air .head .contrail').length;
      const shadowCount = document.querySelectorAll('.arrow.air .head .ashadow').length;
      const hullCount = document.querySelectorAll('.arrow.sea .head .hull').length;
      const firstAir = airArrows[0];
      const tipMidOpacity = firstAir ? getComputedStyle(firstAir.querySelector('.tip')).opacity : null;
      const headMidOpacity = firstAir ? getComputedStyle(firstAir.querySelector('.head')).opacity : null;
      const contrailAnim = firstAir ? getComputedStyle(firstAir.querySelector('.contrail')).animationName : null;
      const shaftDash = firstAir ? getComputedStyle(firstAir.querySelector('.shaft')).strokeDasharray : null;

      const arcPts = airArc([[45.03, 12.78], [34.78, 32.08]]);
      const straightMid = [(45.03 + 34.78) / 2, (12.78 + 32.08) / 2];
      const arcLift = Math.hypot(arcPts[1][0] - straightMid[0], arcPts[1][1] - straightMid[1]);

      return {
        airCount: airArrows.length,
        seaCount: seaArrows.length,
        totalArrows: allArrows.length,
        planeCount, contrailCount, shadowCount, hullCount,
        tipMidOpacity, headMidOpacity, contrailAnim, shaftDash,
        arcLen: arcPts.length, arcLift, fps,
      };
    });

    if (shotDir && !reducedMotion) {
      await page.screenshot({ path: path.join(shotDir, `air-route-demo-${label}.png`) });
    }

    const landed = await page.evaluate(() => {
      PLAY.clock = 2000;
      PLAY.anims.forEach(a => a.fn(1));
      const firstAir = document.querySelector('.arrow.air');
      const result = {
        tipEndOpacity: firstAir ? getComputedStyle(firstAir.querySelector('.tip')).opacity : null,
        headEndOpacity: firstAir ? getComputedStyle(firstAir.querySelector('.head')).opacity : null,
      };
      PLAY = null;
      return result;
    });

    ok(`${label}: 3 air arrows (2 mig + 1 battle), 1 sea arrow, 1 land override (total 5)`,
      res.airCount === 3 && res.seaCount === 1 && res.totalArrows === 5);
    ok(`${label}: aircraft silhouette, shadow, contrail & sea hull rendered`,
      res.planeCount === 3 && res.contrailCount === 3 && res.shadowCount === 3 && res.hullCount === 1);
    ok(`${label}: 2-point air route curves into arc (lift=${res.arcLift.toFixed(2)} deg)`,
      res.arcLen === 3 && res.arcLift > 1.0);
    ok(`${label}: dashed shaft, tip hidden mid-flight (op=${res.tipMidOpacity}), head visible (op=${res.headMidOpacity})`,
      res.shaftDash && res.shaftDash !== 'none' && res.tipMidOpacity === '0' && res.headMidOpacity === '1');
    ok(`${label}: on landing tip appears (op=${landed.tipEndOpacity}) and aircraft hides (op=${landed.headEndOpacity})`,
      landed.tipEndOpacity === '1' && landed.headEndOpacity === '0');
    ok(`${label}: smooth animation frame rate (${res.fps} fps)`, res.fps >= 30);
    if (reducedMotion) {
      ok(`${label}: prefers-reduced-motion disables contrail animation (${res.contrailAnim})`, res.contrailAnim === 'none');
    } else {
      ok(`${label}: contrail animates when motion allowed (${res.contrailAnim})`, res.contrailAnim === 'contrail');
    }
    await ctx.close();
  }

  await runSuite('desktop', { width: 1280, height: 800 }, false);
  await runSuite('phone', { width: 390, height: 844 }, false);
  await runSuite('reduced', { width: 390, height: 844 }, true);

  ok('no page errors', errs.length === 0);
  if (errs.length) notes.push('ERRS: ' + errs.join(' | '));
  notes.forEach(n => console.log(n));
  await browser.close();
  process.exit(notes.some(n => n.startsWith('FAIL ')) ? 1 : 0);
})();
