// Day 2 reel "Asli ya Nakli? The shake test": Watercolor Brush, 1080x1920, 27 s.
const cv = document.getElementById('c'), ctx = cv.getContext('2d');
const POST = location.search.includes('post=1');
window.DUR = 28.5;
const PL = '#504360', PL2 = '#393045', PLD = '#2a2233', GOLD = '#C9A24B', MILK = '#f6f0e4';
const PLATE = [[170, 560], [910, 560], [930, 1290], [150, 1290]], CX = 540, CY = 925;
const AX = 385, BX = 695, Y0 = 690;
let POST_BG, PAPER_IMG, LOGO, PLATE_SP, TRAIL_A, TRAIL_B;
const SK = .9, GOLD2 = '#AC8E5C';
const load = src => new Promise((ok, err) => { const i = new Image(); i.onload = () => ok(i); i.onerror = err; i.src = src; });

function washPoly(c, pts, fill, a, passes = 3, jit = 5) {
  for (let p = 0; p < passes; p++) {
    c.beginPath(); pts.forEach(([x, y], i) => { const xx = x + rnd(-jit, jit), yy = y + rnd(-jit, jit); i ? c.lineTo(xx, yy) : c.moveTo(xx, yy); });
    c.closePath(); c.globalAlpha = a / passes * 1.6; c.fillStyle = fill; c.fill();
  }
  c.globalAlpha = 1;
}
function edgePts(a, b, n = 24) { const o = []; for (let i = 0; i <= n; i++) { const t = i / n; o.push([lerp(a[0], b[0], t), lerp(a[1], b[1], t)]); } return o; }
function buildPlate() {
  const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
  withSeed(11, () => {
    // densify outline so the wash edge wobbles
    const ring = []; for (let i = 0; i < 4; i++) ring.push(...edgePts(PLATE[i], PLATE[(i + 1) % 4], 30).slice(0, -1));
    washPoly(g, ring, PL, .9, 4, 4);
    washPoly(g, ring.map(([x, y]) => [lerp(x, CX, .04), lerp(y, CY, .04)]), PL2, .35, 3, 6);
    // brush texture: long slightly diagonal strokes across the plate
    for (let i = 0; i < 26; i++) {
      const y = rnd(590, 1260), x0 = rnd(175, 260), x1 = rnd(820, 905);
      drawS(g, mk(qcurve(x0, y, x1, y + rnd(-14, 14), rnd(-10, 10), 14), rnd(18, 46), pick([PL2, PL, '#5d4f6e']), { a: rnd(.18, .4), rough: .3 }));
    }
    // sheen: a pale dry-brush streak (polished surface)
    for (let i = 0; i < 3; i++) drawS(g, mk(qcurve(230 + i * 26, 600, 330 + i * 30, 1240, 18, 16), 10 + i * 4, '#9d90ad', { a: .16, nb: 4 }));
    // slab thickness at the bottom + ink rim
    const th = [[150, 1290], [930, 1290], [926, 1318], [156, 1318]];
    washPoly(g, th, PLD, .9, 3, 2);
    for (let i = 0; i < 4; i++) drawS(g, mk(edgePts(PLATE[i], PLATE[(i + 1) % 4], 20), 4.5, INK2, { prof: 'even', nb: 0, a: .7, rough: .4 }));
  });
  return c;
}
// the slow drop's milky trail (strokes), the fast drop's faint streak
function buildTrails() {
  TRAIL_A = withSeed(21, () => { const L = []; for (let k = 0; k < 3; k++) L.push(mk(qcurve(AX + rnd(-3, 3), Y0, AX + 6 + rnd(-4, 4), 980, rnd(-8, 8), 30), 38 - k * 9, MILK, { prof: 'even', a: .55 + k * .12, rough: .28, nb: 5 })); return L; });
  TRAIL_B = withSeed(22, () => [mk(qcurve(BX, Y0, BX - 4, 1290, 4, 30), 7, MILK, { prof: 'tip', a: .35, nb: 0 })]);
}
const yA = t => lerp(Y0, 975, eo(seg(t, 10.5, 16.8)) * .25 + ss(seg(t, 10.5, 16.8)) * .75);
const yB = t => lerp(Y0, 1350, ei(seg(t, 10.5, 11.9)));

