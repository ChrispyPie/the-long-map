/* The Long Map: stories on a vector map.
   A story (data/stories/<id>/story.json) has stops. Each stop has events = big fact boxes, the narrative.
   Map objects come from a shared library (data/objects/*.json) = small fact boxes, reused by every story.
   Sources come from a shared registry (data/sources.json). */
const $ = id => document.getElementById(id);
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const Q_INIT = new URLSearchParams(location.search);
const REQ_BOOK = /^[a-z]{2,20}$/.test(Q_INIT.get('book') || '') ? Q_INIT.get('book') : null;
let BOOKS = null, BOOK = REQ_BOOK || 'jews', STORY_URL = 'data/stories/jews/story.json';
const bookQs = () => (BOOK && BOOK !== 'jews' ? 'book=' + encodeURIComponent(BOOK) + '&' : '');
const bookHref = id => location.pathname + (id && id !== 'jews' ? '?book=' + encodeURIComponent(id) : '');
function switchBook(id){
  if (!id || id === BOOK) return;
  try { localStorage.setItem('tlm.lastbook', id); } catch(e){}
  location.assign(bookHref(id));
}
let STORY = null, STOP = null, ERA = null, SRC = {}, SRC_OK = false, OBJ = {}, OBJS = [];
// sources.json is fetched on first pointer or when idle, so it stays off the first load; popups wait for it
let SRC_READY = null;
function sourcesReady(){
  if (!SRC_READY) SRC_READY = getJSON('data/sources.json').then(s => { SRC = s || {}; SRC_OK = true; return SRC; });
  return SRC_READY;
}
let cur = 0, step = 0, K = 1, openId = null, MODE = 'stop', SPEED = 1;
let ARRIVE = -1;   // the stop just reached by the end of the previous chapter's Play (shows "Continue to Chapter N")
const cache = {};
// frame = the film's own framing lines (title, how to read the labels, the choice): shown without a badge
const CERT = {attested:'Attested', disputed:'Disputed', tradition:'Tradition', scene:'Imagine', frame:''};
const badge = c => CERT[c] ? `<span class="cb cb-${c}">${CERT[c]}</span>` : '';
const TYPE = {city:'City', site:'Site', river:'River', lake:'Lake', sea:'Sea', region:'Region', route:'Route', people:'People', state:'Kingdom'};
const ICON = {
  city:'<circle cx="8" cy="8" r="4.5"/>', site:'<rect x="4" y="4" width="8" height="8" transform="rotate(45 8 8)"/>',
  river:'<path d="M1 6c3-3 4 3 7 0s4 3 7 0M1 11c3-3 4 3 7 0s4 3 7 0" fill="none" stroke-width="1.6"/>',
  lake:'<ellipse cx="8" cy="8" rx="6" ry="4"/>', sea:'<path d="M1 9c2-2 3 2 5 0s3 2 5 0 3 2 4 0" fill="none" stroke-width="1.8"/>',
  region:'<path d="M1 13 6 5l3 4 2-3 4 7z"/>', route:'<path d="M2 13 14 3" fill="none" stroke-width="2" stroke-dasharray="2 2"/>',
  people:'<circle cx="5.5" cy="5" r="2.4"/><circle cx="10.5" cy="5" r="2.4"/><path d="M1 14c0-4 9-4 9 0zM6 14c0-4 9-4 9 0z"/>',
  state:'<path d="M2 14V6l6-4 6 4v8z"/>'};
const icon = t => `<svg class="ic ic-${t}" viewBox="0 0 16 16" aria-hidden="true">${ICON[t]||ICON.city}</svg>`;

const svg = d3.select('#map');
const root = svg.append('g');
// the land layer (relief tiles, coast, rivers, lakes, the outer world) is drawn once in a frozen copy of the
// projection (PL, the first fit) and follows later fits with a transform: a resize (entering the film's full screen,
// turning the phone) is then a scale + shift for the big coast/river paths instead of re-projecting them all
// (fitExtent of the same view only changes the projection's scale and translate, so the two agree exactly).
let PL = null, pathL = null;
const gLand = root.append('g'), gZones = root.append('g'), gFx = root.append('g').attr('class','fx'), gLines = root.append('g');
// place markers, checklist keys and battle marks live in screen space above the zoomed map: they keep their size, so
// a zoom frame only moves them (scaleMarks). Inside the zoomed group the browser re-laid out every label's text on
// every zoom frame.
const scr = svg.append('g').attr('class', 'scr');
const gKey = scr.append('g').attr('class','keys'), gPts = scr.append('g'), gFxTop = scr.append('g').attr('class','fx');
const projection = d3.geoConicConformal().parallels([30, 40]).rotate([-38, 0]);
const path = d3.geoPath(projection);
const VIEW = {type:'MultiPoint', coordinates:[[20,24],[57,24],[20,43],[57,43],[38,44.5]]};
// ---------- the world map (data/world.json): projection, home view, how far one can pan/zoom out, and regions ----------
// The map is one world: the Near East (data/base.topo.json) loads at start; every other region (its coast, lakes,
// rivers) loads only when the view reaches it or a stop names it ("regions": ["world"]). Relief tiles are lazy anyway.
let WORLD = {bounds: [-20, -2, 95, 66], home: VIEW.coordinates, maxZoom: 160, regions: [{id: 'near-east', bbox: [-12, 2, 88, 58], load: 'start'}]};
const REGION = {};   // id -> 'loading' | 'ok'
function applyWorld(w){
  if (!w || !Array.isArray(w.bounds)) return;
  WORLD = Object.assign({}, WORLD, w);
  const pr = w.projection || {};
  if (pr.parallels) projection.parallels(pr.parallels);
  if (pr.rotate) projection.rotate(pr.rotate);
  if (Array.isArray(w.home)) VIEW.coordinates = w.home;
}
const inBox = (b, B) => b[0] >= B[0] && b[1] >= B[1] && b[2] <= B[2] && b[3] <= B[3];
// the lon/lat box of what is on screen (corners and edge midpoints of the viewport, inverted)
function viewBox(){
  const [w, h] = size(), lon = [], lat = [];
  for (const fx of [0, .5, 1]) for (const fy of [0, .5, 1]){
    const q = projection.invert([(fx * w - TR.x) / TR.k, (fy * h - TR.y) / TR.k]); if (q && isFinite(q[0])){ lon.push(q[0]); lat.push(q[1]); }
  }
  return lon.length ? [Math.min(...lon), Math.min(...lat), Math.max(...lon), Math.max(...lat)] : null;
}
function regionsCheck(){
  const v = viewBox(); if (!v) return;
  (WORLD.regions || []).forEach(r => { if (r.load !== 'start' && !REGION[r.id] && !inBox(v, near().bbox)) loadRegion(r.id); });
  const W = WEST.bbox; if (!WEST_ST && !ATLAS && K >= WEST.k && v[0] < W[2] && v[2] > W[0] && v[1] < W[3] && v[3] > W[1]) loadWest();
}
const near = () => (WORLD.regions || []).find(r => r.load === 'start') || {bbox: [-12, 2, 88, 58]};
// a region's coast without the straight cuts where its data was clipped (its own bbox, the Near East box)
function coastOf(fc, boxes){
  const E = 2e-3, lines = [];   // deg: the clip edges after topojson quantization
  const onEdge = (p, q) => boxes.some(B => [0, 2].some(i => Math.abs(p[0] - B[i]) < E && Math.abs(q[0] - B[i]) < E) || [1, 3].some(i => Math.abs(p[1] - B[i]) < E && Math.abs(q[1] - B[i]) < E));
  const ring = r => { let cur = []; for (let i = 1; i < r.length; i++){ if (onEdge(r[i - 1], r[i])){ if (cur.length > 1) lines.push(cur); cur = []; } else { if (!cur.length) cur.push(r[i - 1]); cur.push(r[i]); } } if (cur.length > 1) lines.push(cur); };
  (fc.features || [fc]).forEach(f => { const g = f.geometry; if (!g) return; (g.type === 'Polygon' ? [g.coordinates] : g.type === 'MultiPolygon' ? g.coordinates : []).forEach(P => P.forEach(ring)); });
  return {type: 'MultiLineString', coordinates: lines};
}
async function loadRegion(id){
  const r = (WORLD.regions || []).find(x => x.id === id); if (!r || REGION[id] || !r.vector) return;
  REGION[id] = 'loading';
  try {
    const t = await getJSON(r.vector), o = t.objects, g = gLand.insert('g', 'path').attr('class', 'region r-' + id);
    const land = rewindAll(d3.feature(t, o.land));
    g.append('path').datum(land).attr('class', 'land');
    if (o.lakes) g.selectAll('path.lake').data(smoothGeo(rewindAll(d3.feature(t, o.lakes))).features).join('path').attr('class', 'lake');
    if (o.rivers) g.selectAll('path.river').data(smoothGeo(d3.feature(t, o.rivers)).features).join('path').attr('class', riverClass);
    g.append('path').datum(coastOf(land, [r.bbox, near().bbox])).attr('class', 'coast');
    g.selectAll('path').attr('d', pathL || path);
    REGION[id] = 'ok'; document.body.dataset.regions = Object.keys(REGION).filter(k => REGION[k] === 'ok').join(' ');
  } catch (e){ REGION[id] = null; console.warn('region', id, e); }
}
// Iberia and Italy up close: the base layer only has Natural Earth 50m there, which shows straight cuts (and no Tagus
// estuary) at deep zoom. data/world/west.topo.json (Natural Earth 10m, ~17 KB gzipped; build/world/west.sh) loads only
// when the view is in that box and zoomed in; the base land and coast are then clipped out of the box. The relief tiles
// there are baked with the same 10m coast, so they match before and after.
const WEST = {bbox: [-12, 34, 16, 46], url: 'data/world/west.topo.json', k: 2.5};
let WEST_ST = null;
function boxRing(B){
  const [a, c, e, d] = B, pts = [], N = 48;
  for (let i = 0; i <= N; i++) pts.push([a + (e - a) * i / N, c]);
  for (let i = 1; i <= N / 2; i++) pts.push([e, c + (d - c) * i / (N / 2)]);
  for (let i = 1; i <= N; i++) pts.push([e - (e - a) * i / N, d]);
  for (let i = 1; i < N / 2; i++) pts.push([a, d - (d - c) * i / (N / 2)]);
  return pts;
}
async function loadWest(){
  WEST_ST = 'loading';
  try {
    const t = await getJSON(WEST.url), land = rewindAll(d3.feature(t, t.objects.land));
    const P0 = PL || projection, ring = 'M' + boxRing(WEST.bbox).map(q => P0(q).map(v => v.toFixed(2)).join(',')).join('L') + 'Z';
    svg.select('defs').append('clipPath').attr('id', 'westout').attr('clipPathUnits', 'userSpaceOnUse')
      .append('path').attr('clip-rule', 'evenodd').attr('d', 'M-1e6,-1e6H1e6V1e6H-1e6Z' + ring);
    gLand.selectAll(':scope > path.land, :scope > path.coast').attr('clip-path', 'url(#westout)');
    const g = gLand.insert('g', ':scope > path.lake').attr('class', 'region r-west');
    g.append('path').datum(land).attr('class', 'land');
    g.append('path').datum(coastOf(land, [WEST.bbox])).attr('class', 'coast');
    g.selectAll('path').attr('d', pathL || path);
    WEST_ST = 'ok'; document.body.dataset.west = 'ok';
  } catch (e){ WEST_ST = null; console.warn('west coast', e); }
}
const RIVERS = {}, LAKES = {};

function rewind(f){
  const g = f.geometry; if (!g) return f;
  const fix = poly => d3.geoArea({type:'Polygon', coordinates:poly}) > 2*Math.PI ? poly.map(r => r.slice().reverse()) : poly;
  if (g.type === 'Polygon') g.coordinates = fix(g.coordinates);
  if (g.type === 'MultiPolygon') g.coordinates = g.coordinates.map(fix);
  return f;
}
const rewindAll = fc => { (fc.features || [fc]).forEach(rewind); return fc; };
// rivers and lakes come quantized (~200-370 m steps), which shows as stair steps when zoomed in close: two rounds of
// Chaikin corner cutting, done once at load, give them a natural curve (line ends stay put; rings stay closed)
function chaikin(pts, closed, n = 2){
  for (let r = 0; r < n && pts.length > 2; r++){
    const out = closed ? [] : [pts[0]], m = pts.length - (closed ? 1 : 0);
    for (let i = 0; i < m - (closed ? 0 : 1); i++){
      const a = pts[i], b = pts[(i + 1) % m];
      out.push([a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25], [a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75]);
    }
    if (closed) out.push(out[0]); else out.push(pts[pts.length - 1]);
    pts = out;
  }
  return pts;
}
function smoothGeo(fc){
  (fc.features || [fc]).forEach(f => { const g = f.geometry; if (!g) return;
    if (g.type === 'LineString') g.coordinates = chaikin(g.coordinates, false);
    else if (g.type === 'MultiLineString') g.coordinates = g.coordinates.map(l => chaikin(l, false));
    else if (g.type === 'Polygon') g.coordinates = g.coordinates.map(r => chaikin(r, true));
    else if (g.type === 'MultiPolygon') g.coordinates = g.coordinates.map(P => P.map(r => chaikin(r, true))); });
  return fc;
}
// the great rivers of the story draw a little heavier than their tributaries
const MAJOR_RIVER = /^(Nile|Euphrates|Tigris|Jordan|Shatt al Arab|Karkheh|Kızılırmak \(Halys\)|Amu\s+Darya|Syr Darya|Helmand|Indus|Danube|Mississippi|Missouri|St. Lawrence|Amazonas|Paraná|Orinoco)$/;
const riverClass = d => 'river' + (d.properties && d.properties.src === 'approx' ? ' approx' : '') + (d.properties && MAJOR_RIVER.test(d.properties.name || '') ? ' major' : '');
function size(){ const r = $('vp').getBoundingClientRect(); return [r.width, r.height]; }

function fit(){
  const [w,h] = size();
  projection.fitExtent([[6,6],[w-6,h-6]], VIEW);
  if (!PL && w > 20 && h > 20){ PL = d3.geoConicConformal().parallels(projection.parallels()).rotate(projection.rotate()).scale(projection.scale()).translate(projection.translate()); pathL = d3.geoPath(PL); }
  if (PL){ const sg = projection.scale() / PL.scale(), [pt0, pt1] = projection.translate(), [lt0, lt1] = PL.translate();
  const xf = sg === 1 && pt0 === lt0 && pt1 === lt1 ? null : `translate(${pt0 - sg * lt0},${pt1 - sg * lt1}) scale(${sg})`;
  gLand.attr('transform', xf); }
  svg.attr('viewBox', `0 0 ${w} ${h}`);
  // pan as far as the world map goes (data/world.json "bounds"); zoom out until it fits the screen
  const [W, S, E, N] = WORLD.bounds, a = projection([W, N]), b = projection([E, N]), c = projection([W, S]), d = projection([E, S]), m = projection([(W + E) / 2, S]);
  const x0 = Math.max(a[0], c[0]), y0 = Math.min(a[1], b[1]), x1 = Math.min(b[0], d[0]), y1 = m[1];
  if (RELIEF){ RELIEF_KEY = ''; updateRelief(); }
  VPS = null;
  zoom.extent([[0,0],[w,h]]).translateExtent([[x0, y0], [x1, y1]]).scaleExtent([Math.max(.2, Math.min(1, Math.max(w / (x1 - x0), h / (y1 - y0)))), WORLD.maxZoom || 160]);
  redraw(); scaleBarSoon();
}
// ---------- shaded relief: a tile pyramid in the map's own projection, under every vector layer ----------
// data/terrain.json (build/terrain/render_tiles.py) describes a grid at projection scale 1 / translate 0: level n has
// tiles of S0/2^n raw units, each a P-px WebP with a 1-px bleed. The coarse levels cover the whole world map, the
// deeper ones only the places the story is told (Levant, Judah ...). On every zoom/pan only the tiles on screen at the
// sharpness the screen needs are loaded (plus the coarsest level that already covers the view, so nothing is ever
// blank), so the first load costs a handful of small tiles. ?terrain=0 turns it off.
const TERRAIN_ON = new URLSearchParams(location.search).get('terrain') !== '0';
let RELIEF = null, RELIEF_KEY = '', reliefRaf = 0;
const gRelief = gLand.append('g').attr('class', 'reliefs');
function addRelief(cfg){
  if (!cfg || !TERRAIN_ON || !cfg.grid || !cfg.levels) return;
  cfg.levels.forEach(L => { L.has = new Set(L.tiles.map(t => t[0] + '_' + t[1])); });
  RELIEF = cfg; document.body.classList.add('terrain'); $('tcredit').hidden = false;   // tiles come with fit()
}
// which tiles the view needs now: [{n, i, j, key}], coarse first
// the map's size for the per-frame relief pass, kept from fit() / a ResizeObserver so a zoom frame does not force a layout
let VPS = null;
if (window.ResizeObserver) new ResizeObserver(() => { VPS = null; }).observe($('vp'));
function reliefTiles(){
  const G = RELIEF.grid, [w, h] = VPS || (VPS = size()), k = projection.scale(), [tx, ty] = projection.translate();
  if (!w || !h) return [];
  const rx = sx => ((sx - TR.x) / TR.k - tx) / k, ry = sy => ((sy - TR.y) / TR.k - ty) / k;
  const x0 = rx(0), x1 = rx(w), y0 = ry(0), y1 = ry(h);
  const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
  const max = RELIEF.levels.length - 1;
  const want = Math.max(0, Math.min(max, Math.ceil(Math.log2(k * TR.k * dpr * .8 * G.S0 / G.P))));
  const span = n => { const S = G.S0 / 2 ** n; return [Math.floor((x0 - G.X0) / S), Math.floor((x1 - G.X0) / S), Math.floor((y0 - G.Y0) / S), Math.floor((y1 - G.Y0) / S)]; };
  // the deepest level <= want whose tiles cover the whole view is the floor; draw from it up to want
  let floor = 0;
  for (let n = want; n >= 0; n--){
    const [a, b, c, d] = span(n), L = RELIEF.levels[n]; let all = true;
    for (let i = a; i <= b && all; i++) for (let j = c; j <= d; j++) if (!L.has.has(i + '_' + j)){ all = false; break; }
    if (all){ floor = n; break; }
  }
  const out = [];
  for (let n = floor; n <= want; n++){
    const [a, b, c, d] = span(n), L = RELIEF.levels[n];
    for (let i = a; i <= b; i++) for (let j = c; j <= d; j++) if (L.has.has(i + '_' + j)) out.push({n, i, j, key: n + '/' + i + '_' + j});
  }
  return out;
}
function placeRelief(){
  if (!RELIEF) return;
  const P0 = PL || projection, G = RELIEF.grid, k = P0.scale(), [tx, ty] = P0.translate(), b = G.bleed || 0;
  gRelief.selectAll('image.relief:not([x])').each(function(d){
    const S = G.S0 / 2 ** d.n, px = S / G.P;
    this.setAttribute('x', tx + k * (G.X0 + d.i * S - b * px)); this.setAttribute('y', ty + k * (G.Y0 + d.j * S - b * px));
    this.setAttribute('width', k * (S + 2 * b * px)); this.setAttribute('height', k * (S + 2 * b * px));
  });
}
function updateRelief(){
  reliefRaf = 0;
  if (!RELIEF) return;
  const T = reliefTiles(), key = T.map(t => t.key).join(' ');
  if (key === RELIEF_KEY) return;
  RELIEF_KEY = key;
  // tiles that leave stay underneath until the new ones have loaded, so zooming never flashes blank
  gRelief.selectAll('image.relief').data(T, d => d.key).join(
    en => en.append('image').attr('class', 'relief').attr('preserveAspectRatio', 'none').attr('data-k', d => d.key)
      .on('load', function(){ this.classList.add('ok'); reliefSweep(); mapReady(); })
      .attr('href', d => RELIEF.src.replace('{n}', d.n).replace('{i}', d.i).replace('{j}', d.j)),
    up => up.each(function(){ this.classList.remove('old'); }),
    ex => ex.each(function(){ this.classList.add('old'); this.parentNode.insertBefore(this, this.parentNode.firstChild); }))
    .order();
  placeRelief();
  clearTimeout(updateRelief.t); updateRelief.t = setTimeout(() => reliefSweep(true), 2500);
  reliefSweep();
}
// the first-load card (#maploading) leaves once the land is drawn and a relief tile has arrived (or after 4 s at most)
let MAP_READY = false;
setTimeout(() => mapReady(), 12000);   // never left up if something failed to load
function mapReady(){
  if (MAP_READY) return; MAP_READY = true;
  const el = $('maploading'); if (!el) return;
  el.classList.add('done'); setTimeout(() => el.remove(), 700);
}
function reliefSweep(force){
  const g = gRelief.node();
  if (force || !g.querySelector('image.relief:not(.old):not(.ok)')) g.querySelectorAll('image.relief.old').forEach(e => e.remove());
}
const reliefSoon = () => { if (!reliefRaf) reliefRaf = requestAnimationFrame(() => { regionsCheck(); updateRelief(); }); };
function reliefFor(s){ if (RELIEF) reliefSoon(); ((s && s.regions) || []).forEach(loadRegion); }
let LAND_DRAWN = false;
function redraw(){
  // land paths only once (later fits move them with gLand's transform); zones, routes and effects every time
  if (!LAND_DRAWN && pathL){ gLand.selectAll('path:not(.nogeo)').attr('d', pathL); LAND_DRAWN = true; }
  if (landClip.datum()) landClip.attr('d', path);   // redrawn, not moved: a moved clip is not always repainted
  [gZones, gFx, gLines].forEach(g => g.selectAll('path:not(.nogeo)').attr('d', path));
  scaleMarks();
}
// rank 1 always, rank 2 from zoom 2, rank 3 from zoom 4.5; highlighted objects always
const showAt = (r, t) => r === 1 ? 0 : r === 2 ? 2 : (t === 'city' || t === 'site') ? 4.5 : 7;
function scaleMarks(){
  // plain DOM writes, and only when a value changes: this runs on every frame of a zoom
  const inv = `scale(${1/K})`;
  const at = pt => { const p = projection(pt); return `translate(${TR.x + TR.k * p[0]},${TR.y + TR.k * p[1]})`; };   // screen space
  gPts.selectAll('g.obj').each(function(d){
    const disp = (K >= showAt(d.o.rank, d.o.type) || d.hl) ? '' : 'none';
    if (this.style.display !== disp) this.style.display = disp;
    if (!disp) this.setAttribute('transform', at(d.pt));
  });
  // zone labels keep one font size (CSS) and shrink with a transform around their anchor: a new font size on every
  // frame would make the browser re-shape the text each time
  const zd = K > 9 ? 'none' : '';
  gZones.selectAll('text.zlabel').each(function(d){ const st = this.style; if (st.display !== zd) st.display = zd; if (zd || !d || !d.c) return;
    if (st.fontSize) st.fontSize = ''; if (st.strokeWidth) st.strokeWidth = '';
    const p = projection(d.c); this.setAttribute('transform', `translate(${p[0]},${p[1]}) ${inv} translate(${-p[0]},${-p[1]})`); });
  // the soft edge is for a people without a border; the two kingdoms after the split (c. 930 BC) keep a sharp, dashed edge
  gZones.selectAll('.israel').each(function(){ const f = K < 3 || this.matches('.z-israel, .z-judah') ? null : 'url(#soft)'; if (this.getAttribute('filter') !== f){ if (f) this.setAttribute('filter', f); else this.removeAttribute('filter'); } });
  gKey.selectAll('g.key').attr('transform', d => at(d.pt));
  // route labels stay on screen: a long one near the edge slides in (and shrinks if wider than the map); a battle
  // label near the right edge flips to the left of its marker. Text widths are measured once per label
  const [VW] = VPS || (VPS = size());
  gFxTop.selectAll('g.fxm').each(function(d){
    const p = projection(d.pt); let x = TR.x + TR.k * p[0], sc = '';
    const lab = this.classList.contains('fxlab') ? this.querySelector('text') : this.classList.contains('battle') ? this.querySelector('text.blab') : null;
    if (lab && VW){
      if (!d._w || d._t !== lab.textContent){ d._w = lab.getComputedTextLength() || 0; d._t = lab.textContent; }
      if (this.classList.contains('fxlab')){ const hw = d._w / 2 + 6;
        if (2 * hw > VW){ sc = ` scale(${(VW / (2 * hw)).toFixed(3)})`; x = VW / 2; } else x = Math.min(VW - hw, Math.max(hw, x)); }
      else { const flip = x + 11 + d._w + 6 > VW && x - 11 - d._w > 6; if (lab._flip !== flip){ lab._flip = flip; lab.setAttribute('x', flip ? -11 : 11); lab.style.textAnchor = flip ? 'end' : ''; } }
    }
    this.setAttribute('transform', `translate(${x},${TR.y + TR.k * p[1]})${sc}`);
  });
  root.selectAll('g.fxm').attr('transform', d => { const p = projection(d.pt); return `translate(${p[0]},${p[1]}) ${inv}`; });
  root.selectAll('g.tip').attr('transform', d => { const a = projection(d.a), b = projection(d.b); const ang = Math.atan2(b[1]-a[1], b[0]-a[0]) * 180 / Math.PI; return `translate(${b[0]},${b[1]}) rotate(${ang}) ${inv}`; });
  cullLabels();
}
// ---------- label collision: greedy, on screen boxes; the dot stays, only the text hides ----------
// greedy label collision pass on real screen boxes (zone labels first, then by priority)
// Runs at most every CULL_MS while the map moves (and once more when it stops). All boxes are read first, then
// all classes written, so the browser lays the map out once per pass, not once per label (visibility:hidden keeps
// a label's box, so hidden labels can be measured too).
let cullRaf = 0, cullT = 0, cullLast = 0;
const CULL_MS = 140;
function cullLabels(){
  if (cullRaf) return;
  const wait = CULL_MS - (performance.now() - cullLast);
  clearTimeout(cullT);
  if (wait <= 0) cullRaf = requestAnimationFrame(() => { cullRaf = 0; cullNow(); });
  else cullT = setTimeout(() => { cullRaf = requestAnimationFrame(() => { cullRaf = 0; cullNow(); }); }, wait);
}
function cullNow(){
  cullLast = performance.now();
  const boxes = [], pad = 1, hit = b => boxes.some(q => b.left < q.right - pad && b.right > q.left + pad && b.top < q.bottom - pad && b.bottom > q.top + pad);
  const rect = el => { const r = el && el.getBoundingClientRect(); return r && r.width ? r : null; };
  // read: every candidate label's screen box (no writes in between)
  const hls = [], first = new Set(), objs = [];
  if (PLAY) gPts.selectAll('g.obj.hl').each(function(){ if (this.style.display !== 'none') hls.push([this, rect(this.querySelector('.lab'))]); });
  // zone labels among themselves: the people label (ISRAEL) first; a zone label that would sit on top of
  // another one (PHILISTIA next to ISRAEL when zoomed far out) hides until there is room
  const zl = gZones.selectAll('text.zlabel').nodes().sort((a, b) => b.classList.contains('zl-people') - a.classList.contains('zl-people'))
    .map(t => [t, t.style.display === 'none' || +(getComputedStyle(t).opacity) < .5 ? null : rect(t)]);
  // transition labels (arrows, battles): newest first, they win over map labels
  const fx = [...document.querySelectorAll('#map .fxlab text, #map .battle .blab')].reverse().map(t => [t, rect(t)]);
  const pr = d => d.o.id === openId ? 0 : d.hl ? 1 : KEYSET.has(d.o.id) ? 2 : ((d.o.type === 'city' || d.o.type === 'site') ? 2.5 : 3) + d.o.rank;
  gPts.selectAll('g.obj').each(function(d){ if (this.style.display !== 'none') objs.push([this, d, pr(d)]); });
  objs.sort((a, b) => a[2] - b[2]);
  objs.forEach(x => x.push(rect(x[0].querySelector('.lab'))));
  // the map's edge and the buttons that float over it (explore chip, map key, the hint): a place label that would be
  // cut by the edge or sit under a button hides until there is room (the dot stays)
  const vr = $('vp').getBoundingClientRect(), ui = [];
  if (!PLAY) for (const el of [$('xp'), $('legend'), document.querySelector('#vp .hint'), $('scalebar')]){
    if (!el || el.hidden || el.offsetParent === null || +(getComputedStyle(el).opacity) < .2) continue;
    const r = el.getBoundingClientRect(); if (r.width) ui.push(r);
  }
  const cut = r => r.left < vr.left + 2 || r.right > vr.right - 2 || r.top < vr.top + 2 || r.bottom > vr.bottom - 2;
  // decide, then write
  const W = [];
  // in a film the places the narrator names always keep their labels: they claim their space first
  hls.forEach(([el, r]) => { if (r && !hit(r)){ W.push([el, 'nolab', false]); boxes.push(r); first.add(el); } });
  zl.forEach(([t, r]) => { if (!r){ W.push([t, 'zcull', false]); return; } const c = hit(r); W.push([t, 'zcull', c]); if (!c) boxes.push(r); });
  fx.forEach(([t, r]) => { if (!r){ W.push([t, 'nolabt', false]); return; } const c = hit(r); W.push([t, 'nolabt', c]); if (!c) boxes.push(r); });
  boxes.push(...ui);
  for (const [el, d, , r] of objs){
    if (first.has(el) || !r) continue;
    const c = hit(r) || (d.o.id !== openId && cut(r)); W.push([el, 'nolab', c]); if (!c) boxes.push(r);
  }
  W.forEach(([el, cls, on]) => { if (el.classList.contains(cls) !== on) el.classList.toggle(cls, on); });
}
let TR = {k:1, x:0, y:0};
const zoom = d3.zoom().scaleExtent([1, 160]).on('zoom', e => { TR = e.transform; K = e.transform.k; root.attr('transform', e.transform); scaleMarks(); reliefSoon(); scaleBarSoon(); });
// ---------- scale bar: a round distance (1, 2 or 5 x 10^n km) that fits in about 90 px at the middle of the view ----------
let sbRaf = 0;
const scaleBarSoon = () => { if (!sbRaf) sbRaf = requestAnimationFrame(() => { sbRaf = 0; scaleBar(); }); };
function scaleBar(){
  const bar = $('sbbar'), txt = $('sbtxt'); if (!bar || !projection.invert) return;
  const [w, h] = VPS || (VPS = size()); if (!w) return;
  const inv = (x, y) => projection.invert([(x - TR.x) / TR.k, (y - TR.y) / TR.k]);
  const a = inv(w / 2 - 50, h / 2), b = inv(w / 2 + 50, h / 2); if (!a || !b) return;
  const R = Math.PI / 180, hav = Math.sin((b[1] - a[1]) * R / 2) ** 2 + Math.cos(a[1] * R) * Math.cos(b[1] * R) * Math.sin((b[0] - a[0]) * R / 2) ** 2;
  const kmPx = 2 * 6371 * Math.asin(Math.min(1, Math.sqrt(hav))) / 100; if (!(kmPx > 0)) return;
  const max = 90 * kmPx, p = Math.pow(10, Math.floor(Math.log10(max))), km = [5, 2, 1].map(m => m * p).find(v => v <= max) || p;
  bar.style.width = Math.round(km / kmPx) + 'px';
  const mi = km * 0.621371, mis = mi >= 10 ? Math.round(mi) : mi >= 1 ? +mi.toFixed(1) : +mi.toFixed(2);
  txt.textContent = (km >= 1 ? km.toLocaleString('en') + ' km' : Math.round(km * 1000) + ' m') + ' · ' + mis + ' mi';
}
svg.call(zoom).on('dblclick.zoom', null);
svg.append('defs').html('<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="0.6"/></filter>' +
  '<radialGradient id="ember"><stop offset="0" stop-color="#ffd27a" stop-opacity=".95"/><stop offset=".45" stop-color="#ff7a1a" stop-opacity=".55"/><stop offset="1" stop-color="#c0300c" stop-opacity="0"/></radialGradient>' +
  '<clipPath id="landclip" clipPathUnits="userSpaceOnUse"><path class="lclip"/></clipPath>');
