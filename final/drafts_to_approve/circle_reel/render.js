// Renders the keypad states and product slides for the Satvik "dial" reel (1080x1920).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const D = __dirname, F = '/home/user/satvikmilkfarm/final/drafts_to_approve/beat_cow_reel/build/fonts';
const uri = p => 'data:image/' + (p.endsWith('.png') ? 'png' : 'jpeg') + ';base64,' + fs.readFileSync(p).toString('base64');
const font = w => `@font-face{font-family:P;font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(`${F}/Poppins-${w}-latin.woff2`).toString('base64')})}`;
const FONTS = [400, 500, 600, 700].map(font).join('');
const KEYS = ['1','2','3','4','5','6','7','8','9','*','0','#'];
const SUB = {'2':'ABC','3':'DEF','4':'GHI','5':'JKL','6':'MNO','7':'PQRS','8':'TUV','9':'WXYZ','0':'+'};
const ORDER = ['1','2','3','4','5','6','7','8','9','0'];          // reveal order (same as the reference)
const PROD = {
  '1': ['Gir Cow Milk', '1 litre'], '2': ['Cow Ghee', 'Bilona method · 500 g'], '3': ['Malai Paneer', '250 g'],
  '4': ['Full Fat Curd', '1 litre'], '5': ['Buffalo Milk', '1 litre'], '6': ['Chaas', 'Buttermilk · 1 litre'],
  '7': ['Buffalo Ghee', 'Bilona method · 500 g'], '8': ['Malai Lassi', '250 ml'], '9': ['Masala Chaas', '1 litre'],
  '0': ['Sambrani Cups', '100% cow dung · on Amazon']};
const NUMBER = '8200718103';
const img = k => k === '0' ? uri(`${D}/cut/src_0.jpg`) : uri(`${D}/cut/p_${k}.png`);
const sizes = JSON.parse(fs.readFileSync(`${D}/cut/sizes.json`));
const dark = k => ['2','4','6','8','0'].includes(k);      // alternate plum / near-black like the reference
const BG = k => dark(k) ? 'radial-gradient(circle at 50% 38%,#3a3044 0%,#1c1722 70%,#141017 100%)'
                        : 'radial-gradient(circle at 50% 38%,#6a5880 0%,#4a3d5a 55%,#393045 100%)';
const DIA = 248, COLX = [263, 540, 817], ROWY = [600, 868, 1136, 1404], CALLY = 1660;