function drop(x, y, r, stretch, col, a = 1) {
  ctx.save(); ctx.globalAlpha = a; ctx.beginPath();
  const top = y - r * (1 + stretch * 1.6);
  ctx.moveTo(x, top);
  ctx.bezierCurveTo(x + r * .35, top + r * .9, x + r, y - r * .2, x + r, y + r * .15);
  ctx.arc(x, y + r * .15, r, 0, Math.PI);
  ctx.bezierCurveTo(x - r, y - r * .2, x - r * .35, top + r * .9, x, top);
  ctx.fillStyle = col; ctx.fill();
  ctx.strokeStyle = rgba(INK, .18 * a); ctx.lineWidth = 2; ctx.stroke();
  ctx.beginPath(); ctx.ellipse(x - r * .35, y - r * .15, r * .18, r * .3, -.4, 0, 7); ctx.fillStyle = rgba('#ffffff', .5 * a); ctx.fill();
  ctx.restore();
}
function hand(txt, x, y, p, o = {}) {
  if (p <= 0) return;
  ctx.save(); ctx.font = `${o.w || 500} ${Math.round((o.size || 44) * .74)}px Poppins`; ctx.textAlign = o.align || 'left'; ctx.textBaseline = 'middle';
  const w = ctx.measureText(txt).width, x0 = o.align === 'right' ? x - w : o.align === 'center' ? x - w / 2 : x;
  ctx.beginPath(); ctx.rect(x0 - 8, y - 60, (w + 16) * eo(p), 120); ctx.clip();
  if (!o.noHalo) { ctx.shadowColor = rgba(PAPER, .95); ctx.shadowBlur = 12; }
  ctx.fillStyle = rgba(o.col || INK, o.a ?? .92); ctx.fillText(txt, x, y); ctx.fillText(txt, x, y);
  ctx.restore();
}
function serif(txt, x, y, size, p, o = {}) {
  if (p <= 0) return;
  ctx.save(); ctx.font = `${o.it === false ? (o.w || 600) : 600} ${Math.round(size * .8)}px Poppins`; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
  const w = ctx.measureText(txt).width; ctx.beginPath(); ctx.rect(x - w / 2 - 10, y - size * 1.2, (w + 20) * eo(p), size * 1.6); ctx.clip();
  if (!o.noHalo) { ctx.shadowColor = rgba(PAPER, .95); ctx.shadowBlur = 14; } ctx.fillStyle = rgba(o.col || INK, o.a ?? .9); ctx.fillText(txt, x, y); ctx.fillText(txt, x, y);
  ctx.restore();
}
function mono(txt, x, y, size, a, col = PL2) {
  if (a <= 0) return;
  ctx.save(); ctx.font = `600 ${size}px Poppins`; ctx.letterSpacing = `${Math.round(size * .1)}px`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.fillStyle = rgba(col, a); ctx.fillText(txt, x, y); ctx.restore();
}
const fade2 = (t, a, b, fi = .4, fo = .4) => ss(seg(t, a, a + fi)) * (1 - ss(seg(t, b - fo, b)));
const TX = [];  // visible texts for readcheck
function T(id, text, x, y, w, h, on) { if (on) TX.push({ id, text, x0: x - w / 2, y0: y - h, x1: x + w / 2, y1: y + h * .4 }); }

