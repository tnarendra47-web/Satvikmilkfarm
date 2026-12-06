// "From milk to ghee" cascade: Watercolor Brush, 1080x1920, a seamless 8 s loop.
const cv = document.getElementById('c'), ctx = cv.getContext('2d');
window.DUR = 8;
const GOLD = '#C9A24B', PL2 = '#393045';
const COPPER = ['#c0703f', '#8e4a28', '#e3a47a'], CLAY = ['#a9603a', '#6f3a22', '#cf8d62'], BRASS = ['#c99a3c', '#8a6420', '#ecd08a'];
const MILK = '#f8f3e8', CURD = '#f3ecdc', BUTTER = '#f2df9a', GHEE = '#e3a326';
const X = 590, SK = .75;
let PAPER_IMG, LOGO, BG, SP = {};
const load = src => new Promise((ok, err) => { const i = new Image(); i.onload = () => ok(i); i.onerror = err; i.src = src; });

function washPoly(c, pts, fill, a, passes = 3, jit = 3) {
  for (let p = 0; p < passes; p++) {
    c.beginPath(); pts.forEach(([x, y], i) => { const xx = x + rnd(-jit, jit), yy = y + rnd(-jit, jit); i ? c.lineTo(xx, yy) : c.moveTo(xx, yy); });
    c.closePath(); c.globalAlpha = a / passes * 1.6; c.fillStyle = fill; c.fill();
  }
  c.globalAlpha = 1;
}
const ell = (cx, cy, rx, ry, n = 40, a0 = 0, a1 = Math.PI * 2) => { const o = []; for (let i = 0; i <= n; i++) { const a = lerp(a0, a1, i / n); o.push([cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]); } return o; };

// a vessel: outline from a half-width profile f(s), s = 0 at the rim to 1 at the base
function vessel(c, cx, top, w, h, f, pal, content, o = {}) {
  const L = [], R = [], n = 30;
  for (let i = 0; i <= n; i++) { const s = i / n, hw = w / 2 * f(s); L.push([cx - hw, top + s * h]); R.push([cx + hw, top + s * h]); }
  const rimW = w / 2 * f(0), baseW = w / 2 * f(1), ry = rimW * .26;
  const body = [...L, ...ell(cx, top + h, baseW, baseW * .22, 16, Math.PI, 0).reverse(), ...R.reverse()];
  washPoly(c, body, pal[0], .92, 4, 2);
  // shading on the right, glow on the left
  const sh = []; for (let i = 0; i <= n; i++) { const s = i / n, hw = w / 2 * f(s); sh.push([cx + hw * .25, top + s * h]); }
  for (let i = n; i >= 0; i--) { const s = i / n, hw = w / 2 * f(s); sh.push([cx + hw, top + s * h]); }
  washPoly(c, sh, pal[1], .45, 3, 2);
  for (let k = 0; k < 2; k++) { const pts = []; for (let i = 2; i <= n - 3; i++) { const s = i / n, hw = w / 2 * f(s); pts.push([cx - hw * (.62 - k * .14), top + s * h]); } drawS(c, mk(pts, 7 - k * 2, pal[2], { a: .55, nb: 3 })); }
  // bands (copper/brass rings or clay lines)
  for (const s of o.bands || []) { const hw = w / 2 * f(s); drawS(c, mk(ell(cx, top + s * h, hw * .98, hw * .2, 18, .1, Math.PI - .1), 3, pal[1], { prof: 'even', nb: 0, a: .7 })); }
  // inside of the mouth, then the contents
  washPoly(c, ell(cx, top, rimW, ry), pal[1], .95, 3, 1);
  if (content) washPoly(c, ell(cx, top + ry * .35, rimW * .9, ry * .78), content, .98, 4, 1);
  // ink rim and edges
  drawS(c, mk(ell(cx, top, rimW, ry, 36), 3.2, INK2, { prof: 'even', nb: 0, a: .75, rough: .3 }));
  drawS(c, mk(L.slice().reverse().reverse(), 2.6, INK2, { prof: 'even', nb: 0, a: .55 }));
  drawS(c, mk(R.slice().reverse(), 2.6, INK2, { prof: 'even', nb: 0, a: .55 }));
  return { cx, top, w, h, rimW, ry, bot: top + h + baseW * .22 };
}
function spriteOf(fn, x0, y0, w, h) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.translate(-x0, -y0); const r = fn(g); return { c, x0, y0, r }; }