function circle(k) {   // the whole product must fit inside the circle: scale the box diagonal to 88% of the diameter
  const [w, h] = sizes[k]; const s = 0.95 * DIA / Math.hypot(w, h);
  const iw = Math.round(w * s), ih = Math.round(h * s);
  const pic = k === '0'
    ? `<img src="${img(k)}" style="width:${iw}px;height:${ih}px;border-radius:14px">`
    : `<img src="${img(k)}" style="width:${iw}px;height:${ih}px;filter:drop-shadow(0 6px 8px rgba(0,0,0,.45))">`;
  return `<div class="c" style="background:${BG(k)}">${pic}</div>`;
}
function keypad(n, press) {   // n = how many circles are filled
  const filled = new Set(ORDER.slice(0, n));
  const typed = NUMBER.slice(0, n), shown = typed.length > 5 ? typed.slice(0, 5) + ' ' + typed.slice(5) : typed;
  let cells = '';
  KEYS.forEach((k, i) => {
    const x = COLX[i % 3], y = ROWY[Math.floor(i / 3)];
    const inner = filled.has(k) ? circle(k)
      : `<div class="c e"><span class="n${k === '*' || k === '#' ? ' s' : ''}">${k}</span>${SUB[k] ? `<span class="l">${SUB[k]}</span>` : ''}</div>`;
    cells += `<div class="k" style="left:${x - DIA / 2}px;top:${y - DIA / 2}px">${inner}</div>`;
  });
  return `<html><head><style>${FONTS}
  body{margin:0;width:1080px;height:1920px;background:#FBFAF7;font-family:P;overflow:hidden;position:relative}
  .k{position:absolute;width:${DIA}px;height:${DIA}px}
  .c{width:100%;height:100%;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-direction:column;overflow:hidden;
     box-shadow:0 10px 26px rgba(57,48,69,.16)}
  .e{background:#F1EFEC;box-shadow:0 8px 22px rgba(57,48,69,.08)}
  .n{font-size:92px;font-weight:400;color:#1d1a22;line-height:1}
  .n.s{font-size:84px}
  .l{font-size:22px;font-weight:600;letter-spacing:3px;color:#1d1a22;margin-top:6px}
  .call{position:absolute;left:${540 - 112}px;top:${CALLY - 112}px;width:224px;height:224px;border-radius:50%;background:#34C759;
     display:flex;align-items:center;justify-content:center;transform:scale(${press ? 0.9 : 1});box-shadow:0 10px 26px rgba(52,199,89,.35)}
  .top{position:absolute;top:250px;width:100%;text-align:center}
  .who{font-size:34px;font-weight:600;color:#504360;letter-spacing:1px}
  .num{font-size:88px;font-weight:500;color:#1d1a22;height:120px;margin-top:10px;letter-spacing:2px}
  </style></head><body>
  <div class="top"><div class="who">Satvik Milk Farm</div><div class="num">${shown}</div></div>
  ${cells}
  <div class="call"><svg width="104" height="104" viewBox="0 0 24 24"><path fill="#fff" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.3.2 2.5.57 3.6a1 1 0 0 1-.25 1z"/></svg></div>
  </body></html>`;
}
function slide(k) {
  const [name, sub] = PROD[k];
  const [w, h] = sizes[k]; const s = Math.min(820 / w, 980 / h);
  const iw = Math.round(w * s), ih = Math.round(h * s);
  const pic = k === '0'
    ? `<img src="${img(k)}" style="width:${iw}px;height:${ih}px;border-radius:28px;box-shadow:0 30px 60px rgba(0,0,0,.55)">`
    : `<img src="${img(k)}" style="width:${iw}px;height:${ih}px;filter:drop-shadow(0 34px 34px rgba(0,0,0,.55))">`;
  const extra = k === '0' ? `<div class="wa">Order on WhatsApp · 82007 18103</div>` : '';
  return `<html><head><style>${FONTS}
  body{margin:0;width:1080px;height:1920px;background:${dark(k) ? 'linear-gradient(#211b27,#0f0c12)' : 'linear-gradient(#56486a,#2c2435)'};font-family:P;overflow:hidden;position:relative}
  .spot{position:absolute;left:90px;top:180px;width:900px;height:1200px;border-radius:50%;background:radial-gradient(closest-side,rgba(251,246,234,${dark(k) ? .16 : .2}),rgba(251,246,234,0))}
  .floor{position:absolute;left:190px;top:${1340}px;width:700px;height:90px;border-radius:50%;background:radial-gradient(closest-side,rgba(201,162,75,.38),rgba(201,162,75,0))}
  .p{position:absolute;left:0;right:0;top:${1385 - ih}px;text-align:center}
  .t{position:absolute;top:1468px;width:100%;text-align:center}
  .name{font-size:60px;font-weight:600;color:#FBF6EA;letter-spacing:.5px}
  .sub{font-size:34px;font-weight:500;color:#C9A24B;margin-top:6px}
  .wa{font-size:32px;font-weight:600;color:#FBF6EA;margin-top:18px}
  .badge{position:absolute;left:${540-105}px;top:120px;width:210px;height:190px;border-radius:40px;background:#FBF6EA;display:flex;align-items:center;justify-content:center;box-shadow:0 12px 30px rgba(0,0,0,.35)}.badge img{width:172px}
  </style></head><body><div class="spot"></div><div class="floor"></div>
  <div class="p">${pic}</div>
  <div class="t"><div class="name">${name}</div><div class="sub">${sub}</div>${extra}</div>
  <div class="badge"><img src="${uri(D + '/logo.png')}"></div>
  </body></html>`;
}
(async () => {
  const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  fs.mkdirSync(`${D}/frames`, { recursive: true });
  const shot = async (html, out) => { await pg.setContent(html); await pg.evaluate(() => document.fonts.ready);
    await pg.waitForTimeout(80); await pg.screenshot({ path: `${D}/frames/${out}.png` }); };
  for (let n = 0; n <= 10; n++) await shot(keypad(n, false), `key_${n}`);
  await shot(keypad(10, true), 'key_press');
  for (const k of ORDER) await shot(slide(k), `slide_${k}`);
  await b.close(); console.log('rendered');
})();