// captions (bottom of the safe zone)
const CAPS = [
  [3.4, 6.6, ['Add the same amount of water.']],
  [6.7, 10.3, ['Shake both bottles hard.']],
  [10.9, 15.2, ['Now look at the top.']],
  [15.4, 19.7, ['Thick lather that stays is a warning.']],
];
function captions(t) {
  for (const [a, b, lines] of CAPS) {
    const f = fade2(t, a, b, .3, .35); if (f <= 0) continue;
    ctx.globalAlpha = f;
    lines.forEach((l, i) => serif(l, W / 2, 1420 + i * 60 - (lines.length - 1) * 30, 52, 1, { a: .82 }));
    ctx.globalAlpha = 1;
    T('cap' + a, lines.join(' '), W / 2, 1420, 1000, 120, true);
  }
}
function bloomClip(t) {
  const r = 980 * ss(seg(t, 1.45, 3.4)) ** .8; if (r <= 0) return false;
  ctx.beginPath();
  for (let i = 0; i <= 90; i++) { const a = i / 90 * Math.PI * 2, rr = r * (1 + .1 * (fbm(a * 2.2 + 3) - .5) + .05 * Math.sin(a * 7)); const x = CX + Math.cos(a) * rr, y = CY - 40 + Math.sin(a) * rr * .95; i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); }
  ctx.closePath(); return true;
}
function mistY(t) { return lerp(H + 120, -200, eio(seg(t, 19.6, 21.1))); }
function mist(t) {
  const y = mistY(t); if (y >= H + 100) return;
  ctx.save(); ctx.beginPath(); ctx.moveTo(0, H);
  for (let x = 0; x <= W; x += 20) ctx.lineTo(x, y + 40 * Math.sin(x / 90 + t * 2) + 26 * (fbm(x / 160 + 9) - .5));
  ctx.lineTo(W, H); ctx.closePath(); ctx.clip(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(PAPER_IMG, 0, 0); ctx.restore();
}


const LIQ0 = 1020, LIQ1 = 965;
const liq = t => lerp(LIQ0, LIQ1, ss(seg(t, 3.8, 5.6)));
const shakeX = t => { const e = ss(seg(t, 6.9, 7.3)) * (1 - ss(seg(t, 9.7, 10.1))); return e * 16 * Math.sin(t * 34); };
// foam height: A thin, settling; B thick lather that stays
const foamA = t => t < 7 ? 0 : 34 * ss(seg(t, 7, 9.5)) * (1 - .7 * ss(seg(t, 10.9, 14)));
const foamB = t => t < 7 ? 0 : 120 * ss(seg(t, 7, 9.8)) * (1 - .05 * ss(seg(t, 10.9, 15)));
let BUB = {};
function bubbles(key, x, top, bot, w) {
  const h = bot - top; if (h < 2) return;
  const B = BUB[key] || (BUB[key] = withSeed(key === 'A' ? 31 : 32, () => { const o = []; for (let i = 0; i < 260; i++) o.push([rnd(-1, 1), rnd(0, 1), rnd(5, 15)]); return o; }));
  ctx.save(); ctx.beginPath(); ctx.rect(x - w / 2, top - 20, w, h + 20); ctx.clip();
  ctx.fillStyle = rgba(MILK, .96); ctx.fillRect(x - w / 2, top + 6, w, h);
  for (const [u, v, r] of B) { const bx = x + u * (w / 2 - 6), by = bot - v * h; if (by < top + 4) continue; ctx.beginPath(); ctx.arc(bx, by, r * Math.min(1, h / 40 + .3), 0, 7); ctx.fillStyle = rgba(MILK, .95); ctx.fill(); ctx.strokeStyle = rgba(INK, .16); ctx.lineWidth = 1.4; ctx.stroke(); }
  ctx.restore();
}
function bottle(key, x, t, foam) {
  const w = 170, top = 780, bot = 1180, neckW = 80;
  ctx.save(); ctx.translate(shakeX(t) * (key === 'A' ? 1 : -1), 0);
  const L = liq(t), mix = ss(seg(t, 3.8, 5.6));
  // liquid
  ctx.beginPath(); ctx.roundRect(x - w / 2 + 6, L, w - 12, bot - L - 6, [0, 0, 26, 26]); ctx.fillStyle = mixc(MILK, '#e4ebee', mix * .35); ctx.fill();
  // foam on top
  bubbles(key, x, L - foam, L, w - 12);
  // glass
  ctx.beginPath(); ctx.moveTo(x - neckW / 2, top - 70); ctx.lineTo(x - neckW / 2, top); ctx.quadraticCurveTo(x - w / 2, top + 10, x - w / 2, top + 60);
  ctx.lineTo(x - w / 2, bot - 26); ctx.quadraticCurveTo(x - w / 2, bot, x - w / 2 + 26, bot); ctx.lineTo(x + w / 2 - 26, bot); ctx.quadraticCurveTo(x + w / 2, bot, x + w / 2, bot - 26);
  ctx.lineTo(x + w / 2, top + 60); ctx.quadraticCurveTo(x + w / 2, top + 10, x + neckW / 2, top); ctx.lineTo(x + neckW / 2, top - 70);
  ctx.strokeStyle = rgba(MILK, .75); ctx.lineWidth = 5; ctx.lineJoin = 'round'; ctx.stroke();
  ctx.fillStyle = rgba('#ffffff', .07); ctx.fill();
  ctx.beginPath(); ctx.moveTo(x - w / 2 + 22, top + 80); ctx.lineTo(x - w / 2 + 22, bot - 50); ctx.strokeStyle = rgba('#ffffff', .3); ctx.lineWidth = 8; ctx.lineCap = 'round'; ctx.stroke();
  // cap
  ctx.fillStyle = rgba(GOLD, .9); ctx.fillRect(x - neckW / 2 - 6, top - 96, neckW + 12, 30);
  ctx.restore();
}
function scene(t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(PAPER_IMG, 0, 0);
  ctx.setTransform(SK, 0, 0, SK, 540 * (1 - SK), 1005 - 925 * SK);
  TX.length = 0;
  const ha = t < 20.3 ? 1 - ss(seg(t, 19.6, 20.3)) : ss(seg(t, 21.0, 21.6));
  if (t < 20.3) {
    ctx.globalAlpha = 1 - ss(seg(t, 19.6, 20.3));
    serif('Is there soap', W / 2, 345, 104, seg(t, .2, 1.0));
    serif('in your milk?', W / 2, 455, 104, seg(t, .7, 1.5), { col: GOLD2, a: 1 });
    ctx.globalAlpha = 1;
    T('q', 'Is there soap in your milk?', W / 2, 400, 700, 130, t > .2 && t < 19.6);
  }
  const z = 1 + .04 * ss(seg(t, 10.6, 12.0)) * (1 - ss(seg(t, 19.0, 19.6)));
  ctx.save(); ctx.translate(CX, 760); ctx.scale(z, z); ctx.translate(-CX, -760);
  if (t > .9 && t < 1.62) { const k = ei(seg(t, .9, 1.5)); drop(CX, lerp(560, CY - 40, k), 28, k * .6, PL, 1 - seg(t, 1.5, 1.62)); }
  if (t >= 1.45) { ctx.save(); if (t < 3.4) { bloomClip(t); ctx.clip(); } ctx.drawImage(PLATE_SP, 0, 0); ctx.restore(); }
  const bf = ss(seg(t, 2.6, 3.3)) * (1 - ss(seg(t, 19.6, 20.1)));
  if (bf > 0) {
    ctx.globalAlpha = bf; bottle('A', AX, t, foamA(t)); bottle('B', BX, t, foamB(t)); ctx.globalAlpha = 1;
    ctx.globalAlpha = fade2(t, 2.8, 19.7);
    serif('A', AX, 1238, 46, seg(t, 2.8, 3.2), { it: false, w: 600, col: GOLD, noHalo: true, a: 1 });
    serif('B', BX, 1238, 46, seg(t, 2.8, 3.2), { it: false, w: 600, col: GOLD, noHalo: true, a: 1 });
    ctx.globalAlpha = 1;
  }
  T('A', 'A', AX, 1240, 60, 64, t > 2.8 && t < 19.6); T('B', 'B', BX, 1240, 60, 64, t > 2.8 && t < 19.6);
  // notes (gel pen on the plate) beside the foam
  const nf = fade2(t, 15.4, 19.7);
  if (nf > 0) {
    ctx.globalAlpha = nf;
    hand('thin foam,', 200, 598, seg(t, 15.4, 16.2), { col: MILK, noHalo: true, size: 40 });
    hand('settles fast', 200, 640, seg(t, 15.8, 16.6), { col: MILK, noHalo: true, size: 40 });
    hand('thick lather,', 590, 598, seg(t, 16.1, 16.9), { col: MILK, noHalo: true, size: 40 });
    hand('stays', 590, 640, seg(t, 16.5, 17.3), { col: MILK, noHalo: true, size: 40 });
    mono('LIKELY PURE', AX, 1268, 22, ss(seg(t, 16.9, 17.2)), GOLD);
    mono('DETERGENT?', BX, 1268, 22, ss(seg(t, 17.3, 17.6)), GOLD);
    ctx.globalAlpha = 1;
  }
  T('na', 'thin foam, settles fast', 330, 645, 320, 80, t > 15.4 && t < 19.6);
  T('nb', 'thick lather, stays', 700, 645, 300, 80, t > 16.1 && t < 19.6);
  T('va', 'LIKELY PURE', 330, 1205, 260, 40, t > 16.9 && t < 19.6); T('vb', 'DETERGENT?', 720, 1205, 300, 40, t > 17.3 && t < 19.6);
  ctx.restore();
  captions(t);
  mist(t);
  if (t > 20.6) endCard(t);
}
function endCard(t) {
  serif('Try it tonight.', W / 2, 470, 108, seg(t, 20.8, 21.8));
  serif('Which bottle was yours?', W / 2, 600, 64, seg(t, 21.6, 22.6), { a: .82 });
  T('e1', 'Try it tonight.', W / 2, 470, 760, 110, t > 20.8); T('e2', 'Which bottle was yours?', W / 2, 600, 700, 70, t > 21.6);
  const cf = ss(seg(t, 22.4, 22.9));
  if (cf > 0) {
    ctx.save(); ctx.globalAlpha = cf; ctx.font = '700 80px Poppins'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    const wC = ctx.measureText('Comment ').width, wA = ctx.measureText('A').width, wB = ctx.measureText('B').width; ctx.font = '500 52px Poppins'; const wO = ctx.measureText(' or ').width;
    let x0 = W / 2 - (wC + wA + wO + wB) / 2; ctx.font = '700 80px Poppins'; ctx.fillStyle = rgba(PL2, .95); ctx.fillText('Comment', x0, 770);
    const st = (ch, x, t0) => { const s = 1.25 - .25 * eo(seg(t, t0, t0 + .25)), a = ss(seg(t, t0, t0 + .15)); if (a <= 0) return; ctx.save(); ctx.translate(x, 770); ctx.scale(s, s); ctx.globalAlpha = cf * a; ctx.textAlign = 'center'; ctx.fillStyle = GOLD; ctx.fillText(ch, 0, 0); ctx.restore(); };
    st('A', x0 + wC + wA / 2, 22.9); ctx.fillStyle = rgba(PL2, .95); ctx.font = '500 52px Poppins'; ctx.fillText(' or ', x0 + wC + wA, 774); ctx.font = '700 80px Poppins'; st('B', x0 + wC + wA + wO + wB / 2, 23.2);
    ctx.restore();
  }
  T('e3', 'Comment A or B', W / 2, 770, 700, 110, t > 22.4);
  const la = ss(seg(t, 23.4, 24.0));
  if (la > 0) { ctx.save(); ctx.globalAlpha = la; ctx.globalCompositeOperation = 'multiply'; const w = 300, h = w * 856 / 959, s = 1.06 - .06 * eo(seg(t, 23.4, 23.8)); ctx.translate(W / 2, 1040); ctx.scale(s, s); ctx.drawImage(LOGO, -w / 2, -h / 2, w, h); ctx.restore(); }
  mono('SATVIK MILK FARM  ·  VAPI', W / 2, 1225, 26, .85 * ss(seg(t, 23.7, 24.2)));
  T('e4', 'SATVIK MILK FARM · VAPI', W / 2, 1225, 600, 34, t > 23.7);
  ctx.save(); ctx.font = '500 32px Poppins'; ctx.textAlign = 'center'; ctx.fillStyle = rgba(INK, .8 * ss(seg(t, 23.9, 24.4)));
  ctx.fillText('A home test is a first check; only a lab confirms.', W / 2, 1380); ctx.restore();
  mono('TEST SOURCE: FSSAI DART', W / 2, 1440, 22, .7 * ss(seg(t, 23.9, 24.4)));
  T('e5', 'A home test is a first check; only a lab confirms.', W / 2, 1380, 900, 44, t > 23.9);
  T('e6', 'TEST SOURCE: FSSAI DART', W / 2, 1440, 500, 26, t > 23.9);
}
window.EV = [
  { t: .2, type: 'pencil', d: 1.2 }, { t: 1.5, type: 'plink', f: 1 }, { t: 1.5, type: 'brush', d: 1.9 },
  { t: 3.9, type: 'slide', d: 1.6 }, { t: 6.9, type: 'crawl', d: 3.2 }, { t: 7.0, type: 'slide', d: 2.8 },
  { t: 15.4, type: 'pencil', d: 2.0 }, { t: 16.9, type: 'stamp' }, { t: 17.3, type: 'stamp' },
  { t: 19.6, type: 'mist', d: 1.5 }, { t: 20.8, type: 'pencil', d: 1.6 }, { t: 22.9, type: 'stamp' }, { t: 23.2, type: 'stamp' }, { t: 23.4, type: 'thump' },
];
window.TEXTS = t => { scene(t); return TX.slice(); };
const pc = document.getElementById('post'), px = pc.getContext('2d');
window.render = t => {
  if (!POST) { scene(t); return; }
  scene(18.6);
  px.drawImage(POST_BG, 0, 0);
  px.drawImage(cv, 120, 415, 840, 985, 212, 312, 840 * .78, 985 * .78);
  px.save(); px.textAlign = 'left'; px.textBaseline = 'middle';
  px.font = '700 44px Poppins'; const a1 = px.measureText('Try it tonight. Comment ').width, aA = px.measureText('A').width, aB = px.measureText('B').width;
  px.font = '500 30px Poppins'; const aO = px.measureText(' or ').width; let x0 = 540 - (a1 + aA + aO + aB) / 2;
  px.font = '700 44px Poppins'; px.fillStyle = rgba(PL2, .95); px.fillText('Try it tonight. Comment ', x0, 1112);
  px.fillStyle = GOLD; px.fillText('A', x0 + a1, 1112); px.fillText('B', x0 + a1 + aA + aO, 1112);
  px.font = '500 30px Poppins'; px.fillStyle = rgba(PL2, .95); px.fillText(' or ', x0 + a1 + aA, 1115);
  px.font = '400 21px Poppins'; px.textAlign = 'center'; px.fillStyle = rgba(INK, .8); px.fillText('A home test is a first check; only a lab confirms.  ·  FSSAI DART', 540, 1158);
  px.restore();
};
(async () => {
  for (const w of [400, 500, 600, 700, 800]) await document.fonts.load(`${w} 40px Poppins`);
  await document.fonts.ready;
  PAPER_IMG = await load('bg_reel.png'); POST_BG = await load('bg_post.png'); LOGO = await load('logo.png');
  PLATE_SP = buildPlate(); buildTrails();
  if (POST) { cv.style.display = 'none'; pc.style.display = 'block'; }
  window.READY = true;
})();
