// Day 1 reel "Asli ya Nakli? The drop test": Watercolor Brush, 1080x1920, 27 s.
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
  [3.4, 6.6, ['Tilt a clean, smooth plate.']],
  [6.7, 10.3, ['One drop from each sample.']],
  [10.6, 15.4, ['Now watch how each drop runs.']],
  [15.4, 19.7, ['Pure milk crawls and leaves a trail.']],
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

function scene(t) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(PAPER_IMG, 0, 0);
  ctx.setTransform(SK, 0, 0, SK, 540 * (1 - SK), 1005 - 925 * SK);
  TX.length = 0;
  // header and the question (they stay until the mist)
  const ha = t < 20.3 ? 1 - ss(seg(t, 19.6, 20.3)) : ss(seg(t, 21.0, 21.6));
  if (t < 20.3) {
    ctx.globalAlpha = 1 - ss(seg(t, 19.6, 20.3));
    serif('Is there water', W / 2, 345, 104, seg(t, .2, 1.0));
    serif('in your milk?', W / 2, 455, 104, seg(t, .7, 1.5), { col: GOLD2, a: 1 });
    ctx.globalAlpha = 1;
    T('q', 'Is there water in your milk?', W / 2, 400, 700, 130, t > .2 && t < 19.6);
  }
  // camera: a gentle push-in while the drops are placed, released for the race, slow push on the trail
  const z = 1 + .05 * ss(seg(t, 6.4, 9.6)) - .05 * ss(seg(t, 10.0, 11.0)) + .04 * ss(seg(t, 15.4, 19.4));
  ctx.save(); ctx.translate(CX, CY); ctx.scale(z, z); ctx.translate(-CX, -CY);
  // hook: a plum drop falls; its bloom becomes the plate
  if (t > .9 && t < 1.62) { const k = ei(seg(t, .9, 1.5)); drop(CX, lerp(560, CY - 40, k), 28, k * .6, PL, 1 - seg(t, 1.5, 1.62)); }
  if (t >= 1.45) { ctx.save(); if (t < 3.4) { bloomClip(t); ctx.clip(); } ctx.drawImage(PLATE_SP, 0, 0); ctx.restore(); }
  // tilt arrow + note
  const tilt = fade2(t, 3.6, 9.8);
  if (tilt > 0) {
    ctx.globalAlpha = tilt; ctx.strokeStyle = rgba(INK, .75); ctx.lineWidth = 3; ctx.lineCap = 'round';
    const p = eo(seg(t, 3.6, 4.4)); ctx.beginPath(); ctx.moveTo(985, 640); ctx.lineTo(985, lerp(640, 1180, p)); ctx.stroke();
    if (p >= 1) { ctx.beginPath(); ctx.moveTo(970, 1155); ctx.lineTo(985, 1185); ctx.lineTo(1000, 1155); ctx.stroke(); }
    ctx.save(); ctx.translate(1035, 910); ctx.rotate(Math.PI / 2); hand('tilted', 0, 0, seg(t, 4.0, 5.0), { size: 46, align: 'center' }); ctx.restore();
    ctx.globalAlpha = 1;
  }
  // labels
  const lab = fade2(t, 6.8, 19.7);
  if (lab > 0) { ctx.globalAlpha = lab; serif('A', AX, 640, 58, seg(t, 6.8, 7.2), { it: false, w: 600, col: GOLD, noHalo: true, a: 1 }); serif('B', BX, 640, 58, seg(t, 7.6, 8.0), { it: false, w: 600, col: GOLD, noHalo: true, a: 1 }); ctx.globalAlpha = 1; }
  T('A', 'A', AX, 640, 60, 64, t > 6.8 && t < 19.6); T('B', 'B', BX, 640, 60, 64, t > 7.6 && t < 19.6);
  // trails, revealed only above each drop
  if (t > 10.5) {
    ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, yA(t)); ctx.clip(); drawList(ctx, TRAIL_A, 1); ctx.restore();
    const fb = 1 - .85 * ss(seg(t, 11.6, 13.4));
    ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, Math.min(1290, yB(t))); ctx.clip(); drawList(ctx, TRAIL_B, 1, null, fb); ctx.restore();
  }
  // drops: A slow, B races and slips off the edge
  const da = ss(seg(t, 6.8, 7.15)), db = ss(seg(t, 7.6, 7.95));
  if (da > 0) { const k = 1 - eo(seg(t, 6.8, 7.15)); drop(AX, yA(t) - k * 50, 26, t > 10.5 ? .45 : k * .5, MILK, da); }
  if (db > 0 && yB(t) < 1330) { const k = 1 - eo(seg(t, 7.6, 7.95)); const sp = seg(t, 10.5, 11.9); drop(BX, yB(t) - k * 50, 24 - sp * 6, t > 10.5 ? .4 + sp * 1.6 : k * .5, MILK, db * (1 - seg(yB(t), 1270, 1330))); }
  // notes in white "gel pen" on the plate, then the verdict in gold
  const nf = fade2(t, 15.6, 19.7);
  if (nf > 0) {
    ctx.globalAlpha = nf;
    hand('crawls slowly,', 205, 1065, seg(t, 15.6, 16.5), { col: MILK, noHalo: true, size: 46 });
    hand('leaves a trail', 205, 1118, seg(t, 16.0, 16.9), { col: MILK, noHalo: true, size: 46 });
    hand('races down,', 590, 1065, seg(t, 16.3, 17.2), { col: MILK, noHalo: true, size: 46 });
    hand('no trail', 590, 1118, seg(t, 16.7, 17.6), { col: MILK, noHalo: true, size: 46 });
    mono('PURE MILK', 330, 1215, 30, ss(seg(t, 16.9, 17.2)), GOLD);
    mono('WATER ADDED', 720, 1215, 30, ss(seg(t, 17.3, 17.6)), GOLD);
    ctx.globalAlpha = 1;
  }
  T('na', 'crawls slowly, leaves a trail', 330, 1090, 320, 80, t > 15.6 && t < 19.6);
  T('nb', 'races down, no trail', 700, 1090, 300, 80, t > 16.3 && t < 19.6);
  T('va', 'PURE MILK', 330, 1215, 260, 40, t > 16.9 && t < 19.6); T('vb', 'WATER ADDED', 720, 1215, 300, 40, t > 17.3 && t < 19.6);
  ctx.restore();
  captions(t);
  mist(t);
  if (t > 20.6) endCard(t);
}
function endCard(t) {
  serif('Try it tonight.', W / 2, 470, 108, seg(t, 20.8, 21.8));
  serif('Which drop was yours?', W / 2, 600, 64, seg(t, 21.6, 22.6), { a: .82 });
  T('e1', 'Try it tonight.', W / 2, 470, 760, 110, t > 20.8); T('e2', 'Which drop was yours?', W / 2, 600, 700, 70, t > 21.6);
  // "Comment A or B": A and B stamped in gold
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
  // logo, multiplied into the paper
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
// sound and cue events (read by mix.py)
window.EV = [
  { t: .2, type: 'pencil', d: 1.2 }, { t: 1.5, type: 'plink', f: 1 }, { t: 1.5, type: 'brush', d: 1.9 },
  { t: 3.6, type: 'pencil', d: .8 }, { t: 6.95, type: 'drip' }, { t: 7.75, type: 'drip' },
  { t: 10.5, type: 'slide', d: 1.4 }, { t: 10.5, type: 'crawl', d: 6.3 },
  { t: 15.6, type: 'pencil', d: 2.0 }, { t: 16.9, type: 'stamp' }, { t: 17.3, type: 'stamp' },
  { t: 19.6, type: 'mist', d: 1.5 }, { t: 20.8, type: 'pencil', d: 1.6 }, { t: 22.9, type: 'stamp' }, { t: 23.2, type: 'stamp' }, { t: 23.4, type: 'thump' },
];
window.TEXTS = t => { scene(t); return TX.slice(); };
const pc = document.getElementById('post'), px = pc.getContext('2d');
window.render = t => {
  if (!POST) { scene(t); return; }
  // still post 1080x1350: the race result, plus the ask
  scene(19.0);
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