// the area shapes (zones) stop at the coast: their outlines are drawn by hand and often reach a little into the sea.
// The clip is the Near East land in the frozen land projection (PL), moved with the land layer (fit)
const landClip = svg.select('#landclip path');

async function getJSON(u){ if (!cache[u]) cache[u] = fetch(u).then(r => { if (!r.ok) throw new Error(u+' '+r.status); return r.json(); }); return cache[u]; }

let FLY = null;   // the last camera target, so it can be re-centred when the free picture changes
function flyTo(c, k, ms = 900){
  const p = projection(c); FLY = {c, k};
  // in the film the focus sits in the middle of the free picture: below the year (and the picture card, when
  // one sits above), above the subtitles; beside the card when it sits on the right
  const f = filmFree();
  svg.transition().duration(ms).call(zoom.transform, d3.zoomIdentity.translate(f.cx, f.cy).scale(k).translate(-p[0], -p[1]));
}
// the room a picture card takes (or is about to take) in the film: {side: 'a' (above) or 'r' (right), x, y, w, h}
// in #vp pixels, or null. Set at the start of the beat, before the camera moves, so the camera aims beside it.
let VIGSLOT = null;
const VIG_GAP = 10;
// the part of the film picture nothing covers: below the year bar and above the subtitle box (its source chip
// included), and beside the picture card when there is one (below it, or left of it on a wide screen). The
// player controls only show for a moment on a tap, so they do not count. Outside the film: all of it.
// noCard: the free picture without the card (to size the card itself, or the enlarged picture).
function filmFree(noCard){
  const [w, h] = size();
  if (!(CINE && CINE.full)) return {top: 0, bot: h, cy: h / 2, left: 0, right: w, cx: w / 2, w, h};
  const vb = $('vp').getBoundingClientRect(), cy = $('cyear'), cap = $('cap');
  const top = Math.min(h * .2, cy && cy.offsetHeight ? cy.getBoundingClientRect().bottom - vb.top + 6 : Math.min(h * .06, 46));
  let bot = h - 8;
  if (cap && !cap.hidden && cap.parentNode === $('vp')){
    for (const el of [$('capbox')]){ if (el && el.offsetHeight) bot = Math.min(bot, el.getBoundingClientRect().top - vb.top - 6); }
  }
  bot = Math.max(bot, top + h * .45);   // a very long line never squeezes the picture below half the screen
  let top2 = top, left = 0, right = w; const sl = noCard ? null : VIGSLOT;
  if (sl && sl.side === 'a') top2 = Math.min(bot - 60, Math.max(top, sl.y + sl.h + VIG_GAP));
  else if (sl && sl.side === 'r') right = Math.max(w * .4, sl.x - VIG_GAP);
  return {top: top2, bot, cy: (top2 + bot) / 2, left, right, cx: (left + right) / 2, w, h};
}

// ---------- object geometry ----------
function midOf(feat){
  const g = feat.geometry; const lines = g.type === 'LineString' ? [g.coordinates] : g.coordinates;
  const L = lines.slice().sort((a,b) => b.length - a.length)[0]; return L[Math.floor(L.length/2)];
}
function placeObjects(){
  // where.at / where.line / where.river / where.lake / where.zone -> label point + geometry
  OBJS.forEach(o => {
    const w = o.where || {};
    if (w.at) o.pt = w.at;
    else if (w.line) { o.geo = {type:'Feature', geometry:{type:'LineString', coordinates:w.line}}; o.pt = w.line[Math.floor(w.line.length/2)]; }
    else if (w.river && RIVERS[w.river]) { o.geo = RIVERS[w.river]; o.pt = midOf(RIVERS[w.river][0]); }
    else if (w.lake && LAKES[w.lake]) { o.geo = LAKES[w.lake]; o.pt = d3.geoPath().centroid(LAKES[w.lake][0]); }
    else if (w.zone) o.zone = w.zone;
  });
}
// an object with "since" is drawn only from that stop's map on (e.g. sites added with c. 1150 BC)
// an object with "until" (build/objects.py UNTIL) was gone by later chapters: it leaves the maps of stops after that
// year, unless that stop names it (a focus step or a key object), then it is drawn dimmed, as a ruin
let NAMED = null, NAMED_STOP = null;
function stopNamed(){
  if (NAMED_STOP !== STOP){ NAMED_STOP = STOP; NAMED = new Set();
    const walk = v => { if (Array.isArray(v)) v.forEach(walk); else if (v && typeof v === 'object') for (const k in v){ const x = v[k];
      if ((k === 'hl' || k === 'keyObjects') && Array.isArray(x)) x.forEach(i => { if (typeof i === 'string') NAMED.add(i); }); else if (x && typeof x === 'object') walk(x); } };
    walk(STOP); }
  return NAMED;
}
// from 1800 on the small ancient sites (rank 3 'site' markers: tells, caves, ruins) are left off the modern maps too,
// unless the stop names them; modern places carry a since year (build/objects.py)
const gone = o => !!STOP && ((o.until != null && STOP.year > o.until) || (STOP.year >= 1800 && o.type === 'site' && o.rank >= 3 && !(o.since >= 1700)));
const onMap = o => (!o.since || (STOP && STOP.year >= o.since)) && (!gone(o) || stopNamed().has(o.id));
function drawObjects(){
  gLines.selectAll('*').remove(); gPts.selectAll('*').remove();
  // rivers and lakes: wide invisible hit path over the real line
  const lineObjs = OBJS.filter(o => o.geo && onMap(o));
  lineObjs.forEach(o => {
    const feats = Array.isArray(o.geo) ? o.geo : [o.geo];
    const g = gLines.append('g').attr('class', 'lobj t-' + o.type).datum(o);
    if (o.type === 'route') g.selectAll('path.route').data(feats).join('path').attr('class','route');
    g.selectAll('path.glow').data(feats).join('path').attr('class','glow');
    g.selectAll('path.lhit').data(feats).join('path').attr('class','lhit tap').on('click', (e) => { e.stopPropagation(); openObj(o.id); });
  });
  // area labels (regions, seas, peoples, rivers) underneath, so city and site dots always win the tap
  const top = t => (t === 'city' || t === 'site') ? 1 : 0;
  const pts = OBJS.filter(o => o.pt && onMap(o)).map(o => ({o, pt:o.pt})).sort((a,b) => top(a.o.type) - top(b.o.type));
  const g = gPts.selectAll('g.obj').data(pts, d => d.o.id).join('g').attr('class', d => `obj t-${d.o.type} r-${d.o.rank}` + (gone(d.o) ? ' ruin' : ''));
  const inner = g.append('g').attr('class','inner');
  const pointy = t => t === 'city' || t === 'site';
  inner.append('circle').attr('class','hit tap').attr('r', d => top(d.o.type) ? 15 : 12).on('click', (e, d) => { e.stopPropagation(); openObj(d.o.id); });
  // the film's highlight: a soft pulsing ring around the place the narrator names (shown only on .hl while a film plays)
  inner.filter(d => pointy(d.o.type)).append('circle').attr('class','ring').attr('r', 8);
  // cities: a dot with a light rim; the great cities (rank 1) a ringed dot, the old map sign for a capital
  inner.filter(d => d.o.type === 'city').append('circle').attr('class','dot').attr('r', d => d.o.rank === 1 ? 3.6 : 2.5);
  inner.filter(d => d.o.type === 'city' && d.o.rank === 1).append('circle').attr('class','dotc').attr('r', 1.5);
  inner.filter(d => d.o.type === 'site').append('rect').attr('class','dot').attr('x',-2.2).attr('y',-2.2).attr('width',4.4).attr('height',4.4).attr('transform','rotate(45)');
  inner.append('text').attr('class','lab').attr('x', d => pointy(d.o.type) ? 4.5 : 0).attr('y', d => pointy(d.o.type) ? 3.6 : 3.5)
    .attr('text-anchor', d => pointy(d.o.type) ? 'start' : 'middle').text(d => nameAt(d.o));
  redraw();
}
function setHighlight(ids, ripple){
  const s = new Set(ids || []), was = new Set();
  gPts.selectAll('g.obj').each(d => { if (d.hl) was.add(d.o.id); });
  gPts.selectAll('g.obj').each(d => d.hl = s.has(d.o.id)).classed('hl', d => d.hl);
  // a place the film names now sends out two soft rings once (CSS; not under reduced motion)
  if (ripple && document.body.classList.contains('playing') && !REDUCED())
    gPts.selectAll('g.obj').filter(function(d){ return d.hl && !was.has(d.o.id) && this.querySelector('.ring'); }).select('g.inner').each(function(){
      const g = d3.select(this);
      ['', ' r2'].forEach(c => { const r = g.insert('circle', ':first-child').attr('class', 'ripple' + c).attr('r', 8); setTimeout(() => r.remove(), 1800); });
    });
  gLines.selectAll('g.lobj').classed('hl', o => s.has(o.id));
  const zs = new Set(OBJS.filter(o => s.has(o.id) && o.zone).map(o => o.zone));
  gZones.selectAll('path.zone, path.israel').classed('hl', f => zs.has(f.properties.zone));
  scaleMarks();
}

// ---------- zones (shared era layer) ----------
function centroidOf(features){
  const pick = features.slice().sort((a,b) => (b.properties.certainty==='sure') - (a.properties.certainty==='sure') || d3.geoPath().area(b) - d3.geoPath().area(a))[0];
  return d3.geoPath().centroid(pick);
}
function centroidLonLat(f){ const b = d3.geoBounds(f); return [(b[0][0]+b[1][0])/2, (b[0][1]+b[1][1])/2]; }
const zoneObj = z => OBJ[ERA.zoneObjects[z]];
function drawZones(era){
  gZones.selectAll('*').remove();
  if (!era) return;
  const g = gZones.append('g');
  const feats = era.zones.features;
  const states = feats.filter(f => f.properties.certainty !== 'people');
  const people = feats.filter(f => f.properties.certainty === 'people');
  const open = (e, z) => { e.stopPropagation(); openObj(ERA.zoneObjects[z]); };
  g.selectAll('path.halo').data(states.filter(f => f.properties.certainty === 'unsure')).join('path').attr('class', f => 'halo z-' + f.properties.zone);
  g.selectAll('path.zone').data(states).join('path').attr('class', f => `zone tap ${f.properties.certainty} z-${f.properties.zone}`)
    .on('click', (e, f) => open(e, f.properties.zone));
  // a kingdom drawn on the era map (c. 930 BC: Israel and Judah) keeps the sharp dashed edge the Play gave it
  g.selectAll('path.israel').data(people).join('path').attr('class', f => 'israel tap' + (f.properties.kingdom ? ' kingdom z-' + f.properties.zone : '')).on('click', (e, f) => open(e, f.properties.zone));
  const kingdoms = new Set(people.filter(f => f.properties.kingdom).map(f => f.properties.zone));
  const ids = [...new Set(feats.map(f => f.properties.zone))];
  g.selectAll('text.zlabel').data(ids.map(id => ({id, c: (era.labelAt||{})[id] || centroidOf(feats.filter(f => f.properties.zone === id))}))).join('text')
    .attr('class', d => 'zlabel tap' + (d.id === 'israel' || kingdoms.has(d.id) ? ' zl-people' : '')).text(d => (era.zoneLabels || {})[d.id] || zoneObj(d.id).name.replace(/ \(.*\)/,''))
    .attr('x', d => projection(d.c)[0]).attr('y', d => projection(d.c)[1])
    .on('click', (e, d) => open(e, d.id));
  // generous tap target for the small "people" area
  g.selectAll('circle.zhit').data(people.map(f => ({id:f.properties.zone, c:centroidLonLat(f)}))).join('circle').attr('class','zhit tap')
    .attr('r', 1).on('click', (e, d) => open(e, d.id));
  redrawZones();
}
// zone labels (ISRAEL in the hill country, PHILISTIA on the coast) sit among the sites; a tap on the word
// itself opens its zone even where a site's (larger) tap circle or another zone's tap area reaches under it
// (rivers and roads keep their own taps)
svg.node().addEventListener('click', e => {
  const c = e.target.classList; if (CINE || !c || !(c.contains('hit') || c.contains('zhit') || c.contains('israel') || c.contains('zone'))) return;
  for (const t of gZones.selectAll('text.zlabel').nodes()){
    const r = t.getBoundingClientRect(); if (!r.width || getComputedStyle(t).display === 'none' || +getComputedStyle(t).opacity === 0 || t.classList.contains('gone') || t.classList.contains('zcull')) continue;
    const z = t.__data__ && ERA.zoneObjects[t.__data__.id];
    if (z && e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom){ e.stopPropagation(); e.preventDefault(); openObj(z); return; }
  }
}, true);
function redrawZones(){
  gZones.selectAll('path').attr('d', path);
  gZones.selectAll('text.zlabel').attr('x', d => projection(d.c)[0]).attr('y', d => projection(d.c)[1]);
  gZones.selectAll('circle.zhit').attr('cx', d => projection(d.c)[0]).attr('cy', d => projection(d.c)[1]).attr('r', 12);
}

// ---------- small fact box ----------
const srcList = keys => '<ol>' + keys.map(k => { const s = SRC[k]; if (!s) return ''; const t = esc(s.t); return '<li>' + (s.url ? `<a href="${esc(s.url)}" target="_blank" rel="noopener">${t}</a>` : t) + (s.kind === 'tradition' ? ' ' + badge('tradition') : '') + '</li>'; }).join('') + '</ol>';
// a fact box can carry a newer text for later stops (build/objects.py later): the latest one whose year has come
// the name a place went by at this stop (build/objects.py NAMES: [[from year, name], ...]); the first name otherwise
const nameAt = o => { let n = o.name; (o.names || []).forEach(([y, v]) => { if (STOP && STOP.year >= y) n = v; }); return n; };
function objAt(o){
  const l = (o.later || []).filter(x => STOP && STOP.year >= x.frm).sort((a, b) => b.frm - a.frm)[0], name = nameAt(o);
  const alt = name !== o.name ? [o.name, o.alt].filter(Boolean).join(', ') : o.alt;
  return l ? Object.assign({}, o, {name, alt, desc: l.desc, people: l.people || o.people, src: [...new Set([...(l.src || []), ...(o.src || [])])],
    facts: [...(l.facts || []), ...(o.facts || [])]}) : name !== o.name ? Object.assign({}, o, {name, alt}) : o;
}
function fillSrcDetails(root, keys, extra){
  const d = root && root.querySelector('details.src'); if (!d) return;
  d.innerHTML = `<summary>Sources (${keys.length})</summary>${srcList(keys)}${extra || ''}`;
}
function openObj(id, fly){
  const o = OBJ[id] && objAt(OBJ[id]); if (!o) return;
  openId = id; markExplored(id); if (PLAY && !PLAY.paused) playPause();
  let zoneParts = '';
  if (o.zone && ERA){
    const lab = {sure:'Solid: core well documented', unsure:'Dashed: extent uncertain', people:'Gold: a people, no border'};
    zoneParts = '<div class="area">' + ERA.zones.features.concat(FXZ).filter(f => f.properties.zone === o.zone).map(f => `<span>${esc(lab[f.properties.certainty] || lab.sure)} · ${esc(f.properties.part)}</span>`).join('') + '</div>';
  }
  const stats = [];
  if (o.people) stats.push(`<div class="row"><b>People</b><span>${esc(o.people)}</span></div>`);
  if (o.pop) stats.push(`<div class="row"><b>Population</b><span>${esc(o.pop.v)} ${badge(o.pop.cert)}</span></div>`);
  const allSrc = [...new Set([...(o.src||[]), ...((o.pop||{}).src||[]), ...(o.facts||[]).flatMap(f => f[2])])];
  $('popbody').innerHTML =
    `<div class="pk">${icon(o.type)}<span>${TYPE[o.type]||o.type}</span>${badge(o.cert)}</div>` +
    `<h3 id="pt">${esc(o.name)}</h3>` + (o.alt ? `<div class="alt">Also: ${esc(o.alt)}</div>` : '') +
    `<p class="desc">${esc(o.desc)}</p>` + stats.join('') +
    ((o.facts||[]).length ? '<ul class="claims">' + o.facts.map(f => `<li>${badge(f[1])} ${esc(f[0])}</li>`).join('') + '</ul>' : '') +
    zoneParts +
    `<details class="src"><summary>Sources (${allSrc.length})</summary>${srcList(allSrc)}${o.zone && ERA ? '<p class="cap">'+esc(ERA.note)+'</p>' : ''}</details>`;
  if (!SRC_OK) sourcesReady().then(() => { if (openId === id) fillSrcDetails($('popbody'), allSrc, o.zone && ERA ? '<p class="cap">'+esc(ERA.note)+'</p>' : ''); });
  $('pop').hidden = false; $('pop').scrollTop = 0;
  document.body.classList.add('popopen');
  gPts.selectAll('g.obj').classed('sel', d => d.o.id === id);
  gLines.selectAll('g.lobj').classed('sel', d => d.id === id);
  if (fly && o.pt) flyTo(o.pt, Math.max(K, showAt(o.rank, o.type) + 1.5));
  scaleMarks();
}
function closeObj(){ const was = openId; openId = null; if (was) setTimeout(scaleMarks, 0); $('pop').hidden = true; document.body.classList.remove('popopen'); gPts.selectAll('g.obj').classed('sel', false); gLines.selectAll('g.lobj').classed('sel', false); }
$('popx').onclick = e => { e.stopPropagation(); closeObj(); };
document.addEventListener('click', e => {
  if ($('pop').hidden) return;
  if (e.target.closest('#pop') || e.target.closest('.tap') || e.target.closest('.chip')) return;
  closeObj();
});
addEventListener('keydown', e => { if (e.key === 'Escape') closeObj(); });

// ---------- explore progress: key objects per stop, saved on this device ----------
let KEYSET = new Set(), EXPLORED = new Set();
const xpKey = () => `tlm.explored.${STORY.id}.${STOP.year}`;
function loadExplored(){
  KEYSET = new Set(STOP && STOP.explore ? STOP.explore.key : []);
  try { EXPLORED = new Set(JSON.parse(localStorage.getItem(xpKey()) || '[]').filter(id => KEYSET.has(id))); } catch(e){ EXPLORED = new Set(); }
}
function saveExplored(){ try { localStorage.setItem(xpKey(), JSON.stringify([...EXPLORED])); } catch(e){} }
function markExplored(id){
  if (MODE !== 'stop' || !KEYSET.has(id) || EXPLORED.has(id)) return;
  EXPLORED.add(id); saveExplored(); drawKeys();
  if (steps()[step] && steps()[step].explore) renderChecklist();
}
function keyPt(id){
  const o = OBJ[id]; if (!o) return null;
  if (o.pt) return o.pt;
  if (o.zone && ERA){ const z = Object.keys(ERA.zoneObjects).find(k => ERA.zoneObjects[k] === id); if (z && ERA.labelAt && ERA.labelAt[z]) return ERA.labelAt[z]; }
  return null;
}
function drawKeys(){
  gKey.selectAll('*').remove();
  const show = MODE === 'stop' && !PLAY;
  $('xp').hidden = !show || !KEYSET.size;
  if (!show) return;
  const data = [...KEYSET].map(id => ({id, pt:keyPt(id), done:EXPLORED.has(id)})).filter(d => d.pt);
  const g = gKey.selectAll('g.key').data(data).join('g').attr('class', d => 'key ' + (d.done ? 'done' : 'todo'));
  g.filter(d => !d.done).append('circle').attr('class','ring').attr('r', 9);
  const c = g.filter(d => d.done).append('g').attr('transform','translate(7,-9)');
  c.append('circle').attr('class','chk').attr('r', 5);
  c.append('path').attr('class','chkm nogeo').attr('d','M-2.4 0.2 -0.6 2 2.6 -1.8');
  $('xpn').textContent = `${EXPLORED.size}/${KEYSET.size}`;
  $('xp').classList.toggle('all', EXPLORED.size === KEYSET.size);
  scaleMarks();
}
$('xp').onclick = e => { e.stopPropagation(); showStep(steps().length - 1); };
function renderChecklist(){
  const box = $('evbody').querySelector('.checklist'); if (!box) return;
  box.innerHTML = [...KEYSET].map(id => { const o = OBJ[id], d = EXPLORED.has(id);
    return `<li><button type="button" class="ck${d ? ' done' : ''}" data-o="${id}"><span class="box" aria-hidden="true">${d ? '✓' : ''}</span>${icon(o.type)}<span class="nm">${esc(nameAt(o))}</span><span class="sr">${d ? 'explored' : 'not yet explored'}</span></button></li>`; }).join('');
  box.querySelectorAll('.ck').forEach(b => b.onclick = ev => { ev.stopPropagation(); openObj(b.dataset.o, true); });
  const n = $('evbody').querySelector('.xpcount'); if (n) n.textContent = `${EXPLORED.size}/${KEYSET.size} explored`;
}

// ---------- big fact box: intro -> events -> explore + Play ----------
function steps(){ return STOP ? [{intro:true}, ...STOP.events, {explore:true}] : []; }
const chips = ids => '<div class="chips">' + ids.map(id => OBJ[id] ? `<button type="button" class="chip" data-o="${id}">${icon(OBJ[id].type)}${esc(OBJ[id].name)}</button>` : '').join('') + '</div>';
function showStep(i, fly = true){
  if (MODE !== 'stop') return;
  const S = steps(); if (!S.length) return;
  step = Math.max(0, Math.min(S.length - 1, i));
  const e = S[step], last = step === S.length - 1;
  let h;
  if (e.intro){
    // just arrived here from the previous chapter's Play: one big button straight into this chapter
    const arr = ARRIVE === cur && chapNo(cur);
    h = `<div class="kicker">${esc(STORY.title)} · ${esc(STOP.label)}</div><h2>${esc(STOP.title)}</h2>` +
        (arr ? `<div class="cta arrive"><button type="button" class="play big" id="gonextch" data-part="${cur}" data-how="${posGet(STOP.year) ? 'resume' : 'over'}">Continue to Chapter ${arr} ▶</button></div>` : '') + partList() +
        `<p class="bookline"><button type="button" class="gobook" id="gobook">${BKICO}<span>Open the book: chapters &amp; scenes</span></button></p>` +
        `<p class="lead">${esc(STORY.intro)}</p><p>${esc(tinText())}</p>` +
        (tinBeats() ? `<div class="cta"><button type="button" class="play" id="gostory">${quickBeats() ? `▶ Play Chapter ${chapNo(cur)}` : chapReel() === 'play' ? `▶ Play Chapter ${chapNo(cur)} · ${minShort(playTotal('play'))}` : `▶ Play Chapter ${chapNo(cur)} intro · ${minShort(reelChapters('intro')[0].ms)}`}</button><button type="button" id="goexplore">Explore the map</button></div>` +
            resumeHere('goresume') + chapterList('intro') +
            (STOP.events.length ? `<p class="cap"><button type="button" class="linkish" id="goread">Or read it as fact boxes ›</button></p>` : '')
          : `<div class="cta"><button type="button" class="play" id="gostory">Start the story ›</button><button type="button" id="goexplore">Explore the map</button></div>`) +
        `<div class="sub">Key places and peoples</div>${chips(STOP.keyObjects)}` +
        `<div class="legend2">${badge('attested')} found in ancient evidence · ${badge('disputed')} scholars disagree · ${badge('tradition')} Jewish tradition and the Hebrew Bible</div>`;
  } else if (e.explore && XEND === cur){
    // after the chapter: the map as the narration left it, the checklist, and Continue to the next chapter
    const k = nextOf(), s = k >= 0 ? STORY.stops[k] : null;
    h = `<div class="kicker">Chapter ${chapNo(cur)} · ${esc(STOP.label)} · Explore</div><h2>The map at the end of Chapter ${chapNo(cur)}</h2>` +
        `<p>This is the map as the story left it. Open each key place or people to read its fact box; unexplored ones glow, explored ones get a check.</p>` +
        (s ? `<div class="cta"><button type="button" class="play big" id="xpnext">${s.file ? `Continue to Chapter ${chapNo(k)} ▶` : `Next: ${esc(s.label)} · coming soon ›`}</button></div>`
           : `<div class="bookend"><div class="sub">End of ${esc(STORY.book || 'Book One')}</div><p>You have reached the end of ${esc(STORY.title)} — all ${parts().length} chapters.</p><div class="cta"><button type="button" class="play big" id="xpendbook">Open the book · all ${parts().length} chapters</button><button type="button" id="xpendstart">‹ Back to Chapter 1</button></div></div>`) +
        `<div class="sub xpcount"></div><ul class="checklist"></ul>` +
        `<button type="button" class="linkish" id="xpreset">Reset progress</button>`;
  } else if (e.explore){
    const pl = STOP.play;
    h = `<div class="kicker">${esc(STOP.label)} · Explore</div><h2>Explore ${esc(STOP.label)}</h2>` +
        resumeHere('xpresume') + `<p>${esc(STOP.explore.text)}</p>` +
        `<div class="sub xpcount"></div><ul class="checklist"></ul>` +
        `<button type="button" class="linkish" id="xpreset">Reset progress</button>` +
        (pl ? `<div class="next"><div class="sub">${STOP.transitionOut && STOP.transitionOut.to != null ? 'Next' : 'Book One Finale'}</div>${STOP.transitionOut && STOP.transitionOut.text ? `<p>${esc(STOP.transitionOut.text)}</p>` : ''}` +
              `<button type="button" class="play big" id="playbtn">▶ Play: ${esc(pl.title)}</button><p class="cap">About ${Math.max(1, Math.round(playTotal() / 60000))} minutes, in ${reelChapters('play').length} scenes. ${esc(pl.intro)}</p>` +
              chapterList('play') + '</div>' : '');
  } else {
    h = `<div class="kicker">${esc(e.kicker)} · ${esc(e.date)}</div><h2>${esc(e.title)} ${badge(e.cert)}</h2>` +
        `<p class="lead">${esc(e.text)}</p>` +
        `<div class="why"><div class="sub">What it meant for Israel</div><p>${esc(e.why)}</p></div>` +
        (e.pic ? `<img class="shot" alt="${esc(e.pic.cap || e.pic.alt || '')}" src="${esc(e.pic.src)}" loading="lazy" decoding="async"><p class="cap">${esc(e.pic.cap)}</p>` : '') +
        `<div class="sub">The evidence</div><ul class="claims">` + e.claims.map(c => `<li>${badge(c[1])} ${esc(c[0])}</li>`).join('') + '</ul>' +
        `<div class="sub">On the map</div>${chips(e.objects)}` +
        `<details class="src"><summary>Sources (${e.src.length})</summary>${srcList(e.src)}</details>`;
    if (!SRC_OK){ const keys = e.src, tok = step; sourcesReady().then(() => { if (MODE === 'stop' && step === tok) fillSrcDetails($('evbody'), keys); }); }
  }
  $('evbody').innerHTML = h; $('evbody').scrollTop = 0;
  $('evn').textContent = `${step + 1} / ${S.length}`;
  $('evprev').disabled = step === 0; $('evnext').disabled = last;
  $('evbody').querySelectorAll('.chip').forEach(b => b.onclick = ev => { ev.stopPropagation(); openObj(b.dataset.o, true); });
  if (e.intro){
    $('gostory').onclick = ev => { ev.stopPropagation(); if (!tinBeats()) return showStep(1);
      if (quickBeats()) lenPick(STOP, cur, pick => pick === 'quick' ? chapStart('quick') : chapStart(chapReel()), ev.currentTarget); else chapStart(chapReel()); };
    $('goexplore').onclick = () => showStep(S.length - 1);
    if ($('goread')) $('goread').onclick = () => showStep(1);
    $('gobook').onclick = ev => { ev.stopPropagation(); bkOpen(ev.currentTarget, bkPageOf(cur)); };
  }
  $('evbody').querySelectorAll('[data-reel]').forEach(b => b.onclick = ev => { ev.stopPropagation(); playStart(b.dataset.reel, +b.dataset.b); });
  $('evbody').querySelectorAll('[data-part]').forEach(b => b.onclick = ev => { ev.stopPropagation(); partStart(+b.dataset.part, b.dataset.how); });
  if (e.explore){
    renderChecklist();
    $('xpreset').onclick = ev => { ev.stopPropagation(); EXPLORED.clear(); saveExplored(); drawKeys(); renderChecklist(); };
    // ▶ Play: <scene title> on the Explore step: Quick or Full first when the chapter has a quick version
    // (Quick = the quick reel from its start, Full = the Play part as before)
    if ($('xpnext')) $('xpnext').onclick = ev => { ev.stopPropagation(); storyNext(ev.currentTarget); };
    if ($('xpendbook')) $('xpendbook').onclick = ev => { ev.stopPropagation(); bkOpen(ev.currentTarget, 0); };
    if ($('xpendstart')) $('xpendstart').onclick = ev => { ev.stopPropagation(); const ps = parts(); if (ps.length) go(ps[0].k); };
    if ($('playbtn')) $('playbtn').onclick = ev => { ev.stopPropagation(); if (quickBeats()) lenPick(STOP, cur, w => w === 'quick' ? chapStart('quick') : playStart('play'), ev.currentTarget); else playStart(); };
  }
  closeObj();
  setHighlight(e.intro ? STOP.keyObjects : e.explore ? [] : e.hl);
  if (fly) { if (e.intro || e.explore) flyTo([35.6, 33.2], e.explore ? 3.2 : 1.6); else flyTo(e.focus.c, e.focus.k); }
}
$('evprev').onclick = () => showStep(step - 1);
$('evnext').onclick = () => showStep(step + 1);