const V = {};
function build() {
  withSeed(5, () => {
    // backdrop: warm room light, a window, a table
    BG = document.createElement('canvas'); BG.width = W; BG.height = H; const g = BG.getContext('2d');
    g.drawImage(PAPER_IMG, 0, 0); g.setTransform(1, 0, 0, 1, 0, 0); return;
    washPoly(g, [[0, 0], [W, 0], [W, H], [0, H]], '#d9b68b', .22, 3, 0);
    washPoly(g, [[620, 120], [1010, 140], [1000, 760], [640, 740]], '#f6e7c4', .5, 3, 8);
    for (const x of [760, 880]) drawS(g, mk(qcurve(x, 140, x + 6, 750, 4, 12), 10, '#a7825a', { a: .4, nb: 3 }));
    drawS(g, mk(qcurve(640, 440, 1005, 450, 3, 12), 10, '#a7825a', { a: .4, nb: 3 }));
    washPoly(g, [[0, 1480], [W, 1450], [W, H], [0, H]], '#8a5a3a', .45, 3, 6);
    for (let i = 0; i < 9; i++) { const y = rnd(1500, 1880); drawS(g, mk(qcurve(-20, y, W + 20, y + rnd(-20, 20), rnd(-10, 10), 16), rnd(10, 24), pick(['#6f4529', '#9b6a46']), { a: rnd(.15, .3) })); }
    // soft shadows of the shelf of vessels
    washPoly(g, ell(X + 20, 1600, 260, 34), '#5a3a26', .35, 3, 2);
  });
  withSeed(7, () => {
    const pot = s => .94 + .1 * Math.sin(s * Math.PI) - s * .12;
    const handi = s => .78 + .4 * Math.sin(Math.min(1, s * 1.15) * Math.PI) - .1 * s;
    const matka = s => s < .12 ? .62 + s * 1.2 : .7 + .42 * Math.sin((s - .12) / .88 * Math.PI) - .18 * s;
    const bowl = s => 1 - .55 * s * s;
    const kadhai = s => Math.sqrt(Math.max(0, 1 - s * s * .9));
    SP.lota = spriteOf(g => { g.translate(705, 190); g.rotate(-2.1); const v = vessel(g, 0, -60, 120, 110, s => s < .2 ? .7 - s : .5 + .55 * Math.sin((s - .2) / .8 * Math.PI) - .15 * s, COPPER, MILK, { bands: [.35] }); return v; }, 560, 40, 300, 300);
    SP.pot = spriteOf(g => vessel(g, X, 345, 230, 105, pot, COPPER, MILK, { bands: [.2, .85] }), X - 150, 300, 300, 200);
    SP.curd = spriteOf(g => vessel(g, X, 530, 190, 115, handi, CLAY, CURD, { bands: [.18] }), X - 150, 490, 300, 200);
    SP.bilona = spriteOf(g => vessel(g, X, 715, 170, 150, matka, CLAY, '#efe6d2', { bands: [.1, .55] }), X - 160, 680, 320, 230);
    SP.bowl = spriteOf(g => {
      const v = vessel(g, X, 925, 240, 72, bowl, BRASS, BUTTER, { bands: [.3] });
      // butter mound
      for (let i = 0; i < 26; i++) { const a = rnd(Math.PI, Math.PI * 2), r = rnd(0, 80); const x = X + Math.cos(a) * r, y = 925 + Math.sin(a) * r * .45; drawS(g, mk(qcurve(x - 14, y, x + 14, y + rnd(-6, 6), rnd(-8, 8), 6), rnd(16, 30), pick(['#f6e7ae', '#efd98a', '#fbf0c8']), { prof: 'leaf', a: .9, nb: 2 })); }
      return v;
    }, X - 160, 840, 320, 200);
    SP.kadhai = spriteOf(g => {
      for (const s of [-1, 1]) drawS(g, mk(ell(X + s * 152, 1085, 22, 16, 14, s > 0 ? -1.4 : 1.7, s > 0 ? 1.6 : 4.6), 7, BRASS[1], { prof: 'even', nb: 0, a: .9 }));
      return vessel(g, X, 1085, 290, 68, kadhai, BRASS, GHEE, { bands: [] });
    }, X - 200, 1040, 400, 170);
    // jar: glass, filled with ghee, Satvik label
    SP.jar = spriteOf(g => {
      const top = 1230, bot = 1590, w = 330;
      const body = [[X - w / 2, top + 30], [X + w / 2, top + 30], [X + w / 2, bot - 20], ...ell(X, bot - 20, w / 2, 26, 16, 0, Math.PI), [X - w / 2, top + 30]];
      washPoly(g, body, '#f0dca8', .35, 3, 1);
      const fill = [[X - w / 2 + 6, top + 60], [X + w / 2 - 6, top + 60], [X + w / 2 - 6, bot - 22], ...ell(X, bot - 22, w / 2 - 6, 24, 16, 0, Math.PI), [X - w / 2 + 6, top + 60]];
      washPoly(g, fill, GHEE, .9, 4, 1); washPoly(g, fill.map(([x, y]) => [x > X ? lerp(X + 40, x, 1) : X + 40, y]), '#b8781a', .35, 3, 1);
      for (let i = 0; i < 40; i++) { const x = X + rnd(-w / 2 + 20, w / 2 - 20), y = rnd(top + 80, bot - 40); drawS(g, mk(qcurve(x, y, x + rnd(-8, 8), y + rnd(4, 10), 0, 3), rnd(3, 6), '#f5c95a', { prof: 'leaf', a: .5, nb: 0 })); }
      washPoly(g, ell(X, top + 60, w / 2 - 6, 26), '#f0bb45', .95, 3, 1);
      drawS(g, mk(qcurve(X - w / 2 + 34, top + 90, X - w / 2 + 40, bot - 60, 6, 16), 16, '#fff6dc', { a: .45, nb: 4 }));
      // lid rim (open jar) and glass edges
      drawS(g, mk(ell(X, top + 30, w / 2, 30, 36), 4, '#9c7a40', { prof: 'even', nb: 0, a: .8 }));
      drawS(g, mk([[X - w / 2, top + 30], [X - w / 2, bot - 20]], 3, '#9c7a40', { prof: 'even', nb: 0, a: .6 }));
      drawS(g, mk([[X + w / 2, top + 30], [X + w / 2, bot - 20]], 3, '#9c7a40', { prof: 'even', nb: 0, a: .6 }));
      // label
      const ly0 = 1365, ly1 = 1535;
      washPoly(g, [[X - w / 2 + 8, ly0], [X + w / 2 - 8, ly0], [X + w / 2 - 8, ly1], [X - w / 2 + 8, ly1]], '#fbf6ea', .98, 4, 1);
      drawS(g, mk([[X - w / 2 + 14, ly0 + 8], [X + w / 2 - 14, ly0 + 8]], 3, GOLD, { prof: 'even', nb: 0, a: .9 }));
      drawS(g, mk([[X - w / 2 + 14, ly1 - 8], [X + w / 2 - 14, ly1 - 8]], 3, GOLD, { prof: 'even', nb: 0, a: .9 }));
      g.save(); g.globalCompositeOperation = 'multiply'; const lw = 130, lh = lw * 856 / 959; g.drawImage(LOGO, X - lw / 2, ly0 + 14, lw, lh); g.restore();
      g.font = '700 22px Poppins'; g.textAlign = 'center'; g.fillStyle = PL2; g.fillText('DESI GHEE', X, ly1 - 22);
      return { top, bot };
    }, X - 210, 1180, 420, 460);
  });
}
// a pouring stream with highlights flowing down; periodic in t (period 0.8 s)
function stream(x0, y0, x1, y1, w, col, t, bend = 0) {
  const pts = qcurve(x0, y0, x1, y1, bend, 18);
  ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const wob = i => Math.sin(i * .9 + t * Math.PI * 2 / .8 * 2) * 1.2;
  ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x + wob(i), y) : ctx.moveTo(x, y));
  ctx.strokeStyle = rgba(col, .96); ctx.lineWidth = w; ctx.stroke();
  ctx.strokeStyle = rgba(INK2, .18); ctx.lineWidth = w + 3; ctx.globalCompositeOperation = 'destination-over'; ctx.stroke(); ctx.globalCompositeOperation = 'source-over';
  const L = Math.hypot(x1 - x0, y1 - y0), ph = (t / .8 % 1) * 40;
  ctx.setLineDash([10, 30]); ctx.lineDashOffset = -ph;
  ctx.beginPath(); pts.forEach(([x, y], i) => i ? ctx.lineTo(x - w * .2 + wob(i), y) : ctx.moveTo(x - w * .2, y));
  ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = w * .3; ctx.stroke(); ctx.setLineDash([]);
  ctx.restore();
  // ripple rings where it lands (period 0.8 s, two rings offset)
  for (const k of [0, .5]) { const u = ((t / .8) + k) % 1; ctx.beginPath(); ctx.ellipse(x1, y1 + 2, 6 + u * 34, (6 + u * 34) * .26, 0, 0, 7); ctx.strokeStyle = rgba('#ffffff', .5 * (1 - u)); ctx.lineWidth = 2; ctx.stroke(); }
}
function label(txt, y, t, i) {
  ctx.save(); ctx.font = '600 46px Poppins'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
  ctx.shadowColor = rgba(PAPER, .95); ctx.shadowBlur = 14; ctx.fillStyle = rgba(INK, .9);
  const lines = txt.split('\n'); lines.forEach((l, k) => ctx.fillText(l, 70, y + (k - (lines.length - 1) / 2) * 50));
  ctx.restore();
  const wv = 150; drawS(ctx, withSeed(100 + i, () => mk(qcurve(72, y + lines.length * 25 + 14, 72 + wv, y + lines.length * 25 + 12, 3, 10), 5, GOLD, { a: .9, nb: 2 })));
}
function flame(x, y, t, s = 1) {
  const f = 1 + .12 * Math.sin(t * Math.PI * 2 / .4 + x) + .06 * Math.sin(t * Math.PI * 2 / .2 + x * 2);
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s * f);
  for (const [c, k, a] of [['#e8742a', 1, .8], ['#f6b23c', .7, .9], ['#3f7fd0', .3, .7]]) {
    ctx.beginPath(); ctx.moveTo(0, -38 * k); ctx.bezierCurveTo(16 * k, -18 * k, 18 * k, 0, 0, 6 * k); ctx.bezierCurveTo(-18 * k, 0, -16 * k, -18 * k, 0, -38 * k);
    ctx.fillStyle = rgba(c, a); ctx.fill();
  }
  ctx.restore();
}
function steam(x, y, t) {
  ctx.save(); ctx.lineCap = 'round';
  for (let j = 0; j < 3; j++) {
    const u = ((t / 2) + j / 3) % 1; ctx.beginPath();
    for (let i = 0; i <= 12; i++) { const yy = y - i * 7 - u * 60, xx = x + (j - 1) * 46 + Math.sin(i * .6 + j + u * 6) * 8; i ? ctx.lineTo(xx, yy) : ctx.moveTo(xx, yy); }
    ctx.strokeStyle = rgba('#ffffff', .55 * Math.sin(u * Math.PI)); ctx.lineWidth = 6; ctx.stroke();
  }
  ctx.restore();
}
const blit = s => ctx.drawImage(s.c, s.x0, s.y0);
const TX = [];
function scene(t) {
  t = ((t % DUR) + DUR) % DUR;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(BG, 0, 0);
  ctx.setTransform(SK, 0, 0, SK, 540 * (1 - SK), 445 - 130 * SK);
  // top → bottom; each stream is drawn before the vessel it falls into, so it disappears into the mouth
  blit(SP.lota);
  stream(650, 232, X, 352, 13, MILK, t, 18);
  blit(SP.pot); steam(X, 330, t);
  stream(X, 458, X, 538, 11, MILK, t);
  blit(SP.curd);
  stream(X, 652, X, 722, 13, CURD, t);
  // bilona: matka with a churning stick that turns back and forth (period 1.6 s)
  blit(SP.bilona);
  { const a = Math.sin(t * Math.PI * 2 / 1.6) * .9; ctx.save(); ctx.strokeStyle = '#7a4a2a'; ctx.lineCap = 'round'; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(X, 660); ctx.lineTo(X, 735); ctx.stroke();
    ctx.beginPath(); ctx.arc(X, 662, 9, 0, 7); ctx.fillStyle = '#5c3720'; ctx.fill(); for (let k = 0; k < 3; k++) { const yy = 680 + k * 16, ph = a + k; ctx.beginPath(); ctx.moveTo(X - 5, yy); ctx.lineTo(X + 5, yy + 4 * Math.sin(ph)); ctx.strokeStyle = '#c9a070'; ctx.lineWidth = 3; ctx.stroke(); } ctx.strokeStyle = '#7a4a2a';
    ctx.beginPath(); ctx.ellipse(X, 718, 30 * Math.abs(Math.cos(a)) + 4, 8, 0, 0, 7); ctx.strokeStyle = rgba('#ffffff', .6); ctx.lineWidth = 3; ctx.stroke(); ctx.restore(); }
  stream(X, 885, X, 905, 12, BUTTER, t);
  blit(SP.bowl);
  stream(X, 1005, X, 1088, 11, BUTTER, t);
  flame(X - 80, 1180, t, 1); flame(X + 80, 1180, t, 1); flame(X, 1186, t, .8);
  blit(SP.kadhai);
  stream(X, 1172, X, 1292, 12, GHEE, t);
  blit(SP.jar);
  // labels down the left
  const LB = [['Milk', 220], ['Boiled\nMilk', 400], ['Curd', 590], ['Bilona', 790], ['Makhan', 945], ['Ghee', 1110]];
  LB.forEach(([s, y], i) => label(s, y, t, i));
  TX.length = 0; LB.forEach(([s, y], i) => TX.push({ id: 'l' + i, text: s.replace('\n', ' '), x0: 60, y0: y - 50, x1: 330, y1: y + 50 }));
}
window.render = scene;
window.TEXTS = t => { scene(t); return TX.slice(); };
(async () => {
  for (const w of [500, 600, 700]) await document.fonts.load(`${w} 40px Poppins`);
  await document.fonts.ready;
  PAPER_IMG = await load('bg_reel.png'); LOGO = await load('logo.png');
  build(); window.READY = true;
})();