// ---------- narrated films ("reels"): the opening film of a stop (transitionIn.beats) and Play ----------
// transitionIn is either a plain string (older stops) or {text, beats}; beats run like Play's.
const tinText = () => !STOP ? '' : typeof STOP.transitionIn === 'string' ? STOP.transitionIn : (STOP.transitionIn && STOP.transitionIn.text) || '';
const tinBeats = () => STOP && STOP.transitionIn && typeof STOP.transitionIn === 'object' && STOP.transitionIn.beats && STOP.transitionIn.beats.length ? STOP.transitionIn.beats : null;
// a third reel, 'quick': the whole chapter in about two minutes (STOP.quick.beats, only Chapter 1 so far). It is offered
// next to the full film when a chapter starts (lenPick), and opens directly with ?ch=1&quick=1.
const quickBeats = () => STOP && STOP.quick && STOP.quick.beats && STOP.quick.beats.length ? STOP.quick.beats : null;
const recapBeats = () => STOP && STOP.recap && STOP.recap.beats && STOP.recap.beats.length ? STOP.recap.beats : null;
let SITE_INTRO = null, PRELUDE = null;
const reelBeats = r => r === 'siteintro' ? (SITE_INTRO && SITE_INTRO.beats || null) : r === 'prelude' ? (PRELUDE && PRELUDE.beats || null) : r === 'intro' ? tinBeats() : r === 'quick' ? quickBeats() : r === 'recap' ? recapBeats() : STOP && STOP.play ? STOP.play.beats : null;
const reelAmbient = r => r === 'intro' ? (STOP.transitionIn.ambient || null) : r === 'quick' ? (STOP.quick.ambient || null) : r === 'recap' ? (STOP.recap.ambient || null) : (STOP.play.ambient || null);
const minsOf = ms => ms < 90000 ? 'about ' + Math.max(1, Math.round(ms / 60000)) + ' minute' : 'about ' + Math.round(ms / 60000) + ' minutes';
// chapters: a beat with "chapter" opens one; each runs to the next. ms = planned length at 1x.
function reelChapters(r){
  const bs = reelBeats(r) || [], out = [];
  bs.forEach((b, i) => { if (b.chapter || !out.length) out.push({title: b.chapter || '', i, ms: 0}); out[out.length - 1].ms += beatPlan(b); });
  out.forEach((c, k) => { c.end = k + 1 < out.length ? out[k + 1].i : bs.length; c.n = k + 1; });
  return out;
}
const chapterAt = (r, i) => { const cs = reelChapters(r); let c = cs[0]; cs.forEach(x => { if (x.i <= i) c = x; }); return c; };
const mmss = ms => { const s = Math.round(ms / 1000); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); };
// resume: the line to come back to, per stop and film, on this device (tlm.resume.<story>.<year>.<reel> = beat index;
// older versions stored the first beat of the scene there, which still works)
const resumeKey = (r, y = STOP && STOP.year) => `tlm.resume.${STORY && STORY.id}.${y}.${r}`;
function resumeGet(r){ try { const v = +localStorage.getItem(resumeKey(r)); const bs = reelBeats(r); return v > 0 && bs && v < bs.length ? v : 0; } catch(e){ return 0; } }
function resumeSet(r, i){ try { i > 0 ? localStorage.setItem(resumeKey(r), String(i)) : localStorage.removeItem(resumeKey(r)); } catch(e){} }
// the place in a whole chapter (stop) to come back to: tlm.pos.<story>.<year> = {r: reel, i: line, t: ms into the chapter}.
// Saved at every line while a film plays (so leaving, pausing or closing the page keeps it), cleared when the chapter ends.
const posKey = y => `tlm.pos.${STORY && STORY.id}.${y}`;
function posGet(y){
  let p = null;
  try { p = JSON.parse(localStorage.getItem(posKey(y)) || 'null'); } catch(e){ p = null; }
  if (p && !((p.r === 'intro' || p.r === 'play') && Number.isInteger(p.i) && p.i >= 0 && p.t >= 0)) p = null;
  const here = STOP && STOP.year === y;
  if (p && here){ const bs = reelBeats(p.r); if (!bs || p.i >= bs.length) p = null; }
  // progress saved before tlm.pos existed: the old per-film keys
  if (!p && here){ const ip = resumeGet('play'), ii = resumeGet('intro'); if (ip) p = {r: 'play', i: ip, t: posMs('play', ip)}; else if (ii) p = {r: 'intro', i: ii, t: posMs('intro', ii)}; }
  return p;
}
const posMs = (r, i) => (r === 'play' && tinBeats() ? playTotal('intro') : 0) + (reelBeats(r) || []).slice(0, i).reduce((s, b) => s + beatPlan(b), 0);
function posSet(r, i){ if (!STOP) return; try { localStorage.setItem(posKey(STOP.year), JSON.stringify({r, i, t: Math.round(posMs(r, i))})); } catch(e){} }
function posClear(y){ try { localStorage.removeItem(posKey(y)); ['intro', 'play'].forEach(r => localStorage.removeItem(resumeKey(r, y))); } catch(e){} }
const chapNo = k => parts().findIndex(x => x.k === k) + 1;
// "Resume" near the top of the stop's panel (under Watch the opening, and on the Explore step), with a small Start over
function resumeHere(id){
  const p = STOP && posGet(STOP.year); if (!p) return '';
  const sc = chapterAt(p.r, p.i), n = chapNo(cur);
  return `<div class="resumebox"><button type="button" class="resume" id="${id}" data-part="${cur}" data-how="resume">▶ Resume${n ? ' Chapter ' + n : ''} at ${mmss(p.t)}${sc && sc.title ? ' · ' + esc(sc.title) : ''}</button>` +
    `<button type="button" class="linkish over" data-part="${cur}" data-how="over">Start over</button></div>`;
}
function chapterList(r){
  const cs = reelChapters(r); if (cs.length < 2) return '';
  return `<div class="sub">Scenes</div><ol class="chlist">` + cs.map(c => `<li><button type="button" class="chb" data-reel="${r}" data-b="${c.i}"><span class="cn">${c.n}</span><span class="ct">${esc(c.title)}</span><span class="cm">${mmss(c.ms)}</span></button></li>`).join('') + '</ol>';
}
// parts: every built stop is one chapter of the book (shown as Chapter 1 = 1207 BC, Chapter 2 = c. 1150 BC, ...;
// in the code they are still "parts", and the chapter strip inside a film shows "scenes").
// The intro step lists them, so a part can be started directly; a part counts as watched on this
// device once its opening film or its Play has run to the end (localStorage tlm.done.<story>.<year>).
const doneKey = y => `tlm.done.${STORY && STORY.id}.${y}`;
const partDone = y => { try { return localStorage.getItem(doneKey(y)) === '1'; } catch(e){ return false; } };
// scenes watched: tlm.seen.<story>.<year> = ["play:30", ...] (reel and first beat of each scene). A scene counts
// once its last line has played or been passed; the book ticks it, and ticks the chapter when all are done.
const seenKey = y => `tlm.seen.${STORY && STORY.id}.${y}`;
function seenGet(y){ try { const a = JSON.parse(localStorage.getItem(seenKey(y)) || '[]'); return new Set(Array.isArray(a) ? a : []); } catch(e){ return new Set(); } }
function seenMark(i){
  // every scene of the running film that ends before beat i (all of them when i is past the end)
  if (!PLAY || !STOP || !PLAY.beats) return;
  const bs = PLAY.beats, have = seenGet(STOP.year), n0 = have.size; let st = 0;
  for (let j = 1; j <= bs.length; j++){ if (j === bs.length || bs[j].chapter){ if (j <= i) have.add(PLAY.reel + ':' + st); st = j; } }
  if (have.size !== n0) try { localStorage.setItem(seenKey(STOP.year), JSON.stringify([...have])); } catch(e){}
}
function partSet(){ try { if (STOP){ localStorage.setItem(doneKey(STOP.year), '1'); localStorage.setItem(doneAtKey(STOP.year), String(Date.now())); } } catch(e){} }
const parts = () => STORY.stops.map((s, k) => ({s, k})).filter(x => x.s.file);
function partList(){
  const ps = parts(); if (ps.length < 2) return '';
  const here = ps.findIndex(x => x.k === cur), nx = ps[here + 1];
  // the next part is preloaded after first paint, so a later tap can start its film at once
  if (nx) setTimeout(() => { getJSON(nx.s.file).catch(() => {}); getJSON(nx.s.era).catch(() => {}); }, 2500);
  return `<div class="sub">Chapters</div><ol class="plist parts">` + ps.map((x, n) => {
    const me = x.k === cur, pos = posGet(x.s.year), next = !pos && nx && x.k === nx.k && partDone(STOP.year);
    // a chapter that was started but not finished: Resume (with the time), and a small Start over under it
    const tag = pos ? `Resume ▶ (${mmss(pos.t)})` : me ? 'You are here' : next ? 'Continue ▶' : partDone(x.s.year) ? '✓ Watched' : 'Start ▶';
    return `<li><button type="button" class="chb part${me && !pos ? ' here' : ''}${next || pos ? ' gonext' : ''}" data-part="${x.k}"${pos ? ' data-how="resume"' : ''}${me ? ' aria-current="true"' : ''}>` +
      `<span class="cn">${n + 1}</span><span class="ct"><b>Chapter ${n + 1}</b> · ${esc(x.s.label)} · ${esc(x.s.title)}</span><span class="cm">${tag}</span></button>` +
      (pos ? `<button type="button" class="linkish over" data-part="${x.k}" data-how="over">Start over</button>` : '') + '</li>'; }).join('') + '</ol>';
}
// start a part's opening film; another part first opens its stop (inside the tap, so sound and full screen are allowed).
// how: 'resume' continues at the saved line (map rebuilt to that moment), 'over' forgets the saved place and starts again
async function partStart(k, how, pick){
  const y = STORY.stops[k] && STORY.stops[k].year;
  const here = k === cur && MODE === 'stop';
  let p = how === 'resume' ? posGet(y) : null;
  if (here && !p && how !== 'over') return; // 'You are here'
  // a chapter with a quick version, started from the beginning: Quick or Full first (the choice is the tap that starts it)
  if (!pick && !p){ const d = await stopData(k); if (d && d.quick && d.quick.beats && d.quick.beats.length) return lenPick(d, k, w => partStart(k, how, w)); }
  if (how === 'over') posClear(y);
  sndEnsure(); enterCine();
  if (!here){ await go(k); $('cyear').textContent = $('pill').textContent; if (how === 'resume') p = posGet(y); }
  if (MODE !== 'stop') return exitCine();
  if (pick === 'quick' && quickBeats()) chapStart('quick');
  else if (p && reelBeats(p.r)) playStart(p.r, p.i);
  else if (tinBeats()) chapStart(chapReel()); else exitCine();
}
const stopData = k => { const s = STORY.stops[k]; return s && s.file ? getJSON(s.file).catch(() => null) : Promise.resolve(null); };
// Quick or Full: a small card before a chapter's film starts, for chapters that have a quick version (d.quick).
// cb('quick' | 'full') runs inside the viewer's tap, so sound and full screen are allowed. ✕, Esc or a tap beside it cancel.
const LP = {open: false, from: null};
function lenPick(d, k, cb, from){
  const n = chapNo(k), qms = (d.quick.beats || []).reduce((s, b) => s + beatPlan(b), 0);
  const tin = d.transitionIn && typeof d.transitionIn === 'object' && d.transitionIn.beats ? d.transitionIn.beats : [];
  const fullBeats = (SKIPI && d.play ? [] : tin).concat(d.play ? d.play.beats : []);
  const fms = fullBeats.reduce((s, b) => s + beatPlan(b), 0);
  const el = $('lenpick');
  el.innerHTML = `<button type="button" class="x lpx" id="lpx" aria-label="Close">✕</button><div class="k">Chapter ${n} · ${esc(d.label || '')}</div><h2 id="lpt">${esc(d.title || '')}</h2>` +
    `<p class="cap">How much time do you have?</p><div class="lpbtns">` +
    `<button type="button" class="play lpq" id="lpquick"><b>⚡ Quick</b><span>${mmss(qms)} min</span><small>Only the big events. Same map, same sources.</small></button>` +
    `<button type="button" class="lpf" id="lpfull"><b>▶ Full chapter</b><span>${mmss(fms)} min</span><small>Every scene, with all the details.</small></button></div>` +
    (d.recap && d.recap.beats && d.recap.beats.length ? `<label class="lprecap"><input type="checkbox" id="lprecap" data-recaps${RECAPS ? ' checked' : ''}> Play “The story so far” recap <small>${mmss(d.recap.beats.reduce((s, b) => s + beatPlan(b), 0))} min</small></label>` : '');
  if ($('lprecap')) $('lprecap').onchange = e => { e.stopPropagation(); setRecaps(e.target.checked); };
  LP.open = true; LP.from = from || document.activeElement;
  $('lpwrap').hidden = false; document.body.classList.add('lpopen');
  const go_ = w => e => { e.stopPropagation(); lenClose(true); cb(w); };
  $('lpquick').onclick = go_('quick'); $('lpfull').onclick = go_('full');
  $('lpx').onclick = e => { e.stopPropagation(); lenClose(); };
  setTimeout(() => { if (LP.open) $('lpquick').focus({preventScroll: true}); }, 30);
}
function lenClose(picked){
  if (!LP.open) return; LP.open = false; $('lpwrap').hidden = true; document.body.classList.remove('lpopen');
  if (!picked && LP.from && LP.from.focus && LP.from.isConnected) LP.from.focus({preventScroll: true});
}
$('lpback').onclick = e => { e.stopPropagation(); lenClose(); };
$('lpwrap').addEventListener('pointerdown', e => e.stopPropagation());
document.addEventListener('keydown', e => {
  if (!LP.open) return;
  if (e.key === 'Escape'){ e.preventDefault(); lenClose(); }
  else if (e.key === 'Tab'){ const f = [...$('lenpick').querySelectorAll('button, input')]; const i = f.indexOf(document.activeElement); e.preventDefault(); f[(i < 0 ? 0 : i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus(); }
  else if (e.key === ' ' && !(e.target.closest && e.target.closest('button, input'))) e.preventDefault();
  else return;
  e.stopPropagation();
}, true);
// "Skip chapter intros" (default off, remembered): Play chapter, Continue to Chapter N and the book start at the
// story's first scene instead of the chapter's opening narration. Explicit taps on an intro scene still play it.
let SKIPI = false;
try { SKIPI = localStorage.getItem('tlm.skipintro') === 'on'; } catch(e){}
const chapReel = () => tinBeats() && !(SKIPI && STOP && STOP.play) ? 'intro' : 'play';
function setSkipIntro(on){
  SKIPI = !!on; try { localStorage.setItem('tlm.skipintro', SKIPI ? 'on' : 'off'); } catch(e){}
  document.querySelectorAll('input[data-skipintro]').forEach(c => { c.checked = SKIPI; });
  if (MODE === 'stop' && !PLAY && step === 0 && STOP && !$('evbody').contains(document.activeElement)) showStep(0, false);
}
// "The story so far" (STOP.recap, Chapter 2 onward): a short recap of the book so far, played before a chapter's
// opening film or its quick version when the chapter is started from the beginning. It has its own Skip, a
// switch to turn recaps off (default on, remembered; the same switch is on the Quick/Full card, in the film's ⚙
// menu and in the book). Line links, resume and the book's scene taps never play it.
let RECAPS = true;
try { RECAPS = localStorage.getItem('tlm.recaps') !== 'off'; } catch(e){}
const doneAtKey = y => `tlm.doneat.${STORY && STORY.id}.${y}`;
function recapDue(){
  return !!(RECAPS && recapBeats());
}
function setRecaps(on){
  RECAPS = !!on; try { localStorage.setItem('tlm.recaps', RECAPS ? 'on' : 'off'); } catch(e){}
  document.querySelectorAll('input[data-recaps]').forEach(c => { c.checked = RECAPS; });
}
// start a chapter's film from its beginning (reel 'intro', 'play' or 'quick'), with the recap first when it is due
const chapStart = (reel, from = 0) => !from && recapDue() ? playStart('recap', 0, {reel, from}) : playStart(reel, from);
function recapEnd(){ if (!PLAY || PLAY.reel !== 'recap') return; const a = PLAY.after || {reel: chapReel(), from: 0}; playStart(a.reel, a.from || 0); }
// the narrator's voice has its own switch (default on, also with reduced motion); effects are separate
let VOICE = true;
try { VOICE = localStorage.getItem('tlm.voice') !== 'off'; } catch(e){}
const AUD = {};   // Audio objects by file, created during a film only (after the click), the next line preloaded
function audioFor(src){ let a = AUD[src]; if (!a){ a = AUD[src] = new Audio(); a.preload = 'auto'; a.src = src; } return a; }
function preload(b){ if (b && b.audio && VOICE) audioFor(b.audio); }

// ---------- Play: timed transition to the next stop ----------
// A beat runs its steps together (caption, focus, migration, border, battle, year); beats run in order.
let PLAY = null, FXZ = [], YEAR = null;
const shortSrc = k => { const s = SRC[k]; if (!s) return k; const m = s.t.match(/^([^,(.]+?)(?:,| et al\.| &)[^(]*\((\d{4})\)/); if (m) return m[1].trim() + (/ et al\./.test(s.t.slice(0, 40)) ? ' et al.' : '') + ' ' + m[2]; if (s.kind === 'tradition') return 'Hebrew Bible'; return s.t.split(/[.(]/)[0].trim().slice(0, 40); };
const yfmt = (y, c) => (c ? 'c. ' : '') + fmt(Math.round(y));
function setYear(y, approx){ YEAR = y; const t = yfmt(y, approx); $('big').textContent = t; $('pill').textContent = t; $('cyear').textContent = t; }
// ---------- review mode: ?review=1 is still accepted (and remembered), but it adds nothing to the film any more. ----------
// The film has exactly one time counter (in the player, js refCopy: tap copies a link to that moment) and one line marker
// (the '#57' at the end of each subtitle: tap copies a link to that line). The old 'Ch2 · #14 · 3:12' tag above the
// subtitles is gone in every mode.
const mss = ms => { const t = Math.max(0, Math.floor(ms / 1000)); return Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0'); };
try { const q = new URLSearchParams(location.search).get('review'); if (q === '0') localStorage.removeItem('tlm.review'); } catch(e){}
// ---------- Play: one virtual clock, so pause, speed and step all stay in sync ----------
// Timing rules (see build/README.md): the caption line drives the beat. Camera first, then the
// visual events one at a time, then the line must have finished (reading time or audio), then pauseAfter.
const ease = t => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2;
const SIEGE = /\b(siege|falls?|taken|takes?|destroyed|sack(ed)?)\b/i;   // battle labels that mean a city burned or fell
const ANIM = {year:2000, focus:2000, migration:3200, battle:3000, border:3000};
const GAP = 400;
const dur = x => x.duration || ANIM[x.type] || 0;
function anim(ms, fn){ if (!ms || !PLAY || !PLAY.clockOn){ fn(1); return; } const a = {t0:PLAY.clock, ms, fn}; PLAY.anims.push(a); fn(0); }
function at(t, fn){ PLAY.events.push({t, fn}); }
function tick(now){
  if (!PLAY) return;
  const dt = Math.min(100, now - (PLAY.last || now)); PLAY.last = now;
  if (!PLAY.paused && !PLAY.hold && !PLAY.wait) PLAY.clock += dt * SPEED;   // wait: the opener's choice
  audioWatch(now); timeTag();
  const c = PLAY.clock;
  PLAY.anims = PLAY.anims.filter(a => { const f = Math.min(1, Math.max(0, (c - a.t0) / a.ms)); a.fn(ease(f)); return f < 1; });
  if (PLAY.anims.length) scaleMarks();
  for (;;){
    PLAY.events.sort((a, b) => a.t - b.t);
    if (!PLAY.events.length || PLAY.events[0].t > c) break;
    PLAY.events.shift().fn(); if (!PLAY) return;
  }
  if (PLAY.bEnd) $('capbar').style.width = Math.min(100, 100 * (PLAY.clock - PLAY.b0) / (PLAY.bEnd - PLAY.b0)) + '%';
  PLAY.raf = requestAnimationFrame(tick);
}
// watchdog for the narrator's clip: if its time does not move for STALL_MS while the film runs
// (stalled download, the phone paused it, a failed play()), retry once, then skip it
const STALL_MS = 2500;
function audioWatch(now){
  const w = PLAY && PLAY.aw; if (!w || PLAY.audio !== w.a) return;
  if (PLAY.paused || w.a.ended){ w.t = now; return; }
  if (w.a.currentTime !== w.last){ w.last = w.a.currentTime; w.t = now; return; }
  if (now - w.t > STALL_MS){ w.t = now; w.retry(); }
}
function tweenYear(to, ms){
  const from = YEAR == null ? STOP.year : YEAR;
  // 'c.' marks a rounded or running year; modern years (from 1700) are exact, so they never carry it
  anim(ms, f => setYear(from + (to - from) * f, to < 1700 && (from !== to || to !== STOP.year)));
}
// short hops on a regional map: planar lon/lat with a cos(lat) factor is accurate enough
const gDist = (a, b) => Math.hypot((b[0]-a[0]) * Math.cos((a[1]+b[1]) * Math.PI / 360), b[1]-a[1]);
const gLerp = (a, b) => t => [a[0] + (b[0]-a[0]) * t, a[1] + (b[1]-a[1]) * t];
function partial(coords, f){
  const d = []; let tot = 0;
  for (let i = 1; i < coords.length; i++){ d.push(gDist(coords[i-1], coords[i])); tot += d[i-1]; }
  let want = tot * f; const out = [coords[0]];
  for (let i = 1; i < coords.length; i++){
    if (want >= d[i-1]){ out.push(coords[i]); want -= d[i-1]; continue; }
    out.push(gLerp(coords[i-1], coords[i])(want / d[i-1])); break;
  }
  if (out.length < 2) out.push(gLerp(coords[0], coords[1])(0.001));
  return out;
}
const fade = (sel, to, ms) => { const from = +(sel.style('opacity') || 1); anim(ms, f => sel.style('opacity', from + (to - from) * f)); };
// a route drawn as a smooth curve through its points (centripetal Catmull-Rom in lon/lat, ends kept), so marches
// and flights bend like roads instead of zig-zagging between the waypoints
function smoothRoute(c, seg = 10){
  if (!c || c.length < 3) return c;
  const P = [c[0], ...c, c[c.length - 1]], out = [c[0]];
  const d = (a, b) => Math.pow(Math.hypot(b[0] - a[0], b[1] - a[1]) || 1e-6, .5);
  for (let i = 1; i < P.length - 2; i++){
    const [p0, p1, p2, p3] = [P[i - 1], P[i], P[i + 1], P[i + 2]];
    const t1 = d(p0, p1), t2 = t1 + d(p1, p2), t3 = t2 + d(p2, p3);
    for (let k = 1; k <= seg; k++){
      const t = t1 + (t2 - t1) * k / seg, L = (a, b, ta, tb) => [0, 1].map(j => ((tb - t) * a[j] + (t - ta) * b[j]) / (tb - ta));
      const A1 = L(p0, p1, 0, t1), A2 = L(p1, p2, t1, t2), A3 = L(p2, p3, t2, t3), B1 = L(A1, A2, 0, t2), B2 = L(A2, A3, t1, t3);
      out.push(L(B1, B2, t1, t2));
    }
  }
  return out;
}
const SEA = /\b(by sea|sails?|sailed|fleets?|ships?|boats?|voyage)\b/i;   // route labels that mean a sea crossing
const AIR = /\b(by air|airlifts?|airlifted|airstrike|airstrikes|air raid|air raids|airborne|flights?|flew|fly|flying|sorties?|planes?|jets?|paratroop\w*)\b/i;   // route labels that mean an air route
const PLANE_D = 'M10 0 Q7.5 -1.3 3 -1.3 L-2.5 -9.5 L-4.4 -9.5 L-1.6 -1.3 L-6.8 -1.1 L-9.2 -4.2 L-10.4 -4.2 L-8.9 0 L-10.4 4.2 L-9.2 4.2 L-6.8 1.1 L-1.6 1.3 L-4.4 9.5 L-2.5 9.5 L3 1.3 Q7.5 1.3 10 0 Z';
function airArc(c){
  // a 2-point air route bows gently into a classic atlas flight arc; 3+ point paths keep their authored waypoints
  if (!c || c.length !== 2) return c;
  const [a, b] = c, dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy);
  if (d < 0.05) return c;
  let nx = -dy / d, ny = dx / d;
  if (ny < 0){ nx = -nx; ny = -ny; }
  const lift = Math.min(d * 0.13, 3.8);
  return [a, [(a[0] + b[0]) / 2 + nx * lift, (a[1] + b[1]) / 2 + ny * lift], b];
}
function arrow(layer, coords, cls, ms, label, mode){
  const isAir = mode === 'air' || (!mode && AIR.test(label || ''));
  const isSea = !isAir && (mode === 'sea' || (!mode && SEA.test(label || '')));
  coords = smoothRoute(isAir ? airArc(coords) : coords, isAir ? 14 : 10);
  const g = layer.append('g').attr('class', 'arrow ' + cls + (isAir ? ' air' : isSea ? ' sea' : ''));
  const casing = g.append('path').attr('class','casing');     // a soft light edge so the route reads on any relief
  const line = g.append('path').attr('class','shaft');
  const march = g.append('path').attr('class','march');   // marching dots along a finished route (CSS, only while a film plays)
  const tip = g.append('g').attr('class','tip'); tip.append('path').attr('class','nogeo').attr('d','M-11 -7 L3 0 L-11 7 L-8 0 z');
  const head = ms ? g.append('g').attr('class','tip head').datum({a: coords[0], b: coords[1]}) : null;   // a glow that leads the line while it is drawn
  // air routes lead with a vintage-atlas aircraft silhouette and soft contrail; sea crossings with a ship and wake
  if (head && isAir){
    head.append('path').attr('class','contrail nogeo').attr('d','M-4 -4.2 L-22 -4.8 M-4 4.2 L-22 4.8');
    head.append('path').attr('class','ashadow nogeo').attr('d', PLANE_D);
    head.append('path').attr('class','plane nogeo').attr('d', PLANE_D); }
  else if (head && isSea){
    head.append('path').attr('class','wake nogeo').attr('d','M-5 -2 L-19 -7 M-5 2 L-19 7');
    head.append('path').attr('class','hull nogeo').attr('d','M8.5 0 Q5 -3.4 -1 -3.6 L-6 -2.9 L-6 2.9 L-1 3.6 Q5 3.4 8.5 0 Z'); }
  else if (head) head.append('circle').attr('class','nogeo').attr('r', 7);
  const place = (el, d) => { const a = projection(d.a), b = projection(d.b); el.attr('transform', `translate(${b[0]},${b[1]}) rotate(${Math.atan2(b[1]-a[1], b[0]-a[0]) * 180 / Math.PI}) scale(${1/K})`); };
  const set = f => { const c = partial(coords, Math.max(0.001, f)), geo = {type:'Feature', geometry:{type:'LineString', coordinates:c}};
    casing.datum(geo).attr('d', path); line.datum(geo).attr('d', path); if (f >= 1) march.datum(geo).attr('d', path); const d = {a:c[c.length-2], b:c[c.length-1]}; tip.datum(d); place(tip, d);
    if (head){ head.datum(d); place(head, d); head.style('opacity', f >= 1 ? 0 : 1); if (isSea || isAir) tip.style('opacity', f >= 1 ? 1 : 0); } };   // the ship or aircraft hides the arrow tip until it lands
  let lab = null;
  if (label){ lab = gFxTop.append('g').attr('class','fxm fxlab ' + cls).datum({pt: coords[Math.floor(coords.length/2)]}); lab.append('text').attr('y', -7).text(label); }
  if (!ms){ set(1); return; }
  if (lab) lab.style('opacity', 0);
  anim(ms * 0.8, set);
  if (lab) at(PLAY.clock + ms * 0.8, () => fade(lab, 1, ms * 0.2));
}
// a narrated line about one place, or a few places close together, zooms in until they fill a good part of
// the screen: the k in the data is only a minimum. Lines about a whole land, a people, a river or a route keep
// their wide shot. The view always keeps some land around the place (SPAN, in degrees, by kind of place).
const SPAN = o => o.type === 'region' ? 1.3 : o.rank === 1 ? 2.2 : o.rank === 2 ? 1.4 : 0.5;
const placeLike = o => o && o.pt && o.where && o.where.at && (o.type === 'city' || o.type === 'site' || (o.type === 'region' && o.rank >= 3));
function focusView(x){
  const os = (x.hl || []).map(id => OBJ[id]);
  if (!os.length || !os.every(placeLike)) return {c: x.c, k: x.k};
  const [w, h] = size();
  // the free picture: in the film the subtitles cover the bottom and the year the top. The place and its SPAN
  // fill about half of the free height, so the bigger picture shows more of the land around it
  const f = filmFree();
  const aw = (f.right - f.left) * 0.72, ah = Math.max(90, (f.bot - f.top) * (CINE && CINE.full ? 0.5 : 0.62));
  const ps = os.map(o => projection(o.pt)), xs = ps.map(p => p[0]), ys = ps.map(p => p[1]);
  const deg = Math.abs(projection([36, 31.8])[0] - projection([35, 31.8])[0]);
  const m = Math.min(...os.map(SPAN)) * deg;
  const bw = Math.max(m, Math.max(...xs) - Math.min(...xs)), bh = Math.max(m, Math.max(...ys) - Math.min(...ys));
  // labels sit to the right of their dots: keep LABW screen pixels free on the right, and shift the picture to match
  const LABW = 84, k = Math.min(150, (aw - LABW) / bw, ah / bh);
  if (k <= x.k) return {c: x.c, k: x.k};
  return {c: projection.invert([(Math.max(...xs) + Math.min(...xs)) / 2 + LABW / 2 / k, (Math.max(...ys) + Math.min(...ys)) / 2]), k};
}
function flyFocus(x, ms){ const v = focusView(x); flyTo(v.c, v.k, ms); }
const CERTTXT = c => c === 'disputed' ? ' · Disputed' : '';
const STEP = {
  year: (x, ms) => tweenYear(x.to, ms),
  focus: (x, ms) => { setHighlight(x.hl || [], !!ms); PLAY.lastFocus = x; if (ms) flyFocus(x, ms / SPEED); },
  migration: (x, ms) => arrow(gFx, x.path, 'mig' + (x.cert === 'disputed' ? ' unsure' : ''), ms, x.label + CERTTXT(x.cert), x.mode),
  battle: (x, ms) => {
    // the armies' arrows first, then the battle marker
    (x.arrows || []).forEach(a => arrow(gFx, a.path, 'army side-' + a.side + (a.cert === 'disputed' ? ' unsure' : ''), ms * 0.6, a.label, a.mode));
    const mark = () => {
      const g = gFxTop.append('g').attr('class','fxm battle' + (x.cert === 'disputed' ? ' unsure' : '')).datum({pt:x.at});
      if (ms) g.classed('pop', true).append('circle').attr('class','shock').attr('r', 10);
      // a siege or a fallen city smoulders while the film plays: an ember glow and a few smoke puffs (CSS; still under reduced motion)
      if (ms && SIEGE.test(x.label)){ g.classed('siege', true); g.append('circle').attr('class','ember').attr('r', 22).attr('fill','url(#ember)');
        [0, 1, 2].forEach(i => g.append('circle').attr('class','smoke s' + i).attr('r', 5 + i).attr('cx', i * 3 - 3).attr('cy', -4)); }
      g.append('circle').attr('class','pulse').attr('r', 14); g.append('circle').attr('class','core').attr('r', 7);
      g.append('path').attr('class','swords nogeo').attr('d','M-4 -4 4 4 M4 -4 -4 4');
      g.append('text').attr('class','blab').attr('x', 11).attr('y', 4).text(x.label + CERTTXT(x.cert));
      scaleMarks(); if (ms){ const t = g.select('text.blab'); t.style('opacity', 0); fade(t, 1, ms * 0.4); }   // the marker pops (CSS), its label fades in
    };
    if (ms) at(PLAY.clock + ms * 0.6, mark); else mark();
  },
  border: (x, ms) => {
    // one crossfade: old shapes fade while new ones appear
    (x.fade || []).forEach(f => {
      const m = z => z.properties.zone === f.zone && (!f.certainty || z.properties.certainty === f.certainty);
      const els = gZones.selectAll('path.zone, path.israel, path.halo').filter(m).classed('gone', true).style('pointer-events','none');
      ms ? fade(els, .14, ms) : els.style('opacity', .14);
      if (!f.certainty){ const t = gZones.selectAll('text.zlabel').filter(z => z.id === f.zone).classed('gone', true).style('pointer-events','none'); ms ? fade(t, 0, ms) : t.style('opacity', 0); }
    });
    (x.add || []).forEach(a => {
      const ring = a.coords || a.ring; if (!ring) return;   // a malformed shape is skipped rather than stopping the film
      const feat = rewind({type:'Feature', properties:{zone:a.zone, certainty:a.certainty, part: a.part || `Drawn for ${playToLabel()}: extent uncertain`}, geometry:{type:'Polygon', coordinates:[ring]}});
      FXZ.push(feat);
      const g = gZones.select('g');
      const el = a.certainty === 'people' ? g.append('path').attr('class',`israel tap added z-${a.zone}`) : g.append('path').attr('class', `zone tap unsure added z-${a.zone}`);
      el.datum(feat).attr('d', path).on('click', e => { e.stopPropagation(); openObj(ERA.zoneObjects[a.zone]); });
      const t = g.append('text').datum({id:a.zone, c:a.labelAt || d3.geoCentroid(feat)}).attr('class', 'zlabel tap added' + (a.certainty === 'people' ? ' zl-people' : '')).text(a.label || '')
        .on('click', e => { e.stopPropagation(); openObj(ERA.zoneObjects[a.zone]); });
      if (ms && !REDUCED()){
        el.style('opacity', 0); t.style('opacity', 0);
        // sweep a crisp border stroke around the new territory while its fill blooms in (pure stroke-dashoffset, 60fps on phone)
        const len = el.node().getTotalLength ? el.node().getTotalLength() : 0;
        if (len > 1){
          const sw = g.append('path').datum(feat).attr('class', `zone-sweep z-${a.zone}`).attr('d', path)
            .style('stroke-dasharray', `${len} ${len}`).style('stroke-dashoffset', len);
          anim(ms * 0.72, f => sw.style('stroke-dashoffset', len * (1 - f)).style('opacity', f < 0.85 ? 1 : (1 - f) / 0.15));
          at(PLAY.clock + ms * 0.76, () => sw.remove());
        }
        fade(el, 1, ms); at(PLAY.clock + ms * 0.3, () => fade(t, 1, ms * 0.6));
      } else if (ms){ el.style('opacity', 0); t.style('opacity', 0); fade(el, 1, ms); fade(t, 1, ms); }
      redrawZones(); scaleMarks();
    });
  },
  caption: (x, ms) => {
    if (!ms) return;
    capFill(x, PLAY ? lineNo(PLAY.reel, PLAY.i) : '');
    const c = $('cap'); c.classList.remove('in'); void c.offsetWidth; c.classList.add('in');
  }
};
// one subtitle: badge + text + its line number ('#57', tap copies a link to the line), and the source line at the bottom of the same box.
// Subtitles show digits ("display") while the voice reads the words ("text").
const lineNo = (r, i) => (r === 'siteintro' ? 'm' : r === 'prelude' ? 'p' : r === 'intro' ? 'i' : r === 'quick' ? 'q' : r === 'recap' ? 'r' : '') + (i + 1);
function capFill(x, ln){
  $('captext').innerHTML = (badge(x.cert) ? badge(x.cert) + ' ' : '') + esc(x.display || x.text) +
    (ln ? `<button type="button" class="lnum" data-ln="${ln}" aria-label="Copy a link to line ${ln}" title="Copy a link to this line">#${ln}</button>` : '');
  $('capsrc').textContent = x.cert === 'scene' ? 'Scene-setting only: no new facts.' : x.cert === 'frame' ? '' : 'Sources: ' + x.src.map(shortSrc).join('; ') + (x.ref ? ' · ' + x.ref : '');
  $('cap').classList.toggle('frame', x.cert === 'frame');
  $('capsrc').title = x.src.map(k => SRC[k] ? SRC[k].t : k).join('\n');
  $('capsrc').dataset.k = x.cert === 'scene' || x.cert === 'frame' ? '' : x.src.join(' '); $('capsrc').disabled = !$('capsrc').dataset.k;
}
// The film's subtitle box keeps ONE height for the whole chapter: the tallest of its lines (opening and Play), plus one spare line, at this
// width and text size, measured in place (each line is put in, measured, and the real line put back, all before the
// next paint). So the controls above it never move from one line to the next. Again on resize, rotation and text size.
function capFit(){
  const sub = $('capsub'), cap = $('cap'), b = document.body;
  if (!sub) return 0;
  if (!PLAY || !CINE || !STOP || cap.hidden){ sub.style.removeProperty('--caph'); return 0; }
  const tx = $('captext'), sr = $('capsrc');
  const keep = {h: tx.innerHTML, s: sr.textContent, t: sr.title, k: sr.dataset.k, d: sr.disabled, f: cap.classList.contains('frame'), ch: b.classList.contains('choosing'), cc: b.classList.contains('cc-off')};
  b.classList.remove('choosing', 'cc-off'); sub.style.setProperty('--caph', '0px');
  let h = 0;
  (PLAY.reel === 'siteintro' || PLAY.reel === 'prelude' || PLAY.reel === 'quick' || PLAY.reel === 'recap' ? [PLAY.reel] : ['intro', 'play']).forEach(r => (reelBeats(r) || []).forEach((bt, i) => {
    const x = bt.steps.find(y => y.type === 'caption'); if (!x) return;
    capFill(x, lineNo(r, i)); h = Math.max(h, sub.getBoundingClientRect().height);
  }));
  // one spare line, so a long line never fills the box to the brim (the source line keeps its place at the bottom);
  // left out on a very short screen (a phone on its side), where the picture needs the room more
  const lh = parseFloat(getComputedStyle(tx).lineHeight) || 0;
  if (h && innerHeight >= 500 && h + lh <= innerHeight * .3) h += lh;
  tx.innerHTML = keep.h; sr.textContent = keep.s; sr.title = keep.t; sr.dataset.k = keep.k || ''; sr.disabled = keep.d; cap.classList.toggle('frame', keep.f);
  b.classList.toggle('choosing', keep.ch); b.classList.toggle('cc-off', keep.cc);
  sub.style.setProperty('--caph', Math.ceil(h) + 'px');
  return Math.ceil(h);
}
let capFitT = 0;
const capFitSoon = () => { cancelAnimationFrame(capFitT); capFitT = requestAnimationFrame(() => { capFit(); placeChoice(); }); };
addEventListener('resize', capFitSoon);
addEventListener('orientationchange', () => setTimeout(capFitSoon, 250));
addEventListener('tlm:textsize', capFitSoon);
if (document.fonts && document.fonts.ready) document.fonts.ready.then(capFitSoon);
const words = t => t.split(/\s+/).length;
// reading time ~2.5 words per second, at least 2 s (make_data.py writes this as beat.duration)
// with the voice on, a recorded line lasts as long as its audio (audioMs, measured when it was recorded)
const lineMs = b => { if (VOICE && b.audio && b.audioMs) return b.audioMs; const c = b.steps.find(x => x.type === 'caption'); return b.duration || Math.max(2000, Math.round(words(c ? c.text : '') / 2.5 * 1000)); };
const pauseMs = b => b.pauseAfter == null ? 600 : b.pauseAfter;
// the gap after a line: short and natural (pauseAfter, ~0.6 s); with sound on a battle or march may
// stretch it so its effect can swell (sfxHold), but no breathing moment is longer than BREATH_MAX
const BREATH_MAX = 2000;
const breathMs = b => { const h = holdMs(b); return h ? Math.min(BREATH_MAX, Math.max(pauseMs(b), h)) : pauseMs(b); };
const VISUAL = ['migration', 'battle', 'border'];
// planned length of one beat at 1x (without audio)
function beatPlan(b){
  let t = 0; const f = b.steps.find(x => x.type === 'focus'); if (f) t += dur(f) + GAP;
  b.steps.filter(x => VISUAL.includes(x.type)).forEach(x => { t += dur(x) + GAP; });
  return Math.max(lineMs(b), t) + breathMs(b);
}
const playTotal = (r = 'play') => (reelBeats(r) || []).reduce((s, b) => s + beatPlan(b), 0);
function clearFx(){ gFx.selectAll('*').interrupt().remove(); gFxTop.selectAll('*').remove(); FXZ = []; }
function resetMap(){ clearFx(); drawZones(ERA); drawObjects(); }
function applyInstant(i){ PLAY.beats[i].steps.forEach(x => { if (x.type !== 'caption') STEP[x.type](x, 0); }); }
function runBeat(i){
  const specialReel = PLAY.reel === 'siteintro' || PLAY.reel === 'prelude';
  if (!specialReel && PLAY.reel !== 'quick' && PLAY.reel !== 'recap') seenMark(i);
  if (i >= PLAY.beats.length) return PLAY.reel === 'siteintro' ? siteIntroEnd() : PLAY.reel === 'prelude' ? preludeEnd() : PLAY.reel === 'intro' ? introEnd() : PLAY.reel === 'quick' ? quickEnd() : PLAY.reel === 'recap' ? recapEnd() : playEnd();
  const b = PLAY.beats[i], t0 = PLAY.clock;
  PLAY.i = i; PLAY.events = []; PLAY.hold = false; PLAY.wait = false; PLAY.sndUsed = new Set(); hideChoice();
  PLAY.tok = (PLAY.tok || 0) + 1;
  if (PLAY.audio){ PLAY.audio.onended = PLAY.audio.onerror = null; PLAY.audio.pause(); PLAY.audio = null; }
  PLAY.t0 = t0;
  const ch = chapterAt(PLAY.reel, i);
  if (b.chapter || i === PLAY.from){ showChapter(ch, PLAY.reel); }
  // the quick version keeps no resume point of its own (it is short) and leaves the full film's place alone
  if (!specialReel && PLAY.reel !== 'quick' && PLAY.reel !== 'recap'){ resumeSet(PLAY.reel, i); if (i > 0 || PLAY.reel === 'play') posSet(PLAY.reel, i); } drawChapters();
  // sound: last beat's effects fade, the scene's ambient loop continues, everything ducks under the new line
  sndFadeShots(1.5); sndAmbient(ambAt(i)); sndLevel('voice');
  // earlier beats' arrows and markers step back so the new ones read clearly
  gFx.selectAll(':scope > g').classed('old', true); gFxTop.selectAll(':scope > g').classed('old', true);
  // 1) the line starts: caption (and audio), year counter runs alongside
  b.steps.filter(x => x.type === 'caption' || x.type === 'year').forEach(x => { STEP[x.type](x, dur(x) || 1); if (x.type === 'year') sndShot(sfxOf(x)); });
  let audioDone = true;
  if (b.audio && VOICE){ try {
    // tok: a play() aborted by a later seek must not release this line's hold (the same file can be reused)
    audioDone = false; const a = PLAY.audio = audioFor(b.audio), tok = PLAY.tok = (PLAY.tok || 0) + 1; a.currentTime = 0; a.playbackRate = SPEED;
    const done = () => { if (PLAY && PLAY.tok === tok && PLAY.audio === a){ audioDone = true; a.onended = a.onerror = null; PLAY.audio = null; PLAY.aw = null; PLAY.hold = false; sndLevel('fill'); } };
    // a clip that fails, stalls or is stopped by the phone (call, other app) never pauses the film:
    // it is retried once, then skipped and the film goes on with the subtitles on the beat timer
    const skip = () => { if (PLAY && PLAY.tok === tok && PLAY.audio === a){ try { a.pause(); } catch(e){} PLAY.audioSkips = (PLAY.audioSkips || 0) + 1; done(); } };
    const retry = () => { if (!PLAY || PLAY.tok !== tok || PLAY.audio !== a) return; if (PLAY.aw.tries++ >= 1) return skip(); PLAY.aw.t = performance.now();
      if (a.error){ const pos = a.currentTime; a.load(); try { a.currentTime = pos; } catch(e){} } if (!PLAY.paused) a.play().catch(err => { if (!err || err.name !== 'AbortError') skip(); }); };
    PLAY.aw = {a, tok, last: -1, t: performance.now(), tries: 0, retry};
    a.onended = done; a.onerror = retry;
    if (!PLAY.paused) a.play().catch(err => { if (!err || err.name !== 'AbortError') retry(); });
  } catch(e){ audioDone = true; } }
  preload(PLAY.beats[i + 1]);
  // 2) camera moves first, 3) then one visual event at a time
  let t = t0; const f = b.steps.find(x => x.type === 'focus');
  vigReserve(i, b, !f);   // the card's room first, so the camera aims beside it
  if (f){ STEP.focus(f, dur(f)); t += dur(f) + GAP; }
  vigBeat(i, b, f ? t0 + dur(f) * 0.75 : t0 + 250);
  b.steps.filter(x => VISUAL.includes(x.type)).forEach(x => { at(t, () => { STEP[x.type](x, dur(x)); sndShot(sfxOf(x)); }); t += dur(x) + GAP; });
  // 4) wait for the line to finish (reading time, or the audio), 5) then the pause
  const lineEnd = Math.max(t0 + lineMs(b), t);
  // in the pause the effects and ambient rise so the film can breathe; sfxHold lets a battle or march play out
  at(lineEnd, () => { if (!audioDone) PLAY.hold = true; else sndLevel('fill'); });
  // the opener's last line ends on a choice: the film waits until the viewer picks one
  at(lineEnd + 1, () => { if (b.choice && PLAY.reel === 'intro'){ PLAY.wait = true; sndLevel('fill'); showChoice(i); return; }
    const pz = breathMs(b); PLAY.b0 = t0; PLAY.bEnd = PLAY.clock + pz; at(PLAY.clock + pz, () => runBeat(i + 1)); });
  PLAY.b0 = t0; PLAY.bEnd = lineEnd + breathMs(b);
  $('capn').textContent = `${i + 1} / ${PLAY.beats.length}`;
  setPP(true);   // a new beat keeps the idle timer going but does not bring hidden controls back
}
function seek(i){
  // rebuild the state of beats 0..i-1 instantly, then play beat i
  if (!PLAY) return;
  i = Math.max(0, Math.min(PLAY.beats.length - 1, i));
  gZones.selectAll('*').interrupt(); svg.interrupt(); PLAY.anims = []; PLAY.events = [];
  resetMap(); YEAR = STOP.year; PLAY.lastFocus = null; vigHide(true);
  PLAY.clockOn = false; for (let j = 0; j < i; j++) applyInstant(j); PLAY.clockOn = true;
  if (!PLAY.beats[i].steps.some(x => x.type === 'focus') && PLAY.lastFocus){ const f = PLAY.lastFocus; setHighlight(f.hl || []); flyFocus(f, 600); }
  runBeat(i);
}
async function playStart(reel = 'play', from = 0, after = null){
  if (typeof reel !== 'string') reel = 'play';
  ARRIVE = -1; XEND = -1; sndEnsure(); // inside the Play click: the browser allows audio from here on
  // the narrated part runs as a small film: the map grows to fill the screen first
  const film = enterCine();
  if (MODE !== 'stop') await go(liveBefore(cur));
  if (!STOP || !reelBeats(reel)){ exitCine(); return; }
  closeObj();
  await film; if (!CINE) return;
  if (reel === 'play' || reel === 'quick') Object.assign(ERA.zoneObjects, STOP.play.zoneObjects);
  if (PLAY){ cancelAnimationFrame(PLAY.raf); if (PLAY.audio) PLAY.audio.pause(); }
  const beats = reelBeats(reel); from = Math.max(0, Math.min(beats.length - 1, +from || 0));
  PLAY = {reel, beats, from, i: 0, paused: false, clock: 0, clockOn: true, anims: [], events: [], after: reel === 'recap' ? after : null};
  vigHide(true); vigPreload(from);
  document.body.classList.toggle('reel-intro', reel === 'intro'); document.body.classList.toggle('reel-quick', reel === 'quick'); document.body.classList.toggle('reel-recap', reel === 'recap');
  if (reel === 'siteintro') $('cyear').textContent = 'The Long Map';
  else if (reel === 'prelude') $('cyear').textContent = 'Prelude';
  document.body.classList.add('playing'); placeCap(); $('cap').hidden = false; drawKeys();
  if (NARROW()) scrollTo({top:0, behavior:'smooth'});
  $('ev').classList.add('dim');
  resetMap(); YEAR = STOP.year; setHighlight([]);
  buildChapters();
  if (from) seek(from); else runBeat(0);
  capFit(); timeTag(true);
  PLAY.raf = requestAnimationFrame(tick);
}
// the opener's choice, shown over the picture when its last line has been spoken
function showChoice(i){
  // while the choice is up the subtitle, source line, progress bar and chapter strip step aside;
  // the panel sits between the year and the controls, and scrolls if a screen is very short
  document.body.classList.add('choosing'); vigHide();
  const c = $('choice'); c.hidden = false; c.classList.remove('in'); void c.offsetWidth; c.classList.add('in'); wake(); placeChoice();
  const nxt = chapterAt('intro', i + 1);
  $('choicego').textContent = 'Continue the story ›';
  // an opener that ends on its choice (c. 1150 BC): Continue goes straight on into Play
  const intoPlay = i + 1 >= PLAY.beats.length && STOP.play;
  if (i + 1 >= PLAY.beats.length) partSet();
  $('choicesub').textContent = intoPlay ? `Play: ${STOP.play.title} · ${mmss(playTotal())}` : nxt && nxt.i === i + 1 ? `Scene ${nxt.n}: ${nxt.title} · ${mmss(reelChapters('intro').filter(x => x.n >= nxt.n).reduce((s, x) => s + x.ms, 0))}` : '';
  $('choicego').onclick = e => { e.stopPropagation(); if (!PLAY) return; hideChoice(); PLAY.wait = false; if (PLAY.paused) playPause(false);
    if (intoPlay){ resumeSet('intro', 0); playStart('play'); } else runBeat(i + 1); };
  $('choicemap').onclick = e => { e.stopPropagation(); if (!PLAY) return; const r = PLAY.reel; playStop(false); resumeSet(r, i + 1);
    // back to the map before the Play: Resume picks up at the Play's first line
    if (intoPlay) posSet('play', 0); else posSet(r, i + 1); };
  setTimeout(() => { if (!c.hidden) $('choicego').focus({preventScroll: true}); }, 50);
}
function hideChoice(){ const c = $('choice'); if (c) c.hidden = true; document.body.classList.remove('choosing', 'chapend'); }
function placeChoice(){
  const c = $('choice'); if (!c || c.hidden) return;
  const vb = $('vp').getBoundingClientRect(), cap = $('cap'), cy = $('cyear');
  const capTop = !cap.hidden && cap.offsetHeight ? cap.getBoundingClientRect().top : vb.bottom;
  const yb = cy && cy.offsetHeight ? cy.getBoundingClientRect().bottom : vb.top;
  c.style.setProperty('--choice-top', Math.max(8, Math.round(yb - vb.top) + 8) + 'px');
  c.style.setProperty('--choice-bottom', Math.max(8, Math.round(vb.bottom - capTop) + 8) + 'px');
}
// the opening film runs straight on into the chapter's Play (no stop on the map in between); the choice
// 'Stay with the story' / 'Explore the map' comes at the end of the chapter (chapterEnd)
function introEnd(){ resumeSet('intro', 0); if (!STOP.play){ posClear(STOP.year); partSet(); playStop(false); return; } posSet('play', 0); playStart('play'); }
// a chapter card at the start of each chapter, and chapter segments above the film controls
let chapT = 0;
function showChapter(c, r){
  const el = $('chapcard'); if (!c || !c.title) return;
  const n = reelChapters(r).length;
  el.innerHTML = r === 'siteintro' ? `<span class="k">The Long Map · ${mmss(playTotal('siteintro'))} min</span><span class="t">${esc(c.title)}</span>` : r === 'prelude' ? `<span class="k">${esc(STORY.book || 'Book One')} · Prelude · ${mmss(playTotal('prelude'))} min</span><span class="t">${esc(c.title)}</span>` : r === 'recap' ? `<span class="k">Before Chapter ${chapNo(cur)} · ${mmss(playTotal('recap'))} min</span><span class="t">The story so far</span>` : r === 'quick' ? `<span class="k">Quick version · ${mmss(playTotal('quick'))} min</span><span class="t">${esc(STOP.title)}</span>` : `<span class="k">Scene ${c.n} of ${n}</span><span class="t">${esc(c.title)}</span>`;
  el.hidden = false; el.classList.remove('in'); void el.offsetWidth; el.classList.add('in');
  clearTimeout(chapT); chapT = setTimeout(() => { el.hidden = true; }, 3600);
}
function buildChapters(){
  const box = $('capch'), cs = reelChapters(PLAY.reel), tot = cs.reduce((s, c) => s + c.ms, 0);
  box.hidden = cs.length < 2;
  box.innerHTML = cs.map(c => `<button type="button" class="chs" data-b="${c.i}" style="flex:${Math.max(1, Math.round(1000 * c.ms / tot))}" aria-label="Scene ${c.n}: ${esc(c.title)}" title="Scene ${c.n}: ${esc(c.title)} · ${mmss(c.ms)}"><i></i><span>${c.n} · ${esc(c.title)}</span></button>`).join('');
  box.querySelectorAll('.chs').forEach(b => b.onclick = e => { e.stopPropagation(); if (PLAY){ hideChoice(); seek(+b.dataset.b); } });
}
function drawChapters(){
  if (!PLAY) return;
  const cs = reelChapters(PLAY.reel), i = PLAY.i;
  $('capch').querySelectorAll('.chs').forEach((el, k) => { const c = cs[k]; const f = i >= c.end ? 1 : i < c.i ? 0 : (i - c.i) / (c.end - c.i);
    el.classList.toggle('cur', i >= c.i && i < c.end); el.classList.toggle('done', i >= c.end); el.querySelector('i').style.width = Math.round(100 * f) + '%'; });
}
// phones: subtitles sit next to the map so they never cover the animation
const NARROW = () => matchMedia('(max-width:899px)').matches;
function placeCap(){ const c = $('cap'), vp = $('vp'); if (NARROW() && !CINE){ if (c.parentNode === vp) vp.after(c); c.classList.add('below'); } else { if (c.parentNode !== vp) vp.append(c); c.classList.remove('below'); } }
addEventListener('resize', () => { if (PLAY) placeCap(); placeChoice(); });
// text size (js/textsize.js): map labels follow the gentler map scale; relabel and re-place the film panels
function TSM(){ const v = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--tsm')); return v > 0 ? v : 1; }
addEventListener('tlm:textsize', () => { scaleMarks(); placeChoice(); requestAnimationFrame(placeChoice); });
function setPP(quiet){ const p = PLAY && PLAY.paused; $('cappp').textContent = p ? '▶' : '❚❚'; $('cappp').setAttribute('aria-label', p ? 'Play' : 'Pause'); $('cap').classList.toggle('paused', !!p); $('vig').classList.toggle('paused', !!p); if (!quiet || (!idleT && !document.body.classList.contains('idle'))) wake(); }
function playPause(force){
  if (!PLAY) return;
  PLAY.paused = force === undefined ? !PLAY.paused : force;
  if (PLAY.audio){ PLAY.paused ? PLAY.audio.pause() : PLAY.audio.play().catch(() => {}); }
  if (SND.ctx){ PLAY.paused ? SND.ctx.suspend().catch(() => {}) : SND.on && SND.ctx.resume().catch(() => {}); }
  if (PLAY.paused) svg.interrupt();
  setPP();
}
const SPEEDS = [0.75, 1, 1.25];
function setSpeed(v){ SPEED = v; if (PLAY && PLAY.audio) PLAY.audio.playbackRate = v; $('capspd').textContent = (v === 1 ? '1' : String(v)) + '×'; $('capspd').setAttribute('aria-label', 'Speed ' + v + 'x'); }
function playStop(toEnd){
  if (!PLAY) return;
  cancelAnimationFrame(PLAY.raf); if (PLAY.audio) PLAY.audio.pause();
  if (SND.ctx && SND.ctx.state === 'suspended' && SND.on) SND.ctx.resume().catch(() => {});
  sndStop(0.8);
  PLAY = null; document.body.classList.remove('playing', 'reel-intro', 'reel-quick', 'reel-recap'); $('cap').hidden = true; $('ev').classList.remove('dim');
  hideChoice(); vigHide(true); $('chapcard').hidden = true; clearTimeout(chapT);
  const out = exitCine();
  if (!toEnd){ resetMap(); YEAR = null; $('big').textContent = STOP.label; $('pill').textContent = STOP.label; drawKeys(); out.then(() => { if (!PLAY) showStep(steps().length - 1); }); }
  return out;
}
const playToLabel = () => { const s = STOP && STOP.play && STORY.stops.find(s => s.year === STOP.play.to); return s ? s.label : ''; };
function playEnd(){
  // the transition ends on the new year's intro and stays there (no auto-continue)
  resumeSet('play', 0); posClear(STOP.year); partSet();
  chapterEnd();
}
// the quick version ends like Play: the chapter counts as watched and the map lands on the next chapter
// ("Continue to Chapter N"); the full film's saved place, if any, is kept. It closes gently: the last line stays
// up while the ambient sound fades out (about two seconds, longer while paused), then the map moves on.
const QUICK_CLOSE_MS = 1800;
function quickEnd(){
  partSet();
  const k = STORY.stops.findIndex(s => s.year === STOP.play.to), P = PLAY;
  sndFadeShots(2); sndAmbient(null); if (SND.ctx) ramp(SND.bus.gain, 0, 2);
  let left = QUICK_CLOSE_MS;
  const tick = () => { if (PLAY !== P) return; if (!P.paused) left -= 200; if (left > 0) return setTimeout(tick, 200); landNext(); };
  setTimeout(tick, 200);
  const landNext = () => chapterEnd();
}
// ---------- the end of a chapter (Full or Quick): 'Stay with the story' or 'Explore the map' ----------
// The film stops on the map as the chapter leaves it. Stay with the story opens the Quick/Full card (with the recap
// checkbox) for the next chapter, or the 'coming soon' page after the last one. Explore the map leaves the film on
// that same map (zones and borders as the narration left them) with the chapter's Explore checklist and a Continue
// button for the next chapter. ✕ in the film does the same as Explore.
let XEND = -1;   // the stop whose end-of-chapter map is being explored (-1: none)
const nextOf = () => STORY.stops.findIndex(s => STOP && STOP.play && s.year === STOP.play.to);
function storyNext(from){
  const k = nextOf();
  if (k < 0){ const go_ = () => bkOpen(from, 0); if (PLAY) playStop(true).then(go_); else go_(); XEND = -1; return; }
  const s = STORY.stops[k];
  if (!s.file){ const go_ = () => arriveSoon(k, false); if (PLAY) playStop(true).then(go_); else go_(); XEND = -1; return; }
  const start = w => { filmHalt(); XEND = -1; partStart(k, 'over', w || 'full'); };
  stopData(k).then(d => { if (d && d.quick && d.quick.beats && d.quick.beats.length) lenPick(d, k, start, from); else start('full'); });
}
function bookEndView(){
  if (Array.isArray(STORY.home) && STORY.home.length){
    const xs = STORY.home.map(p => p[0]), ys = STORY.home.map(p => p[1]);
    return {c: [(Math.min(...xs) + Math.max(...xs)) / 2, (Math.min(...ys) + Math.max(...ys)) / 2], k: 2.2};
  }
  return {c: [35.6, 33.2], k: 3.2};
}
function siteIntroEnd(){
  const P = PLAY; if (!P) return;
  P.wait = true; P.ended = true; P.clockOn = false; P.events = [];
  if (P.audio){ P.audio.onended = P.audio.onerror = null; P.audio.pause(); P.audio = null; }
  vigHide(); $('chapcard').hidden = true; sndStop(0.8);
  gFx.selectAll('*').interrupt().transition().duration(700).style('opacity', 0).remove();
  gFxTop.selectAll('*').transition().duration(700).style('opacity', 0).remove();
  const ev = bookEndView(); setHighlight([]); flyTo(ev.c, ev.k, REDUCED() ? 0 : 1400);
  const c = $('choice'); document.body.classList.add('choosing', 'chapend');
  c.querySelector('.q').textContent = 'Welcome to The Long Map.';
  $('choicego').textContent = 'Open the Book Index ›';
  $('choicesub').textContent = 'Pick a book and start with its Prelude or Chapter 1.';
  c.hidden = false; c.classList.remove('in'); void c.offsetWidth; c.classList.add('in'); wake(); placeChoice();
  $('choicego').onclick = e => { e.stopPropagation(); if (PLAY !== P) return; const btn = e.currentTarget; playStop(true).then(() => bkOpen(btn, 0)); };
  $('choicemap').onclick = e => { e.stopPropagation(); if (PLAY !== P) return; playStop(false); };
  setTimeout(() => { if (!c.hidden) $('choicego').focus({preventScroll: true}); }, 50);
}
function preludeEnd(){
  const P = PLAY; if (!P) return;
  P.wait = true; P.ended = true; P.clockOn = false; P.events = [];
  if (P.audio){ P.audio.onended = P.audio.onerror = null; P.audio.pause(); P.audio = null; }
  vigHide(); $('chapcard').hidden = true; sndStop(0.8);
  gFx.selectAll('*').interrupt().transition().duration(700).style('opacity', 0).remove();
  gFxTop.selectAll('*').transition().duration(700).style('opacity', 0).remove();
  const ev = bookEndView(); setHighlight([]); flyTo(ev.c, ev.k, REDUCED() ? 0 : 1400);
  const k = STORY.stops.findIndex(s => s.file), s = k >= 0 ? STORY.stops[k] : null;
  const c = $('choice'); document.body.classList.add('choosing', 'chapend');
  c.querySelector('.q').textContent = 'End of Prelude. What next?';
  $('choicego').textContent = s ? 'Stay with the story ›' : 'Open the book ›';
  $('choicesub').textContent = s ? `Next: Chapter 1 · ${s.label} · ${s.title}` : '';
  c.hidden = false; c.classList.remove('in'); void c.offsetWidth; c.classList.add('in'); wake(); placeChoice();
  $('choicego').onclick = e => {
    e.stopPropagation(); if (PLAY !== P) return;
    if (k < 0) return playStop(true).then(() => bkOpen(e.currentTarget, 0));
    const from = e.currentTarget;
    const start = w => { filmHalt(); XEND = -1; partStart(k, 'over', w || 'full'); };
    stopData(k).then(d => { if (d && d.quick && d.quick.beats && d.quick.beats.length) lenPick(d, k, start, from); else start('full'); });
  };
  $('choicemap').onclick = e => { e.stopPropagation(); if (PLAY !== P) return; exploreEnd(); };
  setTimeout(() => { if (!c.hidden) $('choicego').focus({preventScroll: true}); }, 50);
}
async function playSiteIntro(){
  sndEnsure(); filmHalt();
  SITE_INTRO = SITE_INTRO || await getJSON('data/site-intro.json').catch(() => null);
  if (!SITE_INTRO || !SITE_INTRO.beats || !SITE_INTRO.beats.length) return;
  reliefFor(SITE_INTRO);
  return playStart('siteintro', 0);
}
async function playPrelude(){
  if (!STORY || !STORY.prelude || !STORY.prelude.file) return;
  sndEnsure(); filmHalt();
  PRELUDE = await getJSON(STORY.prelude.file).catch(() => null);
  if (!PRELUDE || !PRELUDE.beats || !PRELUDE.beats.length) return;
  reliefFor(PRELUDE);
  return playStart('prelude', 0);
}
function chapterEnd(){
  const P = PLAY; if (!P) return;
  P.wait = true; P.ended = true; P.clockOn = false; P.events = [];
  if (P.audio){ P.audio.onended = P.audio.onerror = null; P.audio.pause(); P.audio = null; }
  vigHide(); $('chapcard').hidden = true; sndStop(0.8);
  // the map steps back to show the whole region as the chapter leaves it; arrows and battle markers belong to the film
  gFx.selectAll('*').interrupt().transition().duration(700).style('opacity', 0).remove();
  gFxTop.selectAll('*').transition().duration(700).style('opacity', 0).remove();
  const ev = bookEndView(); setHighlight([]); flyTo(ev.c, ev.k, REDUCED() ? 0 : 1400);
  const k = nextOf(), s = k >= 0 ? STORY.stops[k] : null, n = chapNo(cur);
  const c = $('choice'); document.body.classList.add('choosing', 'chapend');
  c.querySelector('.q').textContent = s ? `End of Chapter ${n}. What next?` : `End of ${STORY.title}. What next?`;
  $('choicego').textContent = s ? 'Stay with the story ›' : 'Open the book ›';
  $('choicesub').textContent = s ? (s.file ? `Next: Chapter ${chapNo(k)} · ${s.label} · ${s.title}` : `Next: ${s.label} · coming soon`) : `You have reached the end of ${STORY.book || 'Book One'} — all ${parts().length} chapters.`;
  c.hidden = false; c.classList.remove('in'); void c.offsetWidth; c.classList.add('in'); wake(); placeChoice();
  $('choicego').onclick = e => { e.stopPropagation(); if (PLAY !== P) return; storyNext(e.currentTarget); };
  $('choicemap').onclick = e => { e.stopPropagation(); if (PLAY !== P) return; exploreEnd(); };
  setTimeout(() => { if (!c.hidden) (s ? $('choicego') : $('choicemap')).focus({preventScroll: true}); }, 50);
}
// explore the map as the chapter left it: out of the film, the map kept, the chapter's Explore step with Continue
function exploreEnd(){
  if (!PLAY) return;
  XEND = cur; const yl = $('cyear').textContent;
  playStop(true).then(() => { if (PLAY) return; if (yl){ $('big').textContent = yl; $('pill').textContent = yl; } drawKeys(); showStep(steps().length - 1); });
}
// ---------- vignettes: a picture card over the map while the narrator describes something ----------
// beat.vignette = {src, alt, caption?, beats?} comes from build/vignettes.py. The card appears once the
// camera has settled, beside the place in focus (never on it, never on the subtitles or the year), drifts
// slowly (Ken Burns, frozen while paused, none with reduced motion) and fades when a later beat moves the
// camera, brings its own card, or after `beats` lines (default 3). Pictures load two beats ahead; one that
// fails to load is simply left out, the film never waits for it.
const VIG = {img: {}, cur: null, n: 0, t: 0};
const VIG_BEATS = 3;
function vigLoad(v){
  let r = VIG.img[v.src];
  if (!r){ const im = new Image(); r = VIG.img[v.src] = {im, ok: null, cb: []}; im.decoding = 'async';
    im.onload = () => { r.ok = true; r.cb.splice(0).forEach(f => f()); }; im.onerror = () => { r.ok = false; r.cb = []; }; im.src = v.src; }
  return r;
}
// a vignette is one picture {src, alt, caption?, fx?, photo?} or a pair {images: [two of those], caption?}
const vigPics = v => v.images || [v];
function vigPreload(i){ if (!PLAY) return; for (let j = i; j <= i + 2; j++){ const b = PLAY.beats[j]; if (b && b.vignette) vigPics(b.vignette).forEach(vigLoad); } }
function vigHide(now){
  const el = $('vig'); VIG.cur = null; clearTimeout(VIG.t); if (!el) return;
  el.classList.remove('in');
  // an enlarged picture whose time is up fades out where it is, then is a small card again for the next one
  const unz = () => { el.classList.remove('zoom', 'zooming'); $('vp').classList.remove('vigzoom'); delete el.dataset.zi; vigZoom.from = null; };
  if (now) VIGSLOT = null;
  if (now || el.hidden || REDUCED()){ el.hidden = true; el.classList.remove('out'); unz(); return; }
  el.classList.add('out'); VIG.t = setTimeout(() => { if (!VIG.cur){ el.hidden = true; el.classList.remove('out'); unz(); } }, 650);
}
// the card's place in the film: above the free picture on a tall screen (the place in focus then sits in the
// middle between the card and the subtitles), on the right on a wide one (the place sits in the middle of
// what is left). Sized so the map keeps most of the room. null: no card, or no room for one.
const vigCapH = (cap, w) => (cap ? 6 + 16 * TSM() * (cap.length * 6.4 * TSM() > w - 16 ? 2 : 1) : 0) + 12;   // caption lines + frame
function vigSlot(v){
  if (!v || !(CINE && CINE.full)) return null;
  const vp = $('vp').getBoundingClientRect(), W = vp.width, H = vp.height, pad = 10, f = filmFree(true), cy = $('cyear');
  const top = Math.max(pad, cy && cy.offsetHeight ? cy.getBoundingClientRect().bottom - vp.top + 8 : Math.min(H * .06, 46) + 8);
  const bot = f.bot - 4, A = bot - top;
  const ar = vigPics(v).reduce((a, p) => { const r = VIG.img[p.src], im = r && r.im; return a + (im && im.naturalWidth && im.naturalHeight ? im.naturalWidth / im.naturalHeight : 4 / 3); }, 0);
  const side = H >= W * .9 ? 'a' : 'r';
  const maxW = side === 'a' ? Math.min(W - 2 * pad, W * .8, 340) : Math.min(Math.max(W * .3, 240), 400, W * .4);
  const hMax = side === 'a' ? A * .42 : A;
  const w = Math.round(Math.min(maxW, (hMax - vigCapH(v.caption, maxW)) * ar + 12));
  if (w < 130) return null;
  const h = Math.round((w - 12) / ar + vigCapH(v.caption, w));
  return side === 'a' ? {side, x: Math.round((W - w) / 2), y: Math.round(top), w, h}
    : {side, x: Math.round(W - pad - w), y: Math.round(top), w, h};   // top right, below the year: enlarged, it grows down from there
}
const slotSame = (a, b) => (!a && !b) || (a && b && a.side === b.side && ['x', 'y', 'w', 'h'].every(k => Math.abs(a[k] - b[k]) < 4));
// a new room for the card (it comes, goes or changes size): move the camera so the place in focus is in the
// middle of the new free picture. Not when the beat flies the camera itself (it then aims there already).
function vigSetSlot(s, refocus = true){
  const same = slotSame(VIGSLOT, s); VIGSLOT = s;
  if (!same && refocus) camRefocus();
}
function camRefocus(ms = 700){
  if (!PLAY || !(CINE && CINE.full)) return;
  if (PLAY.lastFocus) flyFocus(PLAY.lastFocus, ms / SPEED); else if (FLY) flyTo(FLY.c, FLY.k, ms / SPEED);
}
// at the start of beat i (before its camera move): the room its card will take, or none when the card ends here
function vigReserve(i, b, refocus){
  const c = VIG.cur, v = b.vignette; let s = VIGSLOT;
  if (v){ const rs = vigPics(v).map(vigLoad); s = rs.some(r => r.ok === false) ? null : vigSlot(v); }
  else if (!c || b.steps.some(x => x.type === 'focus') || i >= c.i + (c.v.beats || VIG_BEATS) || i < c.i) s = null;
  vigSetSlot(s, refocus);
}
// called when beat i starts; at = clock time the camera has (nearly) settled
function vigBeat(i, b, at_){
  const c = VIG.cur;
  if (c && (b.vignette || b.steps.some(x => x.type === 'focus') || i >= c.i + (c.v.beats || VIG_BEATS) || i < c.i)) vigHide();
  vigPreload(i + 1);
  const v = b.vignette; if (!v) return;
  const rs = vigPics(v).map(vigLoad); if (rs.some(r => r.ok === false)) return;
  const tok = VIG.want = {};   // shown once, when every picture of it has loaded
  at(at_, () => { if (!PLAY || PLAY.i !== i) return;
    const show = () => { if (VIG.want === tok && PLAY && PLAY.i === i && rs.every(r => r.ok)){ VIG.want = null; vigShow(v, i, rs.map(r => r.im)); } };
    rs.forEach(r => r.ok ? show() : r.cb.push(show)); });
}
function vigShow(v, i, ims){
  const el = $('vig'); if (!el) return;
  clearTimeout(VIG.t); VIG.cur = {v, i}; VIG.n++;
  const pics = vigPics(v), box = el.querySelector('.vigin');
  // a pair: two pictures side by side (never stacked), the same height, scaled down together to fit the card
  while (box.querySelectorAll('img').length < pics.length){ const m = document.createElement('img'); m.alt = ''; m.decoding = 'async'; box.insertBefore(m, box.querySelector('.vigfx')); }
  const imgs = [...box.querySelectorAll('img')];
  let ar = 0;
  imgs.forEach((img, k) => { const p = pics[k], im = ims[k]; img.hidden = !p; if (!p) return;
    const a = im.naturalWidth && im.naturalHeight ? im.naturalWidth / im.naturalHeight : 4 / 3; ar += a;
    img.src = im.src; img.alt = p.alt || ''; img.style.setProperty('--ar', a); img.dataset.i = k;
    img.dataset.caption = p.caption || ''; img.classList.toggle('photo', !!p.photo); });
  el.classList.toggle('pair', pics.length > 1); el.dataset.ar = ar; delete el.dataset.zi;
  vigFx(el, pics, ims);
  el.dataset.kb = String(VIG.n % 4);
  const cp = el.querySelector('figcaption'); cp.textContent = v.caption || ''; cp.hidden = !v.caption;
  el.classList.remove('in', 'out', 'zoom', 'zooming'); $('vp').classList.remove('vigzoom'); el.hidden = false; vigPlace(); void el.offsetWidth; el.classList.add('in');
  el.classList.toggle('paused', !!PLAY.paused);
  if (VIG_BIG) vigZoom(true);   // the reader had enlarged the pictures: this one comes enlarged too
}
// fx: a subtle code-drawn touch on an illustration (rising smoke, flickering fire, moving waves, birds, drifting
// dust or clouds). CSS only (transform/opacity), never on photos, frozen while paused, off with reduced motion.
// In a pair it covers only the illustrated half.
const VIG_FX = {smoke: 3, fire: 2, waves: 2, birds: 3, dust: 6, clouds: 2};
function vigFx(el, pics, ims){
  const box = el.querySelector('.vigin'); let fx = box.querySelector('.vigfx');
  const k = pics.findIndex(p => p.fx && !p.photo), p = pics[k];
  if (!p || REDUCED()){ if (fx) fx.hidden = true; return; }
  if (!fx){ fx = document.createElement('div'); fx.className = 'vigfx'; fx.setAttribute('aria-hidden', 'true'); box.appendChild(fx); }
  const a = ims.map(im => im.naturalWidth && im.naturalHeight ? im.naturalWidth / im.naturalHeight : 4 / 3), tot = a.reduce((x, y) => x + y, 0);
  const left = a.slice(0, k).reduce((x, y) => x + y, 0) / tot * 100;
  fx.style.left = left + '%'; fx.style.width = (a[k] / tot * 100) + '%'; fx.dataset.i = k;
  fx.innerHTML = String(p.fx).split(' ').filter(t => VIG_FX[t]).map(t => '<div class="fx-' + t + '">' + '<i></i>'.repeat(VIG_FX[t]) + '</div>').join('');
  fx.hidden = false;
}
// the largest card that fits to the right, left, above or below the focus point
function vigPlace(){
  const el = $('vig'); if (!el || el.hidden || !VIG.cur) return;
  if (el.classList.contains('zoom')) return vigPlaceZoom(el);
  if (CINE && CINE.full){
    // the film: the card takes its room (above, or on the right); the camera keeps the place in focus beside it
    // shrinking back: straight to the room it had (its height is mid-transition, so it cannot be measured now)
    if (el.classList.contains('zooming') && VIGSLOT){ const o = VIGSLOT; el.style.width = o.w + 'px'; el.style.left = o.x + 'px'; el.style.top = o.y + 'px'; return; }
    const s = vigSlot(VIG.cur.v);
    if (!s){ el.style.visibility = 'hidden'; vigSetSlot(null); return; }   // no room on this screen: leave it out
    el.style.visibility = ''; el.dataset.side = s.side;
    el.style.width = s.w + 'px'; el.style.left = s.x + 'px'; el.style.top = s.y + 'px';
    const hr = el.offsetHeight;   // the caption may wrap differently from the estimate
    if (hr && Math.abs(hr - s.h) > 1) s.h = hr;
    vigSetSlot(s); return;
  }
  const vp = $('vp').getBoundingClientRect(), W = vp.width, H = vp.height, narrow = W < 600;
  const cy = $('cyear'), cap = $('cap'), pad = 10, gap = narrow ? 34 : 48;
  // where flyTo puts the place in focus (the camera may still be landing when the card comes in)
  const f = filmFree(), px = W / 2, py = f.cy;
  let top = Math.max(pad, cy && cy.offsetHeight ? cy.getBoundingClientRect().bottom - vp.top + 8 : Math.min(H * .06, 46) + 8);
  let bot = H - pad;
  if (CINE && CINE.full) bot = Math.min(bot, f.bot - 4);   // the subtitles and source chip; the tap controls may cover it for a moment
  else if (cap && !cap.hidden && cap.offsetHeight && cap.parentNode === $('vp')){ const r = cap.getBoundingClientRect(); bot = Math.min(bot, r.top - vp.top - 8); }
  const ar = parseFloat(el.dataset.ar) || 4 / 3;
  const maxW0 = narrow ? Math.min(W * .8, 330) : Math.min(Math.max(W * .3, 240), 400);
  // caption: one line, or two when it is long (it wraps instead of being cut off)
  const capL = c => !c ? 0 : c.length * 6.4 * TSM() > maxW0 - 16 ? 2 : 1;
  const capH = () => (VIG.cur.v.caption ? 6 + 16 * TSM() * capL(VIG.cur.v.caption) : 0) + 12;   // caption lines + frame padding
  const maxW = maxW0;
  const fit = (w, h) => Math.max(0, Math.min(maxW, w - 12, (h - capH()) * ar + 12));
  const cand = [
    {s: 'r', w: fit(W - pad - (px + gap), bot - top), x0: px + gap, y: 'mid'},
    {s: 'l', w: fit(px - gap - pad, bot - top), x1: px - gap, y: 'mid'},
    {s: 'a', w: fit(W - 2 * pad, py - gap - top), y1: py - gap},
    {s: 'b', w: fit(W - 2 * pad, bot - (py + gap)), y0: py + gap}
  ].sort((a, b) => b.w - a.w);
  const c = cand[0];
  if (c.w < 130){ el.style.visibility = 'hidden'; return; }   // no room on this screen: leave it out
  el.style.visibility = '';
  const w = Math.round(c.w), h = Math.round((w - 12) / ar + capH());
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  let x, y;
  if (c.s === 'r' || c.s === 'l'){ x = c.s === 'r' ? c.x0 : c.x1 - w; y = clamp(py - h * .6, top, bot - h); }
  else { x = clamp(px - w / 2, pad, W - pad - w); y = c.s === 'a' ? c.y1 - h : c.y0; y = clamp(y, top, bot - h); }
  el.style.width = w + 'px'; el.style.left = Math.round(x) + 'px'; el.style.top = Math.round(y) + 'px'; el.dataset.side = c.s;
  // the real height (the caption may wrap differently from the estimate): keep the card inside the free picture
  const hr = el.offsetHeight;
  if (hr && hr !== h){ const y2 = clamp(c.s === 'a' ? Math.min(y, c.y1 - hr) : y, top, Math.max(top, bot - hr)); if (y2 !== y) el.style.top = Math.round(y2) + 'px'; }
}
// enlarged: as large as fits the free picture (below the year, above the subtitles), centred in it
// The enlarged picture keeps the small card's top edge and grows down and out from its middle (a pair stays
// side by side), within the screen and above the subtitles when there is room; the map does not move.
function vigPlaceZoom(el){
  const vp = $('vp').getBoundingClientRect(), f = filmFree(true), m = 6;
  const z0 = vigZoom.from || {top: parseFloat(el.style.top) || m, cx: vp.width / 2};
  const top = Math.max(m, Math.min(z0.top, vp.height - m - 160));
  const zi = el.dataset.zi != null && el.querySelector('img[data-i="' + el.dataset.zi + '"]');   // (one picture of a pair on its own)
  const ar = zi ? parseFloat(zi.style.getPropertyValue('--ar')) || 4 / 3 : parseFloat(el.dataset.ar) || 4 / 3;
  const W = vp.width - 2 * m, pad = 8;
  // the frame and caption take about the same height whatever the width (read now: the width may be mid-transition)
  const pic = zi || el.querySelector('.vigin') || el.querySelector('img');
  const extra = el.offsetHeight - pic.offsetHeight;
  const fit = bot => Math.max(140, Math.min(W, (bot - top - extra) * ar + pad));
  let w = fit(Math.min(vp.height - m, f.bot));
  if (w < (z0.w || 0) * 1.1) w = Math.max(w, Math.min(fit(vp.height - m), (z0.w || 0) * 1.3));   // above the subtitles it would hardly grow: let it run over them
  w = Math.round(w); el.style.width = w + 'px';
  el.style.left = Math.round(Math.max(m, Math.min(vp.width - m - w, z0.cx - w / 2))) + 'px'; el.style.top = Math.round(top) + 'px';
}
// tap the picture: enlarge it or shrink it back. The narration keeps going; when the picture's time is up it
// fades out as usual (enlarged or not). A tap beside the enlarged picture or Esc also shrinks it.
// In a pair, the tapped picture (k = 0 or 1) is enlarged on its own, with its own caption and credit.
// The reader's choice sticks: a picture they enlarged keeps the next pictures enlarged until they shrink one
// (tap, tap beside it or Esc); remembered on this device (tlm.vigbig). The map behind stays bright (no dimming).
let VIG_BIG = false;
try { VIG_BIG = localStorage.getItem('tlm.vigbig') === 'on'; } catch(e){}
function vigBigSet(on){ VIG_BIG = !!on; try { localStorage.setItem('tlm.vigbig', on ? 'on' : 'off'); } catch(e){} }
function vigZoom(on, k){
  const el = $('vig'); if (!el || el.hidden || !VIG.cur) return;
  if (on === el.classList.contains('zoom')) return;
  const pair = el.classList.contains('pair'), cp = el.querySelector('figcaption'), v = VIG.cur.v;
  if (on) vigZoom.from = {top: el.offsetTop, cx: el.offsetLeft + el.offsetWidth / 2, w: el.offsetWidth};   // the small card's top edge stays put
  else vigZoom.from = null;
  if (pair){   // enlarged, a pair stays side by side; its caption names each picture (with its credit)
    const cs = vigPics(v).map(x => x.caption || ''), c = on && cs.some(Boolean) ? 'Left: ' + (cs[0] || '–') + '. Right: ' + (cs[1] || '–') + '.' : v.caption || '';
    cp.textContent = c; cp.hidden = !c; }
  el.classList.add('zooming'); el.classList.toggle('zoom', on); $('vp').classList.toggle('vigzoom', on);
  vigPlace(); clearTimeout(vigZoom.t); vigZoom.t = setTimeout(() => { el.classList.remove('zooming'); if (!on) vigPlace(); }, 360);
}
addEventListener('resize', () => requestAnimationFrame(vigPlace));
addEventListener('orientationchange', () => setTimeout(() => requestAnimationFrame(vigPlace), 250));
addEventListener('tlm:textsize', () => requestAnimationFrame(vigPlace));
// ---------- cinematic mode: the narrated part as a small film ----------
// The map viewport grows from its place in the page to the full screen (Fullscreen API where it exists,
// otherwise a fixed full-viewport layer, e.g. iPhone Safari), the page chrome fades, subtitles (CC) sit
// at the bottom. When the part ends it shrinks back into the page.
const REDUCED = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const CINE_MS = 650, IDLE_MS = 3000;
let CINE = null, CC = true, idleT = 0;
try { CC = localStorage.getItem('tlm.cc') !== 'off'; } catch(e){}
function setCC(on){
  CC = !!on; try { localStorage.setItem('tlm.cc', CC ? 'on' : 'off'); } catch(e){}
  document.body.classList.toggle('cc-off', !CC); requestAnimationFrame(vigPlace); if (CC && typeof capFitSoon === 'function') capFitSoon();
  const b = $('capcc'); b.setAttribute('aria-pressed', String(CC)); b.setAttribute('aria-label', CC ? 'Subtitles on' : 'Subtitles off'); b.classList.toggle('on', CC);
}
setCC(CC);

// ---------- sound effects: a quiet bed under the narration that rises in the pauses ----------
// Clips live in assets/sfx (prompts and credits in assets/sfx/README.md). Web Audio starts only after a
// user gesture (BEGIN ADVENTURE, Play or the sound button); nothing is fetched before. While a line is
// being narrated the effects sit about 18 dB down; in the pause after it they rise to about -6 dB, then
// duck smoothly when the next line starts. Steps may set "sfx" (a clip name, or null for none) and
// "sfxHold" (ms the pause is stretched so the sound can play out; on the same virtual clock, so it
// follows the speed setting, and Skip cuts it).
const SFX_FILES = {battle:'battle', migration:'migration', border:'border', year:'year', desert:'amb-desert', river:'amb-river'};
const SFX_DEFAULT = {battle:'battle', migration:'migration', border:'border', year:'year'};
const DB = d => Math.pow(10, d / 20);
const SFX_LEVEL = {voice: DB(-18), fill: DB(-6), off: 0};
const AMB_GAIN = DB(-5);
let GESTURE = false;
['pointerdown', 'keydown', 'touchend', 'click'].forEach(t => addEventListener(t, e => { if (e.isTrusted) GESTURE = true; }, {capture: true, passive: true}));
const SND = {on: !REDUCED(), ctx: null, bus: null, buf: {}, loading: null, amb: null, ambName: null, shots: [], phase: 'off', target: 0};
try { const v = localStorage.getItem('tlm.snd'); if (v) SND.on = v === 'on'; } catch(e){}
const sfxOf = x => x.sfx === undefined ? SFX_DEFAULT[x.type] : x.sfx;
function sndEnsure(){
  if (!SND.on || !GESTURE) return null;
  if (!SND.ctx){
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return null;
    try { SND.ctx = new AC(); } catch(e){ return null; }
    SND.bus = SND.ctx.createGain(); SND.bus.gain.value = 0; SND.bus.connect(SND.ctx.destination);
  }
  if (SND.ctx.state === 'suspended' && !(PLAY && PLAY.paused)) SND.ctx.resume().catch(() => {});
  if (!SND.loading) SND.loading = Promise.all(Object.entries(SFX_FILES).map(([k, f]) => fetch('assets/sfx/' + f + '.mp3')
    .then(r => r.arrayBuffer()).then(a => new Promise((ok, no) => SND.ctx.decodeAudioData(a, ok, no))).then(b => { SND.buf[k] = b; }).catch(() => {})));
  return SND.ctx;
}
function ramp(param, to, sec){ const t = SND.ctx.currentTime; param.cancelScheduledValues(t); param.setValueAtTime(param.value, t); param.linearRampToValueAtTime(to, t + sec); }
function sndLevel(phase){
  // once the chapter has ended (Skip or the last line), keep the sound faded; a late audio
  // onended or a beat timer must not swell it back under the 'What next?' card
  if (PLAY && PLAY.ended && phase !== 'off') return;
  SND.phase = phase; SND.target = SND.on ? SFX_LEVEL[phase] : 0;
  if (SND.ctx) ramp(SND.bus.gain, SND.target, phase === 'fill' ? 1.4 : phase === 'voice' ? 0.6 : 0.5);
}
function sndShot(name){
  if (!name || !SND.on || !PLAY || !PLAY.clockOn || !sndEnsure()) return;
  if (PLAY.sndUsed){ if (PLAY.sndUsed.has(name)) return; PLAY.sndUsed.add(name); }
  const go = () => {
    const b = SND.buf[name]; if (!b || !PLAY || !SND.on) return;
    const c = SND.ctx, s = c.createBufferSource(), g = c.createGain(), t = c.currentTime;
    s.buffer = b; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(1, t + 0.3);
    s.connect(g); g.connect(SND.bus); s.start(t);
    const o = {name, s, g}; SND.shots.push(o); s.onended = () => { SND.shots = SND.shots.filter(x => x !== o); };
  };
  SND.buf[name] ? go() : SND.loading.then(go);
}
function sndFadeShots(sec){
  if (SND.ctx) SND.shots.forEach(o => { try { ramp(o.g.gain, 0, sec); o.s.stop(SND.ctx.currentTime + sec + 0.05); } catch(e){} });
  SND.shots = [];
}
function sndAmbient(name){
  if (!SND.on) name = null;
  if (name === SND.ambName && (SND.amb || !name)) return;
  const old = SND.amb; SND.amb = null; SND.ambName = name;
  if (old && SND.ctx){ try { ramp(old.g.gain, 0, 2); old.s.stop(SND.ctx.currentTime + 2.1); } catch(e){} }
  if (!name || !sndEnsure()) return;
  const go = () => {
    const b = SND.buf[name]; if (!b || SND.ambName !== name || SND.amb || !PLAY) return;
    const c = SND.ctx, s = c.createBufferSource(), g = c.createGain(), t = c.currentTime;
    s.buffer = b; s.loop = true; g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(AMB_GAIN, t + 2.5);
    s.connect(g); g.connect(SND.bus); s.start(t); SND.amb = {name, s, g};
  };
  SND.buf[name] ? go() : SND.loading.then(go);
}
function sndStop(sec){ sndFadeShots(sec); sndAmbient(null); sndLevel('off'); }
// the scene's ambient loop: the nearest earlier beat that names one, else the transition's default
const ambAt = i => { for (let j = i; j >= 0; j--) if (PLAY.beats[j].ambient) return PLAY.beats[j].ambient; return reelAmbient(PLAY.reel); };
// extra pause for steps whose sound should play out (only when sound is on)
const holdMs = b => SND.on ? Math.max(0, ...b.steps.filter(x => sfxOf(x)).map(x => +x.sfxHold || 0)) : 0;
function setSnd(on){
  SND.on = !!on; try { localStorage.setItem('tlm.snd', SND.on ? 'on' : 'off'); } catch(e){}
  const b = $('capsnd'); b.setAttribute('aria-pressed', String(SND.on)); b.setAttribute('aria-label', SND.on ? 'Sound on' : 'Sound off'); b.title = SND.on ? 'Sound on' : 'Sound off'; b.classList.toggle('on', SND.on);
  if (!SND.on){ sndStop(0.4); SND.phase = PLAY ? SND.phase : 'off'; return; }
  if (PLAY){ sndEnsure(); sndLevel(SND.phase === 'off' ? 'voice' : SND.phase); sndAmbient(ambAt(PLAY.i)); }
}
// keep the same picture on screen when the map viewport changes size
function refitKeep(){
  const vb = (svg.attr('viewBox') || '').split(/[ ,]+/).map(Number);
  const r = svg.node().getBoundingClientRect();
  if (vb.length < 4 || !vb[2] || !r.width){ fit(); redrawZones(); return; }
  const s = Math.min(r.width / vb[2], r.height / vb[3]), ox = (r.width - vb[2] * s) / 2, oy = (r.height - vb[3] * s) / 2;
  const g1 = [30, 30], g2 = [40, 36], a = projection(g1), b = projection(g2);
  fit();
  const a2 = projection(g1), b2 = projection(g2), q = (b2[0] - a2[0]) / (b[0] - a[0]);
  const cx = a2[0] - q * a[0], cy = a2[1] - q * a[1], k1 = s * TR.k / q;
  svg.interrupt(); svg.call(zoom.transform, d3.zoomIdentity.translate(ox + s * TR.x - k1 * cx, oy + s * TR.y - k1 * cy).scale(k1));
  redrawZones(); cullLabels();
}
const wait = ms => new Promise(r => setTimeout(r, ms));
function morph(vp, from, to){
  // animate the fixed viewport between two screen rectangles
  const ms = REDUCED() ? 0 : CINE_MS;
  const set = q => { vp.style.left = q.left + 'px'; vp.style.top = q.top + 'px'; vp.style.width = q.width + 'px'; vp.style.height = q.height + 'px'; };
  vp.classList.remove('cinefx'); set(from); void vp.offsetWidth;
  if (ms) vp.classList.add('cinefx'); set(to);
  return wait(ms + 30).then(() => vp.classList.remove('cinefx'));
}
function enterCine(){
  if (CINE) return CINE.ready;
  const vp = $('vp'), r = vp.getBoundingClientRect(), b = document.body;
  CINE = {full: false, fsOn: false};
  // Fullscreen API needs the user's click, so ask right away; iPhone Safari has none and keeps the fixed layer
  const el = document.documentElement, rq = el.requestFullscreen || el.webkitRequestFullscreen;
  if (rq && !document.fullscreenElement){ try { const p = rq.call(el); if (p && p.then) p.then(() => { if (CINE) CINE.fsOn = true; }).catch(() => {}); else CINE.fsOn = true; } catch(e){} }
  const ph = document.createElement('div'); ph.id = 'vpph'; ph.className = 'vpph'; ph.style.height = r.height + 'px'; vp.before(ph);
  vp.classList.add('cinefixed'); $('cyear').textContent = $('pill').textContent;
  b.classList.add('cine'); ctlHide(); ctlHint();
  placeCap();
  const c = CINE;
  c.ready = morph(vp, r, {left: 0, top: 0, width: innerWidth, height: innerHeight}).then(() => {
    if (CINE !== c) return;
    vp.style.cssText = ''; vp.classList.add('full'); c.full = true; refitKeep();
  });
  return c.ready;
}
function exitCine(){
  if (!CINE) return Promise.resolve();
  if (CINE.out) return CINE.out;
  const c = CINE, vp = $('vp'), b = document.body, ph = $('vpph');
  c.fsOn = false;
  if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(() => {});
  clearTimeout(idleT); idleT = null; b.classList.remove('idle');
  c.out = (c.ready || Promise.resolve()).then(() => {
    const from = vp.getBoundingClientRect();
    vp.classList.remove('full'); b.classList.remove('cine'); placeCap();
    const to = ph ? ph.getBoundingClientRect() : from;
    return morph(vp, from, {left: to.left, top: to.top, width: to.width, height: to.height});
  }).then(() => {
    vp.classList.remove('cinefixed'); vp.style.cssText = ''; if (ph) ph.remove();
    CINE = null; refitKeep(); placeCap();
  });
  return c.out;
}
// controls fade after a few quiet seconds and come back on any touch or mouse move
function wake(){
  const b = document.body; b.classList.remove('idle'); clearTimeout(idleT); idleT = null;
  if (CINE && PLAY && !PLAY.paused) idleT = setTimeout(() => { idleT = null; if (CINE && PLAY && !PLAY.paused && !CINE.out) b.classList.add('idle'); }, IDLE_MS);
}
// hide the controls now (a tap on the picture while they show, and the start of a film)
function ctlHide(){ clearTimeout(idleT); idleT = null; if (CINE) document.body.classList.add('idle'); }
// the first two films on this device say once how to get the controls
function ctlHint(){
  const el = $('ctlhint'); if (!el) return; let n = 0;
  try { n = +localStorage.getItem('tlm.ctlhint') || 0; if (n < 2) localStorage.setItem('tlm.ctlhint', String(n + 1)); } catch(e){}
  if (n >= 2){ el.hidden = true; return; }
  el.textContent = matchMedia('(hover: none)').matches ? 'Tap the screen for controls' : 'Move the mouse or click for controls';
  el.hidden = false; clearTimeout(ctlHint.t); ctlHint.t = setTimeout(() => { el.hidden = true; }, 3600);
}
// a touch or click on the picture itself is decided in the click handler below (show or hide); anything else wakes
const onPic = e => e.target && e.target.closest && e.target.closest('#vp') && !e.target.closest('.cap2, .choice, button, a');
// (a mouse that just moved onto the picture brought the controls up; a click right after keeps them up)
let movedUp = -1e9;
// A finger that moves a little during a tap sends pointermove too: only a mouse moving over the map wakes the
// controls, never a touch or pen, and never the mouse over the picture card (a tap or click on it only
// enlarges or shrinks it).
const onVig = e => e.target && e.target.closest && e.target.closest('#vig');
['pointermove', 'pointerdown', 'touchstart', 'keydown'].forEach(t => addEventListener(t, e => {
  if (t === 'pointermove' && (e.pointerType !== 'mouse' || e.buttons || onVig(e))) return;   // a mouse drag pans the map, it does not wake
  if (!CINE || ((t === 'pointerdown' || t === 'touchstart') && (onPic(e) || (e.target.closest && e.target.closest('.lnum, #captime, #capsrc, #recapskip'))))) return;   // the time and line references copy, they do not bring up the controls
  if (t === 'pointermove' && document.body.classList.contains('idle')) movedUp = performance.now();
  wake(); }, {passive: true}));
// in the film a tap (or click) on the picture shows the controls, and a tap while they show hides them again,
// like a video player; it never pauses or plays, which is too easy to do by accident. Play and pause: the
// button in the control bar, or Space. Taps on the controls keep them up. Objects are not opened mid-film.
// Only a SHORT tap on the map shows or hides the controls: released within TAP_MS, moved less than TAP_PX,
// one finger. A long press, a drag (pan) or a pinch never does, nor the click a browser sends after one.
const TAP_MS = 350, TAP_PX = 10;
const GEST = {ids: new Set(), x: 0, y: 0, t0: 0, t1: 0, moved: false, multi: false};
$('vp').addEventListener('pointerdown', e => {
  if (!GEST.ids.size){ Object.assign(GEST, {x: e.clientX, y: e.clientY, t0: performance.now(), t1: 0, moved: false, multi: false}); }
  GEST.ids.add(e.pointerId); if (GEST.ids.size > 1) GEST.multi = true;
}, true);
addEventListener('pointermove', e => { if (GEST.ids.has(e.pointerId) && Math.hypot(e.clientX - GEST.x, e.clientY - GEST.y) >= TAP_PX) GEST.moved = true; }, true);
['pointerup', 'pointercancel'].forEach(t => addEventListener(t, e => { if (!GEST.ids.delete(e.pointerId)) return; if (t === 'pointercancel') GEST.moved = true; if (!GEST.ids.size) GEST.t1 = performance.now(); }, true));
$('vp').addEventListener('touchstart', e => { if (e.touches.length > 1) GEST.multi = true; }, {capture: true, passive: true});
const shortTap = e => GEST.t0 && !GEST.moved && !GEST.multi && (GEST.t1 || performance.now()) - GEST.t0 <= TAP_MS && Math.hypot(e.clientX - GEST.x, e.clientY - GEST.y) < TAP_PX;
$('vp').addEventListener('click', e => {
  // the vignette picture: a tap enlarges or shrinks it and leaves the controls alone
  if (e.target.closest('#vig')){ e.stopPropagation(); e.preventDefault(); const t = e.target.closest('#vig img'), on = !$('vig').classList.contains('zoom'); vigBigSet(on); vigZoom(on, t ? t.dataset.i : null); return; }
  if (!CINE || e.target.closest('.cap2, .choice, button, a')) return;
  e.stopPropagation(); e.preventDefault();
  if (e.detail !== 0 && !shortTap(e)) return;   // a long press, drag or pinch: leave the controls as they are (detail 0: keyboard or script)
  if ($('vig').classList.contains('zoom')){ vigBigSet(false); vigZoom(false); return; }   // a tap beside the enlarged picture shrinks it
  if (document.body.classList.contains('idle') || performance.now() - movedUp < 800) wake(); else ctlHide();
}, true);
addEventListener('keydown', e => {
  if (!CINE || !PLAY) return;
  if (e.key === 'Escape' && $('vig').classList.contains('zoom')){ e.preventDefault(); vigBigSet(false); vigZoom(false); }
  else if (e.key === 'Escape'){ e.preventDefault(); playStop(false); }
  else if (e.key === ' ' && !(e.target.closest && e.target.closest('button'))){ e.preventDefault(); playPause(); }
  else if (e.key === 'ArrowRight') $('capnext').click();
  else if (e.key === 'ArrowLeft') $('capprev').click();
});
addEventListener('keydown', e => {
  if (e.altKey || e.ctrlKey || e.metaKey) return;
  if (e.target && e.target.closest && e.target.closest('input, textarea, select, [contenteditable="true"]')) return;
  const onMap = document.activeElement === $('vp') || document.activeElement === $('map') || (e.target && e.target.closest && e.target.closest('#vp') && !e.target.closest('button, a, input'));
  if (!onMap || (CINE && PLAY)) return;
  if (e.key === '+' || e.key === '='){ e.preventDefault(); svg.transition().duration(180).call(zoom.scaleBy, 1.4); }
  else if (e.key === '-' || e.key === '_'){ e.preventDefault(); svg.transition().duration(180).call(zoom.scaleBy, 1/1.4); }
  else if (e.key === 'ArrowUp'){ e.preventDefault(); svg.transition().duration(150).call(zoom.translateBy, 0, 80); }
  else if (e.key === 'ArrowDown'){ e.preventDefault(); svg.transition().duration(150).call(zoom.translateBy, 0, -80); }
  else if (e.key === 'ArrowLeft'){ e.preventDefault(); svg.transition().duration(150).call(zoom.translateBy, 80, 0); }
  else if (e.key === 'ArrowRight'){ e.preventDefault(); svg.transition().duration(150).call(zoom.translateBy, -80, 0); }
});
// leaving browser fullscreen (e.g. the Esc key) also ends the film
document.addEventListener('fullscreenchange', () => {
  if (document.fullscreenElement){ if (CINE) CINE.fsOn = true; return; }
  // (with the book open, the Back / Esc that left fullscreen closes the book and the film stays)
  if (BK.open && CINE && CINE.fsOn){ CINE.fsOn = false; bkClose(); return; }
  if (SP.open && CINE && CINE.fsOn){ CINE.fsOn = false; srcClose(); return; }
  if (CINE && CINE.fsOn && !CINE.out && PLAY){ CINE.fsOn = false; playStop(false); }
});
// On a phone the map key starts closed so it does not cover the land; tap to open or close it.
const legToggle = () => {
  const L = $('legend'), b = $('legbtn'); if (!L || !b) return;
  const on = L.classList.toggle('open');
  b.setAttribute('aria-expanded', String(on));
};
if ($('legbtn')) $('legbtn').onclick = e => { e.stopPropagation(); legToggle(); };

$('cappp').onclick = e => { e.stopPropagation(); playPause(); };
$('capnext').onclick = e => { e.stopPropagation(); if (PLAY) seek(PLAY.i + 1 < PLAY.beats.length ? PLAY.i + 1 : PLAY.i) ; };
$('capprev').onclick = e => { e.stopPropagation(); if (PLAY) seek(PLAY.i - 1); };
$('capspd').onclick = e => { e.stopPropagation(); setSpeed(SPEEDS[(SPEEDS.indexOf(SPEED) + 1) % SPEEDS.length] || 1); };
$('capx').onclick = e => { e.stopPropagation(); if (PLAY && PLAY.ended) return exploreEnd(); playStop(false); };
// the small settings menu in the controls (for now one switch: skip chapter intros)
function capMenu(open){
  const m = $('capmenu'), b = $('capset'); open = open === undefined ? m.hidden : !!open;
  m.hidden = !open; b.setAttribute('aria-expanded', String(open));
  if (open){ m.querySelector('input[data-skipintro]').checked = SKIPI; const rc = m.querySelector('input[data-recaps]'); if (rc) rc.checked = RECAPS; if (PLAY) wake(); }
}
$('capset').onclick = e => { e.stopPropagation(); capMenu(); };
$('capmenu').addEventListener('click', e => e.stopPropagation());
$('capmenu').addEventListener('change', e => { if (e.target.matches('input[data-skipintro]')) setSkipIntro(e.target.checked); if (e.target.matches('input[data-recaps]')) setRecaps(e.target.checked); });
$('recapskip').onclick = e => { e.stopPropagation(); recapEnd(); };
document.addEventListener('pointerdown', e => { if (!$('capmenu').hidden && !(e.target.closest && e.target.closest('#capmenu, #capset'))) capMenu(false); }, true);
$('capcc').onclick = e => { e.stopPropagation(); setCC(!CC); };
$('capsnd').onclick = e => { e.stopPropagation(); setSnd(!SND.on); };
setSnd(SND.on);
// voice off: the line in progress stops and the subtitles keep their reading time; on: from the next line
function setVoice(on){
  VOICE = !!on; try { localStorage.setItem('tlm.voice', VOICE ? 'on' : 'off'); } catch(e){}
  const b = $('capvoice'); b.setAttribute('aria-pressed', String(VOICE)); b.setAttribute('aria-label', VOICE ? 'Narrator on' : 'Narrator off'); b.title = VOICE ? 'Narrator on' : 'Narrator off'; b.classList.toggle('on', VOICE);
  if (!VOICE && PLAY && PLAY.audio){ const a = PLAY.audio; a.pause(); if (a.onended) a.onended(); }
}
$('capvoice').onclick = e => { e.stopPropagation(); setVoice(!VOICE); };
setVoice(VOICE);
$('capskip').onclick = e => { e.stopPropagation(); if (PLAY && PLAY.ended) return; if (PLAY && PLAY.reel === 'siteintro') return siteIntroEnd(); if (PLAY && PLAY.reel === 'prelude') return preludeEnd(); if (PLAY && PLAY.reel === 'recap') return recapEnd(); if (PLAY && PLAY.reel === 'intro'){ resumeSet('intro', 0); if (STOP.play){ posSet('play', 0); playStart('play'); } else { posClear(STOP.year); playStop(false); } return; } if (PLAY){ svg.interrupt(); PLAY.anims = []; PLAY.events = []; resetMap(); YEAR = STOP.year; PLAY.clockOn = false; PLAY.beats.forEach((b, j) => applyInstant(j)); playEnd(); } };
// a tap on the map never pauses Play (too easy by accident); tapping an object opens its box, which pauses

// a stop that is not built yet, reached at the end of Play: the map keeps the end state
// header chapter line: 'Chapter N - title' for live chapters (N counts live stops, as ?ch=N does)
const setCh = t => { const e = $('chapter'), m = /^(Chapter \d+)( - [\s\S]*)$/.exec(t || ''); e.textContent = ''; if (m){ const b = document.createElement('b'); b.textContent = m[1]; e.append(b, m[2]); } else e.textContent = t || ''; };
const chLine = (k, t) => { const s = STORY.stops[k]; if (!s || !s.file) return t || ''; const n = STORY.stops.slice(0, k + 1).filter(x => x.file).length; return 'Chapter ' + n + ' - ' + (t || s.title || ''); };
const liveBefore = k => { for (let j = k; j >= 0; j--) if (STORY.stops[j].file) return j; return 0; };
function arriveSoon(k, rebuild){
  const s = STORY.stops[k];
  cur = k; MODE = 'soon';
  if (rebuild){ resetMap(); Object.assign(ERA.zoneObjects, STOP.play.zoneObjects); PLAY = {beats: STOP.play.beats, clockOn: false, anims: [], events: []}; STOP.play.beats.forEach((b, j) => applyInstant(j)); PLAY = null; }
  setHighlight(s.soon.hl || []);
  // the end state keeps the new borders; arrows and battle markers belong to the transition only
  gFx.selectAll('*').interrupt().transition().duration(rebuild ? 0 : 700).style('opacity', 0).remove();
  gFxTop.selectAll('*').transition().duration(rebuild ? 0 : 700).style('opacity', 0).remove();
  const f = s.soon.focus || {c: [35.0, 31.95], k: 4.6};
  flyTo(f.c, f.k, rebuild ? 0 : 1400);
  timelineState(s);
  setCh(chLine(k, s.title)); $('ev').hidden = false; $('soon').hidden = true;
  const recap = STOP.play.beats.map(b => b.steps.find(x => x.type === 'caption')).filter(c => c && c.cert !== 'scene' && c.cert !== 'frame');
  const all = [...new Set(recap.flatMap(c => c.src))];
  $('evbody').innerHTML = `<div class="kicker">${esc(STORY.title)} · ${esc(s.label)}</div><h2>${esc(s.soon.title)}</h2>` +
    `<div class="soonflag">Next chapter coming soon</div><p class="lead">${esc(s.soon.text)}</p>` +
    `<div class="cta"><button type="button" class="play" id="replay">▶ Play Chapter ${chapNo(liveBefore(k))} again</button><button type="button" id="back1207">‹ Chapter ${chapNo(liveBefore(k))} page</button></div>` +
    `<p class="bookline"><button type="button" class="gobook" id="gobook">${BKICO}<span>Open the book: chapters &amp; scenes</span></button></p>` +
    `<div class="sub">What changed, step by step</div><ul class="claims">` + recap.map(c => `<li>${badge(c.cert)} ${esc(c.display || c.text)}</li>`).join('') + '</ul>' +
    `<details class="src"><summary>Sources (${all.length})</summary>${srcList(all)}</details>`;
  $('evbody').scrollTop = 0;
  $('evn').textContent = '1 / 1'; $('evprev').disabled = true; $('evnext').disabled = true;
  // Play Chapter N again: Quick or Full first when the chapter has a quick version (✕ keeps this end page)
  const again = w => { MODE = 'stop'; cur = liveBefore(k); timelineState(STORY.stops[cur]); chapStart(w === 'quick' && quickBeats() ? 'quick' : chapReel()); };
  $('replay').onclick = e => { e.stopPropagation(); if (quickBeats()) lenPick(STOP, liveBefore(k), again, e.currentTarget); else again('full'); };
  $('gobook').onclick = e => { e.stopPropagation(); bkOpen(e.currentTarget, bkPageOf(k)); };
  $('back1207').onclick = e => { e.stopPropagation(); go(liveBefore(k)); };
  drawKeys();
}

// ---------- timeline of stops ----------
const fmt = y => y < 0 ? (-y) + ' BC' : 'AD ' + y;
function buildTrack(){
  const tr = d3.select('#track');
  tr.selectAll('*').remove();
  const rail = tr.append('div').attr('class', 'track-rail');
  rail.append('div').attr('class', 'line');
  const shortYr = d => String(d.label || fmt(d.year)).replace(/^c\.\s*/i, '');
  const btns = rail.selectAll('button.mk').data(STORY.stops).join('button')
    .attr('class', d => 'mk' + (d.file ? ' live' : d.soon ? ' half' : '')).attr('type','button')
    .attr('aria-label', d => d.label + (d.file ? '' : ', coming soon'))
    .attr('title', d => d.label + ' · ' + d.title)
    .on('click', (e, d) => go(STORY.stops.indexOf(d)));
  btns.append('span').attr('class', 'mk-yr').text(shortYr);
  const trNode = tr.node();
  if (trNode && !trNode._wheelBound){
    trNode._wheelBound = true;
    trNode.addEventListener('wheel', e => {
      if (Math.abs(e.deltaY) > Math.abs(e.deltaX) && trNode.scrollWidth > trNode.clientWidth){
        trNode.scrollLeft += e.deltaY; e.preventDefault();
      }
    }, {passive: false});
  }
}
function centerTrack(instant){
  const tr = $('track'), active = tr && tr.querySelector('.mk.cur');
  if (!tr || !active) return;
  const left = active.offsetLeft + active.offsetWidth / 2 - tr.clientWidth / 2;
  tr.scrollTo({ left: Math.max(0, left), behavior: instant || REDUCED() ? 'auto' : 'smooth' });
}
function timelineState(s){
  $('big').textContent = s.label; $('big').classList.toggle('soon', !s.file);
  $('ttitle').textContent = s.title + (s.file ? '' : ' · coming soon');
  $('prev').disabled = cur === 0; $('next').disabled = cur === STORY.stops.length - 1;
  d3.selectAll('#track .mk').classed('cur', (d, j) => j === cur);
  centerTrack(false);
  $('pill').textContent = s.label; YEAR = null;
}
// changing chapter on the map: the old borders fade out while the new ones and the places fade in (no hard cut)
function mapGhost(){
  if (REDUCED() || !gZones.node().firstChild) return null;
  const g = gZones.node().cloneNode(true); g.removeAttribute('id'); g.classList.add('ghost'); g.setAttribute('aria-hidden', 'true');
  // the ghost keeps the look (computed paint, frozen inline) but none of the classes, so nothing selects it as a zone
  const src = [...gZones.node().querySelectorAll('*')], dst = [...g.querySelectorAll('*')];
  const P = ['fill', 'fill-opacity', 'stroke', 'stroke-opacity', 'stroke-width', 'stroke-dasharray', 'opacity', 'mix-blend-mode', 'vector-effect', 'font', 'letter-spacing', 'text-transform', 'text-anchor', 'paint-order', 'visibility', 'display'];
  src.forEach((e, i) => { const c = getComputedStyle(e), d = dst[i]; if (!d) return; d.setAttribute('style', P.map(k => k + ':' + c.getPropertyValue(k)).join(';')); d.removeAttribute('class'); d.removeAttribute('id'); });
  g.removeAttribute('class'); g.setAttribute('class', 'ghost');
  gZones.node().parentNode.insertBefore(g, gZones.node());
  return g;
}
function mapFadeIn(ghost){
  if (ghost) setTimeout(() => ghost.remove(), 800);
  if (REDUCED() || !ghost) return;
  [gZones.node(), gPts.node()].forEach(n => { n.classList.remove('mapin'); void n.getBoundingClientRect(); n.classList.add('mapin'); clearTimeout(n._mapin); n._mapin = setTimeout(() => n.classList.remove('mapin'), 820); });
}
async function go(i){
  if (PLAY) playStop(true);
  cur = Math.max(0, Math.min(STORY.stops.length - 1, i)); XEND = -1;
  if (cur !== ARRIVE) ARRIVE = -1;
  const s = STORY.stops[cur];
  timelineState(s);
  $('soon').hidden = true; $('soont').textContent = s.label + ' · ' + s.title;
  closeObj();
  const L = liveBefore(cur), ls = STORY.stops[L];
  reliefFor(s);
  if (s.file || (s.soon && ls.file)){
    [STOP, ERA] = await Promise.all([getJSON(ls.file), getJSON(ls.era)]);
    if (!ERA._wound){ rewindAll(ERA.zones); ERA._wound = true; }
    const ghost = mapGhost();
    clearFx(); drawZones(ERA); drawObjects(); loadExplored();
    mapFadeIn(ghost);
    if (s.file){ MODE = 'stop'; setCh(chLine(cur, STOP.title)); $('ev').hidden = false; drawKeys(); showStep(0); }
    else if (STOP.play && STOP.play.to === s.year) arriveSoon(cur, true);
    else { MODE = 'none'; drawKeys(); }
  } else {
    MODE = 'none'; STOP = null; ERA = null; $('chapter').textContent = 'Planned stop'; $('soon').hidden = false;
    clearFx(); drawZones(null); gPts.selectAll('*').remove(); gLines.selectAll('*').remove(); KEYSET = new Set(); drawKeys(); $('ev').hidden = true;
  }
}
$('prev').onclick = () => go(cur - 1);
$('next').onclick = () => go(cur + 1);

window.__zoomTest = () => flyTo([35.3, 32.0], 7, 600);
// for the tests: where the camera's target is on screen now, and the room the picture card takes
const camTarget = () => { if (!FLY) return null; const q = TR.apply(projection(FLY.c)), m = svg.node().getScreenCTM(); if (!m) return null; const pt = svg.node().createSVGPoint(); pt.x = q[0]; pt.y = q[1]; const r = pt.matrixTransform(m); return [r.x, r.y]; };
// ---------- public references: the chapter time in the controls and a '#57' on each subtitle ----------
// A tap copies a ready text with a link (?ch=4&t=525 or ?ch=4&line=57) and says "Copied ✓"; with a reportUrl in
// data/site.json the toast also offers "Report an error here", with the reference filled in where the form allows.
const SITE_URL = 'https://thelongmap.com/';
let SITE = {};
const chapTotal = () => PLAY && (PLAY.reel === 'siteintro' || PLAY.reel === 'prelude' || PLAY.reel === 'quick' || PLAY.reel === 'recap') ? playTotal(PLAY.reel) : (tinBeats() ? playTotal('intro') : 0) + (STOP && STOP.play ? playTotal('play') : 0);
function timeNow(){ if (!PLAY || !STOP) return 0; const b = PLAY.beats[PLAY.i]; return posMs(PLAY.reel, PLAY.i) + (b ? Math.min(beatPlan(b), Math.max(0, PLAY.clock - (PLAY.t0 || 0))) : 0); }
function timeTag(force){
  if (!PLAY || !STOP) return;
  const e = $('captime'), s = mss(timeNow()) + ' / ' + mss(chapTotal());
  if (force || e.textContent !== s){ e.textContent = s; e.setAttribute('aria-label', 'Chapter time ' + s + '. Copy a link to this moment'); }
}
const snip = (t, n = 80) => { t = String(t || '').replace(/\s+/g, ' ').trim(); if (t.length <= n) return t; const c = t.slice(0, n); const w = c.lastIndexOf(' '); return (w > n * 0.6 ? c.slice(0, w) : c).replace(/[\s,;:.]+$/, '') + '…'; };
function timeRef(){ const n = chapNo(cur), t = timeNow(), bq = bookQs();
  if (PLAY && PLAY.reel === 'siteintro') return {text: `The Long Map – Main Intro ${SITE_URL}`, ref: `Main Intro at ${mss(t)}`, short: `Correction for Main Intro at ${mss(t)}: ${SITE_URL}`};
  if (PLAY && PLAY.reel === 'prelude') return {text: `The Long Map – ${STORY.book || 'Book One'} Prelude ${SITE_URL}?${bq}prelude=1`, ref: `${STORY.book || 'Book One'} Prelude at ${mss(t)}`, short: `Correction for ${STORY.book || 'Book One'} Prelude at ${mss(t)}: ${SITE_URL}?${bq}prelude=1`};
  if (PLAY && PLAY.reel === 'recap') return {text: `The Long Map – Chapter ${n}, the story so far ${SITE_URL}?${bq}ch=${n}`, ref: `Chapter ${n}, the story so far at ${mss(t)}`, short: `Correction for Chapter ${n}, the story so far at ${mss(t)}: ${SITE_URL}?${bq}ch=${n}`};
  if (PLAY && PLAY.reel === 'quick'){ const u = `${SITE_URL}?${bq}ch=${n}&quick=1&t=${Math.floor(t / 1000)}`; return {text: `The Long Map – Chapter ${n} (quick) at ${mss(t)} ${u}`, ref: `Chapter ${n} (quick) at ${mss(t)}`, short: `Correction for Chapter ${n} (quick) at ${mss(t)}: ${u}`}; }
  return {text: `The Long Map – Chapter ${n} at ${mss(t)} ${SITE_URL}?${bq}ch=${n}&t=${Math.floor(t / 1000)}`, ref: `Chapter ${n} at ${mss(t)}`, short: `Correction for Chapter ${n} at ${mss(t)}: ${SITE_URL}?${bq}ch=${n}&t=${Math.floor(t / 1000)}`}; }
function lineRef(ln){
  const n = chapNo(cur), bq = bookQs(), r = /^i/.test(ln) ? 'intro' : /^q/.test(ln) ? 'quick' : /^r/.test(ln) ? 'recap' : 'play', i = parseInt(String(ln).replace(/^[iqr]/, ''), 10) - 1;
  const b = (reelBeats(r) || [])[i], x = b && b.steps.find(y => y.type === 'caption');
  if (r === 'recap') return {text: `The Long Map – Chapter ${n}, the story so far, line #${ln}: "${snip(x ? x.display || x.text : '')}" ${SITE_URL}?${bq}ch=${n}`, ref: `Chapter ${n}, the story so far, line #${ln}`, short: `Correction for Chapter ${n}, the story so far, line #${ln}: ${SITE_URL}?${bq}ch=${n}`};
  if (r === 'quick') return {text: `The Long Map – Chapter ${n} (quick), line #${ln}: "${snip(x ? x.display || x.text : '')}" ${SITE_URL}?${bq}ch=${n}&line=${ln}`, ref: `Chapter ${n} (quick), line #${ln}`, short: `Correction for Chapter ${n} (quick), #line ${ln}: ${SITE_URL}?${bq}ch=${n}&line=${ln}`};
  return {text: `The Long Map – Chapter ${n}, line #${ln}: "${snip(x ? x.display || x.text : '')}" ${SITE_URL}?${bq}ch=${n}&line=${ln}`, ref: `Chapter ${n}, line #${ln}`, short: `Correction for Chapter ${n}, #line ${ln}: ${SITE_URL}?${bq}ch=${n}&line=${ln}`};
}
function clipCopy(s){
  const old = () => { try { const t = document.createElement('textarea'); t.value = s; t.setAttribute('readonly', '');
    t.style.cssText = 'position:fixed;top:0;left:0;width:1px;height:1px;opacity:0;font-size:16px;';
    document.body.appendChild(t); t.select(); t.setSelectionRange(0, s.length); const ok = document.execCommand('copy'); t.remove(); return ok; } catch(x){ return false; } };
  if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(s).then(() => true, () => old());
  return Promise.resolve(old());
}
let toastT = 0;
function toast(msg, act){
  const t = $('toast'); clearTimeout(toastT);
  t.innerHTML = esc(msg) + (act ? `<button type="button" class="tbtn">${esc(act.label)}</button>` : '');
  t.classList.toggle('act', !!act); t.hidden = false; t.classList.remove('in'); void t.offsetWidth; t.classList.add('in');
  if (act) t.querySelector('.tbtn').onclick = e => { e.stopPropagation(); act.fn(); t.hidden = true; };
  toastT = setTimeout(() => { t.hidden = true; }, act ? 5000 : 1600);
}
function reportHref(ref){
  const u = SITE.reportUrl; if (typeof u !== 'string' || !/^https:\/\//.test(u)) return null;
  if (u.includes('{ref}')) return u.split('{ref}').join(encodeURIComponent(ref.short || ref.text));   // e.g. a reply to the pinned corrections post on X (short text, well under 280)
  if (/github\.com\/[^/]+\/[^/]+\/issues\/new/.test(u)) return u + (u.includes('?') ? '&' : '?') + 'title=' + encodeURIComponent('Error: ' + ref.ref) + '&body=' + encodeURIComponent(ref.text + '\n\nWhat is wrong:\n');
  return u;   // other forms: the reference is on the clipboard already
}
function refCopy(ref, ev){
  if (ev){ ev.stopPropagation(); ev.preventDefault(); if (ev.detail && ev.currentTarget && ev.currentTarget.blur) ev.currentTarget.blur(); }
  LASTREF = ref;
  clipCopy(ref.text).then(ok => {
    const h = reportHref(ref);
    toast(ok ? 'Copied ✓' : 'Could not copy', h ? {label: 'Report an error here', fn: () => window.open(h, '_blank', 'noopener')} : null);
  });
}
let LASTREF = null;
// the footer's "Report an error": in the film it reports the moment on screen, otherwise the chapter; without a
// reportUrl it falls back to reportPost (the pinned corrections post)
function chapRef(){ const n = chapNo(cur), bq = bookQs(); return n > 0 ? {text: `${SITE_URL}?${bq}ch=${n}`, ref: `Chapter ${n}`, short: `Correction for Chapter ${n}: ${SITE_URL}?${bq}ch=${n}`} : {text: SITE_URL + (bq ? '?' + bq.slice(0, -1) : ''), ref: 'The Long Map', short: `Correction: ${SITE_URL}${bq ? '?' + bq.slice(0, -1) : ''}`}; }
function reportNow(){ return reportHref(PLAY && STOP ? timeRef() : chapRef()) || (typeof SITE.reportPost === 'string' && /^https:\/\//.test(SITE.reportPost) ? SITE.reportPost : null); }
$('report').addEventListener('click', () => { let h = null; try { h = reportNow(); } catch(e){} if (h) $('report').href = h; });
$('captime').onclick = e => refCopy(timeRef(), e);
$('captext').addEventListener('click', e => { const b = e.target.closest && e.target.closest('.lnum'); if (b) refCopy(lineRef(b.dataset.ln), e); });

// ---------- shared links: ?ch=4&line=57 or ?ch=4&t=525 open that chapter at that line, paused, with one Play ----------
// (a browser may refuse to start sound or fullscreen without a tap, so the film starts on the viewer's tap)
const DEEP = (() => { try { const q = new URLSearchParams(location.search), ch = parseInt(q.get('ch'), 10);
  if (!(ch > 0)) return null; return {ch, line: q.get('line'), t: q.get('t'), quick: q.get('quick') === '1'}; } catch(e){ return null; } })();
const dBeats = (d, r) => r === 'intro' ? (d && d.transitionIn && typeof d.transitionIn === 'object' && d.transitionIn.beats) || [] : r === 'quick' ? (d && d.quick && d.quick.beats) || [] : (d && d.play && d.play.beats) || [];
function dWhere(d, line, t, quick){
  if (line != null && line !== ''){ const r = /^i/i.test(line) ? 'intro' : /^q/i.test(line) ? 'quick' : 'play', i = parseInt(String(line).replace(/^[iq]/i, ''), 10) - 1, bs = dBeats(d, r);
    if (bs.length && i >= 0) return {r, i: Math.min(i, bs.length - 1)}; }
  let ms = Math.max(0, (parseFloat(t) || 0) * 1000), last = null;
  for (const r of (quick && dBeats(d, 'quick').length ? ['quick'] : ['intro', 'play'])) { const bs = dBeats(d, r); for (let i = 0; i < bs.length; i++){ const p = beatPlan(bs[i]); last = {r, i}; if (ms < p) return last; ms -= p; } }
  return last || {r: 'play', i: 0};
}
async function deepOpen(){
  const D = DEEP; if (!D) return;
  try { const q = new URLSearchParams(location.search); ['ch', 'line', 't', 'quick'].forEach(k => q.delete(k)); const s = q.toString(); history.replaceState(history.state, '', location.pathname + (s ? '?' + s : '') + location.hash); } catch(e){}
  const ps = parts(), x = ps[D.ch - 1]; if (!x) return;
  if (cur !== x.k || MODE !== 'stop') await go(x.k);
  // ?ch=N alone opens the chapter's page at its start (Play Chapter N asks Quick or Full)
  if (!D.line && !D.t && !D.quick){ showStep(0, false); DEEPAT = {k: x.k, r: 'start', i: 0}; return; }
  const w = dWhere(STOP, D.line, D.t, D.quick), bs = reelBeats(w.r); if (!bs) return;
  const c = bs[w.i].steps.find(y => y.type === 'caption'), sc = chapterAt(w.r, w.i), ln = lineNo(w.r, w.i);
  const t = posMs(w.r, w.i), el = $('deep'), qk = w.r === 'quick', qm = qk ? mmss(playTotal('quick')) : '';
  el.innerHTML = qk && !w.i ? `<div class="k">Chapter ${D.ch} · ${esc(STOP.label)} · Quick version</div><h2 id="deept">${esc(STOP.title)}</h2>` +
      `<p>The whole chapter in ${qm} minutes: only the big events, on the same map, every line with its sources.</p>` +
      `<div class="cta"><button type="button" class="play" id="deepgo">▶ Play quick version</button><button type="button" id="deepx">Chapter page</button></div>`
    : `<div class="k">Shared link · Chapter ${D.ch}${qk ? ' (quick)' : ''} · ${esc(STOP.label)}</div><h2 id="deept">${esc(qk ? STOP.title : sc && sc.title ? sc.title : STOP.title)}</h2>` +
    `<q>${esc(c ? c.display || c.text : '')}</q><p class="cap">Line #${ln} · ${mss(t)} into the ${qk ? 'quick version' : 'chapter'}</p>` +
    `<div class="cta"><button type="button" class="play" id="deepgo">▶ Play from here</button><button type="button" id="deepx">Chapter page</button></div>`;
  el.hidden = false; showStep(0, false);
  $('deepgo').onclick = e => { e.stopPropagation(); el.hidden = true; bookPlay(x.k, w.r, w.i); };
  $('deepx').onclick = e => { e.stopPropagation(); el.hidden = true; };
  setTimeout(() => $('deepgo').focus({preventScroll: true}), 30);
  DEEPAT = {k: x.k, r: w.r, i: w.i};
}
let DEEPAT = null;

// ---------- the book: one page per chapter, the index behind the ribbon ----------
// Opened by the book button (in the film's controls, the header and the chapter page). It zooms out of the
// button and its cover turns; pages turn with swipe, the arrows on the page or the arrow keys. Each chapter
// page has a short summary, length and progress, Play / Resume / fact boxes / map, and its scenes (a tap plays
// from that scene). The index lists the Book One intro and every chapter; a row opens its scenes in place and
// "Page ›" turns the book to that chapter. ✕, a tap beside the book, Esc or the Back button close it
// (history state, so Android's back closes the book and not the site).
const BKICO = '<svg class="bkico" viewBox="0 0 24 24" aria-hidden="true"><rect x="5.2" y="3.1" width="15.6" height="18.6" rx="1.4" fill="#e6d3a6" stroke="#8a6a3a" stroke-width=".5"/><path d="M6.4 20.4h13.6M6.4 19.3h13.8" stroke="#bfa575" stroke-width=".4"/><rect x="3.2" y="1.8" width="16" height="18.6" rx="1.8" fill="#5a3820" stroke="#24140a" stroke-width=".7"/><path d="M3.2 3.6a1.8 1.8 0 0 1 1.8-1.8h1.6v18.6H5a1.8 1.8 0 0 1-1.8-1.8z" fill="#3e2413"/><path d="M4.1 5.2h2.2M4.1 16.9h2.2" stroke="#e0bd72" stroke-width=".7"/><path d="M17.6 2.4l1 1M3.9 19.6l.9-.9M18.2 19.4l-.8-.8" stroke="#9a6a42" stroke-width=".9" stroke-linecap="round" opacity=".8"/><rect x="8.2" y="4" width="9" height="14.2" rx=".9" fill="none" stroke="#e0bd72" stroke-width=".55" stroke-dasharray="1.05 .8" opacity=".9"/><path d="M12.7 7.6l1.7 3.5-1.7 3.5-1.7-3.5z" fill="#e0bd72"/><path d="M12.7 9.4l.8 1.7-.8 1.7-.8-1.7z" fill="#5a3820"/><path d="M15.3 20.4v3l.9-.8.9.8v-3z" fill="#a5342a"/></svg>';
const BK = {open: false, p: 0, data: {}, from: null, resume: false, skipPop: false, exp: new Set(), anim: null, view: null, ob: {}, cd: {}, cx: {about: false, books: new Set(), ch: null, play: false}};
// BK.view = another book previewed in the open Index (the map keeps the current book until a chapter is chosen)
const bkViewing = () => !!(BK.view && BK.view !== BOOK && BK.ob[BK.view]);
const BOOK_IC = '<svg class="bksw-ic" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 4.5c2.4-1 4.8-1 7 .6v11c-2.2-1.6-4.6-1.6-7-.6z" fill="currentColor" opacity=".85"/><path d="M17 4.5c-2.4-1-4.8-1-7 .6v11c2.2-1.6 4.6-1.6 7-.6z" fill="currentColor" opacity=".55"/></svg>';
function bkOtherIndex(){
  const S = BK.ob[BK.view]; let n = 0;
  return S.stops.map(st => {
    if (st.file){ n++; return '<li><div class="row"><button type="button" class="acc" data-act="gobook" data-book="' + esc(BK.view) + '" data-ch="' + n + '"><span class="cn">Ch ' + n + '</span><span class="ct">' + esc(st.title) + '<small>' + esc(st.years || st.label || '') + '</small></span><span class="ar" aria-hidden="true">›</span></button></div></li>'; }
    if (st.soon){ n++; return '<li class="soon"><div class="row"><span class="acc"><span class="cn">Ch ' + n + '</span><span class="ct">' + esc(st.title || st.soon.title || '') + '<small>' + esc(st.label || '') + ' · coming soon</small></span></span></div></li>'; }
    return '';
  }).join('');
}
function bkSetView(id){
  BK.view = id && id !== BOOK ? id : null; BK.p = 0;
  if (!BK.view || BK.ob[id]) return bkRender();
  const b = (BOOKS && BOOKS.books || []).find(x => x.id === id); if (!b) { BK.view = null; return bkRender(); }
  getJSON(b.story).then(d => { BK.ob[id] = d; if (BK.open && BK.view === id) bkRender(); }).catch(() => { if (BK.view === id) BK.view = null; });
}
const minShort = ms => Math.max(1, Math.round(ms / 60000)) + ' min';
function dScenes(d){
  const out = [];
  ['intro', 'play'].forEach(r => { const bs = dBeats(d, r); let c = null;
    bs.forEach((b, i) => { if (b.chapter || !c){ c = {r, i, title: b.chapter || (r === 'intro' ? 'Intro' : 'Play'), ms: 0}; out.push(c); } c.ms += beatPlan(b); }); });
  let at = 0; out.forEach(c => { c.at = at; at += c.ms; });
  return out;
}
const dTotal = d => dScenes(d).reduce((s, c) => s + c.ms, 0);
function bkPages(){
  if (bkViewing()) return [{type: 'index'}];
  const ps = parts(), out = [{type: 'index'}];
  ps.forEach((x, n) => out.push({type: 'ch', k: x.k, n: n + 1, s: x.s}));
  STORY.stops.forEach((s, k) => { if (s.soon && !s.file) out.push({type: 'soon', k, n: ps.length + (out.filter(o => o.type === 'soon').length) + 1, s}); });
  return out;
}
const bkPageOf = k => { const i = bkPages().findIndex(p => p.k === k); return i < 0 ? 0 : i; };
function bkState(x){
  const d = BK.data[x.k], tot = d ? dTotal(d) : 0, seen = seenGet(x.s.year), sc = d ? dScenes(d) : [];
  const all = sc.length > 0 && sc.every(c => seen.has(c.r + ':' + c.i)), done = all || partDone(x.s.year);
  let p = null; try { p = JSON.parse(localStorage.getItem(posKey(x.s.year)) || 'null'); } catch(e){}
  if (p && !((p.r === 'intro' || p.r === 'play') && Number.isInteger(p.i) && p.t >= 0 && dBeats(d, p.r).length > p.i)) p = null;
  if (x.k === cur && STOP && STOP.year === x.s.year) p = posGet(x.s.year);
  return {tot, done, all, seen, p};
}
function bkSceneList(x){
  const d = BK.data[x.k]; if (!d) return '';
  const now = PLAY && x.k === cur ? {r: PLAY.reel, i: PLAY.i} : null;
  const sc = dScenes(d), seen = seenGet(x.s.year);
  return `<ol class="sc">` + sc.map((c, j) => { const nx = sc[j + 1], isNow = now && now.r === c.r && now.i >= c.i && (!nx || nx.r !== c.r || now.i < nx.i), ok = seen.has(c.r + ':' + c.i);
    const cl = [isNow ? 'now' : '', ok ? 'seen' : ''].filter(Boolean).join(' ');
    return `<li${cl ? ` class="${cl}"` : ''}><button type="button" data-act="scene" data-k="${x.k}" data-r="${c.r}" data-i="${c.i}" aria-label="${esc(c.title)}, starts at ${mss(c.at)}${ok ? ', watched' : ''}"><span class="n">${j + 1}</span><span class="t">${c.r === 'intro' ? '<span class="tag">Intro</span>' : ''}${esc(c.title)}</span><span class="m">${mss(c.at)}</span><span class="ok" aria-hidden="true">${ok ? '✓' : ''}</span></button></li>`; }).join('') + '</ol>';
}
// The Index: a compact accordion. Intro / About first, then every book on one line; a book opens its chapters
// as one-line rows underneath, and one chapter at a time opens in place (by default the one being read) with a
// short description, Play (which reveals Short / Long) and Explore map.
function bkBookChapters(id){
  const S = id === BOOK ? STORY : BK.ob[id]; if (!S) return null;
  let n = 0;
  return S.stops.map((st, k) => { if (!st.file && !st.soon) return null; n++; return {n, k, s: st, soon: !st.file}; }).filter(Boolean);
}
function bkChRow(id, c){
  const key = id + ':' + c.n, open = BK.cx.ch === key, here = id === BOOK && c.k === cur;
  const label = c.s.years || c.s.label || '', tl = c.s.title || (c.s.soon && c.s.soon.title) || '';
  let body = '';
  if (open){
    const d = id === BOOK ? BK.data[c.k] : (c.s.file && BK.cd[c.s.file]) || null, hasQ = d ? !!(d.quick && d.quick.beats && d.quick.beats.length) : id !== BOOK;
    if (!d && BK.cx.play && c.s.file && !(c.s.file in BK.cd)) { BK.cd[c.s.file] = null; getJSON(c.s.file).then(x => { BK.cd[c.s.file] = x; if (id === BOOK) BK.data[c.k] = BK.data[c.k] || x; if (BK.open && !BK.anim) bkRerender(); }).catch(() => {}); }
    const qd = d && hasQ ? ' <span class="cxd">(' + minShort(dBeats(d, 'quick').reduce((t, b) => t + beatPlan(b), 0)) + ')</span>' : '', fd = d ? ' <span class="cxd">(' + minShort(dTotal(d)) + ')</span>' : '';
    body = `<div class="cxcard"><p class="cxsum">${esc(c.s.summary || (c.s.soon && c.s.soon.text) || '')}</p>` +
      (c.soon ? `<div class="soonflag2">Coming soon</div>` :
      `<div class="cxacts"><button type="button" class="play cxplay" data-act="cplay" aria-expanded="${BK.cx.play}">▶ Play</button><button type="button" class="cxexp" data-act="cgo" data-w="explore" data-book="${esc(id)}" data-ch="${c.n}" data-k="${c.k}">Explore map</button></div>` +
      (BK.cx.play ? `<div class="cxlen">` + (hasQ ? `<button type="button" class="cxq" data-act="cgo" data-w="quick" data-book="${esc(id)}" data-ch="${c.n}" data-k="${c.k}"><b>⚡ Short version${qd}</b><small>Only the big events</small></button>` : '') +
        `<button type="button" class="cxf" data-act="cgo" data-w="full" data-book="${esc(id)}" data-ch="${c.n}" data-k="${c.k}"><b>▶ Long version${fd}</b><small>Every scene, all the details</small></button></div>` +
        `<div class="cxopts"><label class="skipi"><input type="checkbox" data-skipintro${SKIPI ? ' checked' : ''}> Skip chapter intros</label><label class="skipi"><input type="checkbox" data-recaps${RECAPS ? ' checked' : ''}> Play 'The story so far'</label></div>` : '')) + `</div>`;
  }
  return `<li class="cxch${here ? ' cur' : ''}${c.soon ? ' soon' : ''}${open ? ' open' : ''}"><button type="button" class="cxrow" data-act="cch" data-key="${esc(key)}" aria-expanded="${open}"${here ? ' aria-current="true"' : ''}><span class="cxn">Ch ${c.n}</span><span class="cxt"><span class="cxl">${esc(label)}</span> · ${esc(tl)}</span></button>${body}</li>`;
}
// The full About text (the same as the first-visit "Before you begin" notice, already synced to the active book),
// inlined in the Index under Intro / About. Other books in its list switch book via data-act="gobook".
function bkAboutHtml(){
  const sc = $('notice') && $('notice').querySelector('.nscroll');
  if (!sc) return `<p>${esc(STORY.intro || '')}</p>`;
  const c = sc.cloneNode(true);
  c.querySelectorAll('.kicker, #ntitle').forEach(n => n.remove());
  c.querySelectorAll('[id]').forEach(n => n.removeAttribute('id'));
  c.querySelectorAll('li[data-book]').forEach(li => { li.removeAttribute('style'); if (li.dataset.book !== BOOK){ li.setAttribute('data-act', 'gobook'); li.setAttribute('data-ch', '1'); li.setAttribute('role', 'button'); li.setAttribute('tabindex', '0'); } });
  return `<div class="cxabfull">${c.innerHTML}</div>`;
}
function bkPreludeRow(id, pr){
  if (!pr || !pr.file) return '';
  const key = id + ':prelude', open = BK.cx.ch === key;
  const dur = pr.durationMs ? ' <span class="cxd">(' + minShort(pr.durationMs) + ')</span>' : '';
  const body = open ? `<div class="cxcard"><p class="cxsum">${esc(pr.summary || '')}</p><div class="cxacts"><button type="button" class="play cxplay" data-act="cpre" data-book="${esc(id)}">▶ Play Prelude${dur}</button></div></div>` : '';
  return `<li class="cxch cxpre${open ? ' open' : ''}"><button type="button" class="cxrow" data-act="cch" data-key="${esc(key)}" aria-expanded="${open}"><span class="cxn">Prelude</span><span class="cxt"><span class="cxl">${esc(pr.years || '')}</span> · ${esc(pr.title || 'Prelude')}</span></button>${body}</li>`;
}
function bkIndexHtml(){
  const books = BOOKS && Array.isArray(BOOKS.books) && BOOKS.books.length ? BOOKS.books : [{id: BOOK, label: STORY.book || 'Book One', title: STORY.title}];
  const ao = BK.cx.about;
  const about = `<li class="cxtop cxabout"><button type="button" class="cxhead" data-act="cabout" aria-expanded="${ao}"><span class="cxi" aria-hidden="true">ⓘ</span><span class="cxbt">Intro / About</span><span class="cxar" aria-hidden="true">▾</span></button>` +
    (ao ? `<div class="cxbody cxab">${bkAboutHtml()}<div class="cxacts"><button type="button" class="play cxplay cxabplay" data-act="about">▶ Play</button></div></div>` : '') + `</li>`;
  const bk = books.map(b => {
    const open = BK.cx.books.has(b.id), here = b.id === BOOK, chs = open ? bkBookChapters(b.id) : null;
    const meta = b.chapters ? b.chapters + ' ch' : '';
    return `<li class="cxtop cxbook${here ? ' here' : ''}" data-book="${esc(b.id)}"><button type="button" class="cxhead" data-act="cbook" data-book="${esc(b.id)}" aria-expanded="${open}"${here ? ' aria-current="true"' : ''}>${BOOK_IC}<span class="cxbt">${esc(b.short || '')}${b.short ? ' · ' : ''}${esc(b.title || b.label)}</span><span class="cxm">${esc(meta)}</span><span class="cxar" aria-hidden="true">▾</span></button>` +
      (open ? `<ul class="cxchs">` + (chs ? bkPreludeRow(b.id, (b.id === BOOK ? STORY : BK.ob[b.id]) && (b.id === BOOK ? STORY : BK.ob[b.id]).prelude) + chs.map(c => bkChRow(b.id, c)).join('') : `<li class="cxload">Opening…</li>`) + `</ul>` : '') + `</li>`;
  }).join('');
  return `<div class="bkpg idx cx"><div class="k">Index</div><ul class="cxl0">` + about + bk + `</ul></div>`;
}
function bkLoadBook(id){
  if (id === BOOK || BK.ob[id]) return;
  const b = (BOOKS && BOOKS.books || []).find(x => x.id === id); if (!b) return;
  getJSON(b.story).then(d => { BK.ob[id] = d; if (BK.open) bkRerender(); }).catch(() => {});
}
function bkRerender(){ const pg = $('bkpage'), s = pg.scrollTop; bkRender(true); pg.scrollTop = s; }
function bkPageHtml(i){
  const P = bkPages(), pg = P[i]; if (!pg) return '';
  if (pg.type === 'index') return bkIndexHtml();
  if (pg.type === 'soon') return `<div class="bkpg soon"><div class="k">Chapter ${pg.n}</div><h2>${esc(pg.s.title)}</h2><div class="yrs">${esc(pg.s.years || pg.s.label)}</div>` +
    `<div class="soonflag2">Coming soon</div><p class="sum">${esc(pg.s.summary || (pg.s.soon && pg.s.soon.text) || '')}</p></div>`;
  const x = pg, d = BK.data[x.k];
  if (!d) return `<div class="bkpg ch"><div class="k">Chapter ${x.n}</div><h2>${esc(x.s.title)}</h2><p class="yrs">Opening the page…</p></div>`;
  const st = bkState(x), hasEv = d.events && d.events.length;
  const prog = st.done ? `<span class="bktick">✓ Watched</span>` : st.p ? `<span>In progress · ${mmss(st.p.t)} of ${mmss(st.tot)}</span><span class="pb"><i style="width:${Math.min(100, Math.round(100 * st.p.t / Math.max(1, st.tot)))}%"></i></span>` : `<span>Not started</span>`;
  return `<div class="bkpg ch"><div class="k">Chapter ${x.n}</div><h2>${esc(x.s.title)}${st.all ? ' <span class="cok" aria-label="all scenes watched">✓</span>' : ''}</h2><div class="yrs">${esc(x.s.years || x.s.label)} · ${minShort(st.tot)}</div>` +
    `<p class="sum">${esc(x.s.summary || '')}</p><div class="st">${prog}</div>` +
    `<div class="acts"><button type="button" class="play" data-act="play" data-k="${x.k}">▶ Play chapter</button>` +
    (st.p ? `<button type="button" class="resume" data-act="resume" data-k="${x.k}">Resume at ${mmss(st.p.t)}</button>` : '') +
    (hasEv ? `<button type="button" data-act="read" data-k="${x.k}">Read as fact boxes</button>` : '') +
    `<button type="button" data-act="explore" data-k="${x.k}">Explore the map</button></div>` + (dBeats(d, 'intro').length ? `<label class="skipi"><input type="checkbox" data-skipintro${SKIPI ? ' checked' : ''}> Skip chapter intros <small>start at the first scene</small></label>` : '') +
    `<div class="sub">Scenes</div>${bkSceneList(x)}</div>`;
}
function bkRender(keep){
  const P = bkPages(); BK.p = Math.max(0, Math.min(P.length - 1, BK.p));
  $('bkpage').innerHTML = bkPageHtml(BK.p);
  const pgEl = $('bkpage'), curLi = !keep && BK.p === 0 && pgEl.querySelector('li.cxch.open');
  if (keep) {} else if (curLi){ const top = curLi.getBoundingClientRect().top - pgEl.getBoundingClientRect().top + pgEl.scrollTop; pgEl.scrollTop = top + curLi.offsetHeight > pgEl.clientHeight ? Math.max(0, top - pgEl.clientHeight / 2 + curLi.offsetHeight / 2) : 0; }
  else pgEl.scrollTop = 0;
  const pg = P[BK.p];
  $('bkn').textContent = pg.type === 'index' ? 'Index' : `Chapter ${pg.n} · page ${BK.p} of ${P.length - 1}`;
  $('bkprev').disabled = BK.p === 0; $('bknext').disabled = BK.p === P.length - 1;
  $('bkbook').dataset.page = String(BK.p);
}
const bkLoad = () => Promise.all(parts().map(x => BK.data[x.k] ? null : getJSON(x.s.file).then(d => { BK.data[x.k] = d; }).catch(() => {})));
function bkGo(to, animate = true){
  const P = bkPages(); to = Math.max(0, Math.min(P.length - 1, to));
  if (BK.anim){ try { BK.anim.finish(); } catch(e){} }
  if (to === BK.p) return;
  const fwd = to > BK.p, pg = $('bkpage'), box = $('bkpages');
  if (!animate || REDUCED() || !pg.animate){ BK.p = to; bkRender(); return; }
  const t = document.createElement('div'); t.className = 'bkturn'; t.setAttribute('aria-hidden', 'true');
  let a;
  if (fwd){
    // the page turns over to the left, the next one is underneath
    t.innerHTML = pg.innerHTML; box.append(t); t.scrollTop = pg.scrollTop; BK.p = to; bkRender();
    a = t.animate([{transform: 'rotateY(0deg)'}, {transform: 'rotateY(-180deg)'}], {duration: 650, easing: 'cubic-bezier(.45,.05,.35,1)'});
  } else {
    // the page before comes back over from the left
    t.innerHTML = bkPageHtml(to); box.append(t); BK.p = to;
    a = t.animate([{transform: 'rotateY(-180deg)'}, {transform: 'rotateY(0deg)'}], {duration: 650, easing: 'cubic-bezier(.45,.05,.35,1)'});
  }
  BK.anim = a;
  const end = () => { if (BK.anim === a) BK.anim = null; t.remove(); if (!fwd) bkRender(); };
  a.onfinish = end; a.oncancel = end;
}
function bkOpen(from, page){
  if (BK.open) return;
  BK.open = true; BK.from = from || document.activeElement; BK.exp = new Set(); BK.view = null;
  $('deep').hidden = true;
  if (PLAY && !PLAY.paused){ BK.resume = true; playPause(true); } else BK.resume = false;
  const el = $('bkwrap'), bk = $('bkbook'), cv = $('bkcover');
  $('bkc1').textContent = STORY.book || 'Book One'; $('bkc2').textContent = STORY.title;
  el.hidden = false; el.style.pointerEvents = ''; el.classList.remove('in'); void el.offsetWidth; el.classList.add('in');
  BK.p = page == null ? 0 : page; BK.view = null; BK.cx = {about: false, books: new Set([BOOK]), ch: BOOK + ':' + Math.max(1, chapNo(cur)), play: false}; bkRender();
  bkLoad().then(() => { if (BK.open && !BK.anim) bkRerender(); });
  try { history.pushState({tlmBook: 1}, ''); } catch(e){}
  document.body.classList.add('bookopen');
  const s = from && from.getBoundingClientRect ? from.getBoundingClientRect() : null;
  if (REDUCED() || !bk.animate || !s || !s.width){ cv.hidden = true; }
  else {
    // the little book grows out of the button, then its cover turns open
    cv.hidden = false;
    const r = bk.getBoundingClientRect(), k = Math.max(0.06, s.width / r.width);
    const dx = s.left + s.width / 2 - (r.left + r.width / 2), dy = s.top + s.height / 2 - (r.top + r.height / 2);
    bk.animate([{transform: `translate(${dx}px, ${dy}px) scale(${k})`, opacity: .6}, {transform: 'none', opacity: 1}], {duration: 420, easing: 'cubic-bezier(.2,.7,.2,1)'});
    const ca = cv.animate([{transform: 'rotateY(0deg)'}, {transform: 'rotateY(0deg)', offset: .4}, {transform: 'rotateY(-178deg)'}], {duration: 1100, easing: 'ease-in-out'});
    ca.onfinish = ca.oncancel = () => { cv.hidden = true; };
  }
  setTimeout(() => { if (BK.open) $('bkx').focus({preventScroll: true}); }, 40);
}
function bkClose(how){
  if (!BK.open) return;
  BK.open = false; document.body.classList.remove('bookopen');
  if (BK.anim){ try { BK.anim.finish(); } catch(e){} }
  if (how !== 'pop' && history.state && history.state.tlmBook){ BK.skipPop = true; try { history.back(); } catch(e){ BK.skipPop = false; } }
  const el = $('bkwrap'), bk = $('bkbook'); el.style.pointerEvents = 'none';
  const end = () => { if (!BK.open){ el.hidden = true; el.style.pointerEvents = ''; } };
  if (REDUCED() || !bk.animate) end();
  else { const a = bk.animate([{transform: 'none', opacity: 1}, {transform: 'scale(.82)', opacity: 0}], {duration: 200, easing: 'ease-in'}); a.onfinish = a.oncancel = end; }
  if (BK.resume && how !== 'nav' && PLAY) playPause(false);
  BK.resume = false;
  if (how !== 'nav' && BK.from && BK.from.focus && document.contains(BK.from)) BK.from.focus({preventScroll: true});
}
addEventListener('popstate', () => { if (BK.skipPop){ BK.skipPop = false; return; } if (BK.open) bkClose('pop'); });
// a film that is playing is set aside (no zoom-out) when the book starts another line
function filmHalt(){
  if (!PLAY) return;
  cancelAnimationFrame(PLAY.raf); if (PLAY.audio){ PLAY.audio.onended = PLAY.audio.onerror = null; PLAY.audio.pause(); }
  if (SND.ctx && SND.ctx.state === 'suspended' && SND.on) SND.ctx.resume().catch(() => {});
  sndStop(0.4); PLAY = null; hideChoice(); vigHide(true); $('chapcard').hidden = true; clearTimeout(chapT);
}
// play chapter k from a line (r, i), or from where it was left (r == null), inside the tap so sound and fullscreen are allowed
async function bookPlay(k, r, i){
  sndEnsure(); filmHalt();
  if (k !== cur || MODE !== 'stop'){ enterCine(); await go(k); $('cyear').textContent = $('pill').textContent; if (MODE !== 'stop') return exitCine(); }
  let fresh = r === 'start' || (r === 'quick' && !i);
  if (r == null){ const p = posGet(STOP.year); if (p){ r = p.r; i = p.i; } else { r = chapReel(); i = 0; fresh = true; } }
  if (r === 'start'){ r = chapReel(); i = 0; }
  if (!reelBeats(r)) return exitCine();
  return fresh ? chapStart(r, 0) : playStart(r, +i || 0);
}
async function bookShow(k, what){
  if (PLAY || k !== cur || MODE !== 'stop') await go(k);
  const S = steps(); showStep(what === 'read' ? 1 : S.length - 1);
  if (NARROW()) setTimeout(() => $('ev').scrollIntoView({block: 'start', behavior: REDUCED() ? 'auto' : 'smooth'}), CINE_MS + 80);
}
$('bkpages').addEventListener('click', e => {
  const b = e.target.closest && e.target.closest('[data-act]'); if (!b) return;
  e.stopPropagation();
  const a = b.dataset.act, k = +b.dataset.k;
  if (a === 'acc'){ const x = b.dataset.x, open = b.getAttribute('aria-expanded') !== 'true', body = $('bkacc' + x);
    b.setAttribute('aria-expanded', String(open)); if (body) body.hidden = !open; open ? BK.exp.add(x) : BK.exp.delete(x); return; }
  if (a === 'page') return bkGo(+b.dataset.p);
  if (a === 'cabout'){ BK.cx.about = !BK.cx.about; return bkRerender(); }
  if (a === 'cbook'){ const id = b.dataset.book; if (BK.cx.books.has(id)) BK.cx.books.delete(id); else { BK.cx.books.add(id); bkLoadBook(id); } return bkRerender(); }
  if (a === 'cch'){ const key = b.dataset.key; BK.cx.ch = BK.cx.ch === key ? null : key; BK.cx.play = false; return bkRerender(); }
  if (a === 'cplay'){ BK.cx.play = !BK.cx.play; return bkRerender(); }
  if (a === 'cgo'){ const id = b.dataset.book, w = b.dataset.w, n = +b.dataset.ch || 1;
    if (id !== BOOK){ try { localStorage.setItem('tlm.lastbook', id); } catch(e){}
      bkClose('nav'); location.assign(location.pathname + '?' + (id !== 'jews' ? 'book=' + encodeURIComponent(id) + '&' : '') + 'ch=' + n + (w === 'quick' ? '&quick=1' : w === 'full' ? '&t=0' : '')); return; }
    bkClose('nav');
    if (w === 'explore') bookShow(k, 'explore'); else bookPlay(k, w === 'quick' ? 'quick' : 'start', 0);
    return; }
  if (a === 'book') return bkSetView(b.dataset.book);   // only marks the book and lists its chapters; the map stays
  if (a === 'gobook'){ const id = b.dataset.book; try { localStorage.setItem('tlm.lastbook', id); } catch(e){}
    bkClose('nav'); location.assign(location.pathname + '?' + (id && id !== 'jews' ? 'book=' + encodeURIComponent(id) + '&' : '') + 'ch=' + (+b.dataset.ch || 1)); return; }
  if (a === 'cpre'){ const id = b.dataset.book;
    if (id !== BOOK){ try { localStorage.setItem('tlm.lastbook', id); } catch(e){}
      bkClose('nav'); location.assign(location.pathname + '?' + (id !== 'jews' ? 'book=' + encodeURIComponent(id) + '&' : '') + 'prelude=1'); return; }
    bkClose('nav'); playPrelude(); return; }
  if (a === 'about'){   // Play under Intro / About: close the Index and play the site-wide Main Intro
    try { localStorage.setItem((window.__intro && window.__intro.KEY) || 'tlm.notice.v1', 'seen'); } catch(e){}
    bkClose('nav'); playSiteIntro(); return; }
  if (a === 'resume' && PLAY && k === cur){ bkClose(); return; }   // the film that was paused for the book goes on
  bkClose('nav');
  if (a === 'play'){ const d = BK.data[k]; if (d && d.quick && d.quick.beats && d.quick.beats.length) lenPick(d, k, w => bookPlay(k, w === 'quick' ? 'quick' : 'start', 0)); else bookPlay(k, 'start', 0); }
  else if (a === 'resume') bookPlay(k, null);
  else if (a === 'scene') bookPlay(k, b.dataset.r, +b.dataset.i);
  else if (a === 'read' || a === 'explore') bookShow(k, a);
});
$('bkpages').addEventListener('change', e => { if (e.target.matches && e.target.matches('input[data-skipintro]')) setSkipIntro(e.target.checked); if (e.target.matches && e.target.matches('input[data-recaps]')) setRecaps(e.target.checked); });
$('bkprev').onclick = e => { e.stopPropagation(); bkGo(BK.p - 1); };
$('bknext').onclick = e => { e.stopPropagation(); bkGo(BK.p + 1); };
$('bkx').onclick = e => { e.stopPropagation(); bkClose(); };
$('bkback').onclick = e => { e.stopPropagation(); bkClose(); };
// swipe: a mostly sideways drag on the page turns it (vertical drags scroll the page)
(() => { let sx = 0, sy = 0, st = 0, id = null;
  const P = $('bkpages');
  P.addEventListener('pointerdown', e => { id = e.pointerId; sx = e.clientX; sy = e.clientY; st = performance.now(); });
  P.addEventListener('pointerup', e => { if (e.pointerId !== id) return; id = null;
    const dx = e.clientX - sx, dy = e.clientY - sy;
    if (Math.abs(dx) > 50 && Math.abs(dx) > 1.5 * Math.abs(dy) && performance.now() - st < 900){ BK.swiped = performance.now(); } /* single-page Index: no page turning */ });
  P.addEventListener('pointercancel', () => { id = null; });
  // a swipe must not also press the button it started on
  P.addEventListener('click', e => { if (BK.swiped && performance.now() - BK.swiped < 400){ e.stopPropagation(); e.preventDefault(); } }, true);
})();
document.addEventListener('keydown', e => {
  if (!BK.open) return;
  if (e.key === 'Escape'){ e.preventDefault(); bkClose(); }
  else if (e.key === 'Tab'){ const f = [...$('bkbook').querySelectorAll('button:not([disabled])')].filter(b => b.offsetParent && !b.closest('[hidden]'));
    if (!f.length) return; const i = f.indexOf(document.activeElement); e.preventDefault(); f[(i < 0 ? 0 : i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus(); }
  else if (e.key === ' ' && !(e.target.closest && e.target.closest('button'))) e.preventDefault();
  else return;
  e.stopPropagation();
}, true);
// The sources popup: one for every line. A tap on the source line at the bottom of the subtitle box pauses the film
// and lists that line's sources: kind, citation, and when sources.json has them a description, links and free-licensed
// pictures (credit and license under each). It scrolls. X, a tap outside or Esc closes it; the film plays on if it was playing.
const SP = {open: false, resume: false, from: null};
const SRC_KIND = {primary: 'Primary source', archaeology: 'Archaeology', scholarship: 'Scholarship', tradition: 'Tradition', map: 'Map data'};
const safeUrl = u => /^https?:\/\//i.test(u || '') ? u : null;
const srcHost = u => { try { return new URL(u).hostname.replace(/^www\./, ''); } catch(e){ return u; } };
function srcEntry(k){
  const s = SRC[k]; if (!s) return '';
  const links = [...(safeUrl(s.url) ? [{url: s.url}] : []), ...(s.links || []).filter(l => l && safeUrl(l.url) && l.url !== s.url)];
  const imgs = (s.images || (s.image ? [s.image] : [])).filter(m => m && (safeUrl(m.url) || /^images\/[\w\/.-]+$/.test(m.url || '')));  // absolute http(s) or our own images/ folder
  return `<div class="sre" data-k="${esc(k)}">${SRC_KIND[s.kind] ? `<span class="srk">${esc(SRC_KIND[s.kind])}</span>` : ''}<p class="srt">${esc(s.t)}</p>` +
    (s.description ? `<p class="srd">${esc(s.description)}</p>` : '') +
    (links.length ? `<ul class="srl">${links.map(l => `<li><a href="${esc(l.url)}" target="_blank" rel="noopener noreferrer">${esc(l.label || srcHost(l.url))} ↗</a></li>`).join('')}</ul>` : '') +
    imgs.map(m => `<figure><img src="${esc(m.url)}" alt="${esc(m.alt || '')}" loading="lazy" decoding="async"><figcaption>${esc([m.caption, m.credit, m.license].filter(Boolean).join(' · '))}</figcaption></figure>`).join('') + '</div>';
}
function srcOpen(keys, from){
  if (!SRC_OK) return sourcesReady().then(() => srcOpen(keys, from));
  keys = (keys || []).filter(k => SRC[k]); if (!keys.length) return;
  if (!SP.open){ SP.resume = !!(PLAY && !PLAY.paused && !PLAY.wait); if (SP.resume) playPause(true); }
  SP.open = true; SP.from = from || document.activeElement;
  $('srcbody').innerHTML = keys.map(srcEntry).join(''); $('srcbody').scrollTop = 0;
  const w = $('srcwrap'); w.hidden = false; w.classList.remove('in'); void w.offsetWidth; w.classList.add('in');
  document.body.classList.add('srcopen');
  setTimeout(() => { if (SP.open) $('srcx').focus({preventScroll: true}); }, 30);
}
function srcClose(){
  if (!SP.open) return;
  SP.open = false; $('srcwrap').hidden = true; document.body.classList.remove('srcopen');
  if (SP.resume && PLAY && PLAY.paused) playPause(false);
  SP.resume = false;
  if (SP.from && SP.from.focus && SP.from.isConnected) SP.from.focus({preventScroll: true});
}
$('capsrc').addEventListener('click', e => { e.stopPropagation(); const k = (e.currentTarget.dataset.k || '').split(' ').filter(Boolean); if (k.length) srcOpen(k, e.currentTarget); });
$('srcx').onclick = e => { e.stopPropagation(); srcClose(); };
$('srcback').onclick = e => { e.stopPropagation(); srcClose(); };
$('srcwrap').addEventListener('pointerdown', e => e.stopPropagation());
document.addEventListener('keydown', e => {
  if (!SP.open) return;
  if (e.key === 'Escape'){ e.preventDefault(); srcClose(); }
  else if (e.key === 'Tab'){ const f = [$('srcx'), ...$('srcbody').querySelectorAll('a')]; const i = f.indexOf(document.activeElement); e.preventDefault(); f[(i < 0 ? 0 : i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus(); }
  else if (e.key === ' ' && !(e.target.closest && e.target.closest('button, a'))) e.preventDefault();
  else return;
  e.stopPropagation();
}, true);
const bkHere = () => MODE === 'soon' ? bkPageOf(cur) : MODE === 'stop' ? bkPageOf(cur) : 0;
$('capbook').onclick = e => { e.stopPropagation(); bkOpen(e.currentTarget, 0); };
$('bookbtn').onclick = e => { e.stopPropagation(); bkOpen(e.currentTarget, 0); };
(() => { // banner header tap -> artwork lightbox (Book Index lives on #bookbtn / #capbook)
  const lb = $('banlb'), img = $('banlbimg'), x = $('banlbx'), brand = document.querySelector('header.hdr > .brand');
  if (!lb || !brand) return; let back = null;
  const close = () => { if (lb.hidden) return; lb.hidden = true; document.removeEventListener('keydown', key, true); if (back && back.focus) back.focus(); };
  const key = e => { if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); close(); } else if (e.key === 'Tab') { e.preventDefault(); x.focus(); } };
  const open = e => { if (e) e.stopPropagation(); back = document.activeElement; if (!img.src) img.src = 'images/header-banner.webp'; lb.hidden = false; document.addEventListener('keydown', key, true); x.focus(); };
  brand.addEventListener('click', open); x.onclick = e => { e.stopPropagation(); close(); };
  lb.addEventListener('click', e => { if (e.target !== img) close(); });
  window.tlmBannerLb = { open, close };
})();

// Settings (gear, top-right): holds the text size selector; closes on outside click, Esc, or the close button
const bookRoman = b => { const R = {one:'I', two:'II', three:'III', four:'IV', five:'V', six:'VI', seven:'VII', eight:'VIII', nine:'IX', ten:'X'}; const m = /^Book\s+(\w+)$/i.exec(b || ''); return m && R[m[1].toLowerCase()] ? 'Book ' + R[m[1].toLowerCase()] : b; };
function setOpen(on){ const p = $('setpop'), b = $('setbtn'); if (!p || !b) return; p.hidden = !on; b.setAttribute('aria-expanded', on ? 'true' : 'false'); if (on){ const f = p.querySelector('button[aria-pressed="true"]') || p.querySelector('button'); if (f) f.focus({preventScroll: true}); } }
if ($('setbtn')){
  $('setbtn').onclick = e => { e.stopPropagation(); setOpen($('setpop').hidden); };
  $('setclose').onclick = e => { e.stopPropagation(); setOpen(false); $('setbtn').focus({preventScroll: true}); };
  $('setpop').addEventListener('click', e => e.stopPropagation());
  document.addEventListener('pointerdown', e => { if (!$('setpop').hidden && !e.target.closest('#setpop, #setbtn')) setOpen(false); }, true);
  addEventListener('keydown', e => { if (e.key === 'Escape' && !$('setpop').hidden){ e.preventDefault(); e.stopImmediatePropagation(); setOpen(false); $('setbtn').focus({preventScroll: true}); } }, true);
}

window.__app = { get regions(){ return {...REGION}; }, viewBox, get scaleExtent(){ return zoom.scaleExtent(); }, fly: (c, k) => { svg.interrupt(); const p = projection(c), [w, h] = size(); svg.call(zoom.transform, d3.zoomIdentity.translate(w / 2, h / 2).scale(k).translate(-p[0], -p[1])); },
  get relief(){ return RELIEF ? [...gRelief.node().querySelectorAll('image.relief:not(.old)')].map(e => e.dataset.k) : null; }, srcOpen, srcClose, get srcIsOpen(){ return SP.open; }, camTarget, vigSlot: () => VIGSLOT, get vigBig(){ return VIG_BIG; }, openObj, closeObj, showStep, go, playStart, playPause, playStop, seek: i => PLAY && seek(i), vigZoom,
  get step(){ return step; }, get K(){ return K; }, get open(){ return openId; }, get mode(){ return MODE; }, get cur(){ return cur; },
  get explored(){ return [...EXPLORED]; }, get keys(){ return [...KEYSET]; },
  get play(){ return PLAY ? {i: PLAY.i, n: PLAY.beats.length, paused: PLAY.paused, reel: PLAY.reel, hold: !!(PLAY.hold || PLAY.wait), chapter: chapterAt(PLAY.reel, PLAY.i).n, choice: !$('choice').hidden} : null; },
  get voice(){ return {on: VOICE, playing: !!(PLAY && PLAY.audio && !PLAY.audio.paused), src: PLAY && PLAY.audio ? PLAY.audio.src : null}; }, setVoice,
  parts: () => parts().map((x, n) => ({n: n + 1, k: x.k, year: x.s.year, done: partDone(x.s.year)})), partStart,
  chapters: r => reelChapters(r || 'play').map(c => ({n: c.n, title: c.title, i: c.i, end: c.end, ms: c.ms})), resume: r => resumeGet(r || 'play'), pos: y => posGet(y === undefined ? STOP && STOP.year : y),
  set speed(v){ setSpeed(v); }, projection,
  get cine(){ return CINE ? {full: !!CINE.full, fs: !!document.fullscreenElement, idle: document.body.classList.contains('idle')} : null; }, filmFree, wake, ctlHide,
  get cc(){ return CC; }, setCC, enterCine, exitCine, IDLE_MS,
  get snd(){ return {on: SND.on, ctx: SND.ctx ? SND.ctx.state : null, phase: SND.phase, target: SND.target, gain: SND.bus ? SND.bus.gain.value : null,
    amb: SND.amb ? SND.amb.name : null, shots: SND.shots.map(o => o.name), loaded: Object.keys(SND.buf).sort()}; }, setSnd,
  plan: i => PLAY ? beatPlan(PLAY.beats[i]) : null, gap: i => PLAY ? breathMs(PLAY.beats[i]) : null, get audioEl(){ return PLAY ? PLAY.audio : null; }, get audioSkips(){ return PLAY ? PLAY.audioSkips || 0 : 0; }, STALL_MS, get clock(){ return PLAY ? PLAY.clock : null; },
  capFit, get capH(){ return parseFloat(getComputedStyle($('capsub')).getPropertyValue('--caph')) || 0; },
  get time(){ return $('captime').textContent; }, timeRef: () => timeRef().text, lineRef: ln => lineRef(String(ln)).text, get lastRef(){ return LASTREF ? LASTREF.text : null; }, reportNow: () => reportNow(), reportFor: ln => reportHref(ln == null ? timeRef() : lineRef(String(ln))),
  get deep(){ return DEEPAT; }, bookPlay, get lenPick(){ return LP.open; }, get xend(){ return XEND; }, get ended(){ return !!(PLAY && PLAY.ended); }, exploreEnd, storyNext, quickLen: () => quickBeats() ? playTotal('quick') : 0, get skipIntro(){ return SKIPI; }, setSkipIntro, get recaps(){ return RECAPS; }, setRecaps, recapDue, chapStart, capMenu,
  get book(){ const P = bkPages(); return {open: BK.open, page: BK.p, pages: P.length, type: P[BK.p] && P[BK.p].type, k: P[BK.p] && P[BK.p].k, turning: !!BK.anim}; },
  seenKey, seen: y => [...seenGet(y == null ? STOP.year : y)], bookOpen: p => bkOpen($('bookbtn'), p), bookClose: () => bkClose(), bookGo: p => bkGo(p), get bookId(){ return BOOK; }, get books(){ return BOOKS; }, switchBook, get fly(){ return FLY; }, playSiteIntro, playPrelude };

// donations: hidden until data/site.json has a donateUrl (https only)
// "Report an error" works the same way with reportUrl
getJSON('data/site.json').then(c => { SITE = c || {}; [['donateUrl', 'donate'], ['reportUrl', 'report']].forEach(([k, id]) => { const u = c && c[k]; if (typeof u === 'string' && /^https:\/\//.test(u)){ const a = $(id); a.href = id === 'report' && typeof c.reportPost === 'string' && /^https:\/\//.test(c.reportPost) ? c.reportPost : u; a.hidden = false; } }); if (!(c && c.reportUrl) && c && typeof c.reportPost === 'string' && /^https:\/\//.test(c.reportPost)){ $('report').href = c.reportPost; $('report').hidden = false; } }).catch(() => {});
const ATLAS = (/^[a-z]{2,20}$/.exec(new URLSearchParams(location.search).get('world') || '') || [])[0];
async function atlasOpen(w){
  document.body.classList.add('atlas'); applyWorld(w);
  const [topo, tcfg] = await Promise.all([getJSON(near().vector), getJSON(w.terrain).catch(() => null)]);
  const near1 = (a, b) => a.every((x, i) => Math.abs(x - b[i]) < 1e-6);
  if (tcfg && tcfg.grid && near1(tcfg.grid.parallels, projection.parallels()) && near1(tcfg.grid.rotate, projection.rotate())) addRelief(tcfg);
  const o = topo.objects, land = rewindAll(d3.feature(topo, o.land));
  gLand.append('path').datum(land).attr('class','land');
  gLand.selectAll('path.lake').data(smoothGeo(rewindAll(d3.feature(topo, o.lakes))).features).join('path').attr('class','lake');
  gLand.selectAll('path.river').data(smoothGeo(d3.feature(topo, o.rivers)).features).join('path').attr('class', riverClass);
  gLand.append('path').datum(coastOf(land, [near().bbox])).attr('class','coast');
  REGION[near().id] = 'ok';
  $('stitle').textContent = w.name || 'Map'; $('chapter').textContent = w.note || '';
  $('vp').setAttribute('aria-label', 'Map of ' + (w.name || 'the world') + '. Plus and minus zoom, arrow keys pan.');
  fit();
  mapReady();
}
(async function init(){
  BOOKS = await getJSON('data/books.json').catch(() => null);
  const bList = BOOKS && Array.isArray(BOOKS.books) ? BOOKS.books : [];
  const defBook = (BOOKS && BOOKS.default) || 'jews';
  const bMeta = bList.find(b => b.id === BOOK) || bList.find(b => b.id === defBook);
  if (bMeta){ BOOK = bMeta.id; STORY_URL = bMeta.story; } else { BOOK = 'jews'; STORY_URL = 'data/stories/jews/story.json'; }
  if (REQ_BOOK) { try { localStorage.setItem('tlm.lastbook', BOOK); } catch(e){} }
  const [base, story, lib] = await Promise.all([getJSON('data/base.topo.json'), getJSON(STORY_URL), getJSON('data/objects/near-east.json')]);
  STORY = story; OBJS = lib.objects; OBJS.forEach(o => OBJ[o.id] = o);
  document.title = `${STORY.site} · ${STORY.title}`; $('stitle').textContent = STORY.title;
  // each book in the series brings its own accent colours (story.json "theme"), on the shared leather-and-paper look
  Object.entries(STORY.theme || {}).forEach(([k, v]) => { if (/^[a-z-]+$/.test(k) && /^#[0-9a-f]{3,8}$/i.test(v)) document.documentElement.style.setProperty('--' + k, v); });
  if (STORY.book) $('sbook').textContent = bookRoman(STORY.book);
  // Sync the About notice (#intro) to the active book
  const notice = $('notice');
  if (notice){
    const kSpans = notice.querySelectorAll('.kicker span');
    if (kSpans.length >= 3){ kSpans[1].textContent = STORY.book || 'Book One'; kSpans[2].textContent = STORY.title; }
  }
  const wj = await getJSON('data/world.json').catch(() => null);
  // ?world=americas: a second map world with its own projection, coast and relief (data/world.json "worlds"), shown
  // as a plain map for now (no story stops there yet); the story always runs on the main world
  const alt = ATLAS && wj && wj.worlds && wj.worlds[ATLAS];
  if (alt) return atlasOpen(alt);
  const o = base.objects;
  applyWorld(wj);
  if (Array.isArray(STORY.home)) VIEW.coordinates = STORY.home;
  const tcfg = await getJSON((wj && wj.terrain) || 'data/terrain.json').catch(() => null);
  // the relief tiles are baked in one projection: only use them when the map is in the same one
  const near1 = (a, b) => a.every((x, i) => Math.abs(x - b[i]) < 1e-6);
  if (tcfg && tcfg.grid && near1(tcfg.grid.parallels, projection.parallels()) && near1(tcfg.grid.rotate, projection.rotate())) addRelief(tcfg);
  const baseLand = rewindAll(d3.feature(base, o.land));
  gLand.append('path').datum(baseLand).attr('class','land');
  landClip.datum(baseLand);
  const lakes = smoothGeo(rewindAll(d3.feature(base, o.lakes))).features;
  gLand.selectAll('path.lake').data(lakes).join('path').attr('class','lake');
  lakes.forEach(f => (LAKES[f.properties.name] = LAKES[f.properties.name] || []).push(f));
  const rivers = smoothGeo(d3.feature(base, o.rivers)).features;
  gLand.selectAll('path.river').data(rivers).join('path').attr('class', riverClass);
  rivers.forEach(f => (RIVERS[f.properties.name] = RIVERS[f.properties.name] || []).push(f));
  gLand.append('path').datum(coastOf(baseLand, [near().bbox])).attr('class','coast');
  REGION[near().id || 'near-east'] = 'ok';
  placeObjects();
  fit();
  if (!RELIEF) mapReady(); else setTimeout(mapReady, 4000);
  buildTrack();
  const dk = DEEP && parts()[DEEP.ch - 1];
  await go(dk ? dk.k : STORY.stops.findIndex(s => s.file));
  if (DEEP) deepOpen();
  else if (new URLSearchParams(location.search).get('prelude') === '1' && STORY.prelude) playPrelude();
  setTimeout(() => sourcesReady(), 2500);
  addEventListener('pointerdown', () => sourcesReady(), {once: true, capture: true});
})();
addEventListener('resize', () => { if (CINE){ if (CINE.full) refitKeep(); } else { fit(); redrawZones(); } });

// v5 header: tapping the book title opens the Index too
