// Renders transparent 1080x1920 overlay PNGs with Playwright (Poppins, Satvik palette).
const { chromium } = require('playwright');
const path = require('path');
const dir = __dirname;
const fs = require('fs');
const b64 = f => fs.readFileSync(path.join(dir, f)).toString('base64');
const font = w => `@font-face{font-family:P;font-weight:${w};src:url(data:font/woff2;base64,${b64('fonts/Poppins-'+w+'-latin.woff2')}) format('woff2')}`;
const base = `${[400,600,700,800].map(font).join('')}
html,body{margin:0;width:1080px;height:1920px;background:transparent;font-family:P,sans-serif;overflow:hidden}
.safe{position:absolute;left:0;right:0}`;
const pages = {
  hook: `<div class="safe" style="top:250px;text-align:center">
     <div style="display:inline-block;background:#393045;color:#FBF6EA;font-weight:700;font-size:44px;letter-spacing:6px;padding:14px 34px;border-radius:999px;border:4px solid #C9A24B">MEET OUR COWS</div>
     <div style="margin-top:28px;color:#FBF6EA;font-weight:800;font-size:96px;line-height:1.05;text-shadow:0 6px 24px rgba(0,0,0,.65),0 2px 4px rgba(0,0,0,.8)">The real stars<br>of our farm</div>
     <div style="margin:22px auto 0;width:180px;height:8px;border-radius:4px;background:#C9A24B;box-shadow:0 2px 8px rgba(0,0,0,.5)"></div>
   </div>`,
  end: `<div class="safe" style="top:250px;text-align:center">
     <div style="color:#FBF6EA;font-weight:800;font-size:78px;line-height:1.08;text-shadow:0 6px 24px rgba(0,0,0,.7),0 2px 4px rgba(0,0,0,.85)">Our herd. Our farm.</div>
     <div style="margin-top:14px;display:inline-block;background:rgba(57,48,69,.88);color:#FBF6EA;font-weight:600;font-size:38px;padding:10px 30px;border-radius:999px;border:3px solid #C9A24B">Kumbhariya, Pardi · Valsad</div>
   </div>
   <div style="position:absolute;left:50%;top:1260px;width:270px;height:270px;margin-left:-135px;border-radius:50%;background:#FBF6EA;border:8px solid #C9A24B;box-sizing:border-box;box-shadow:0 8px 30px rgba(0,0,0,.55);display:flex;align-items:center;justify-content:center">
     <img src="data:image/png;base64,${b64('logo.png')}" style="width:200px;height:auto">
   </div>`,
  // guide only (not used in the video): shows the safe zones
  guide: `<div style="position:absolute;top:0;left:0;right:0;height:150px;background:rgba(255,0,0,.35)"></div>
          <div style="position:absolute;bottom:0;left:0;right:0;height:330px;background:rgba(255,0,0,.35)"></div>`
};
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [k, html] of Object.entries(pages)) {
    await p.setContent(`<html><head><style>${base}</style></head><body>${html}</body></html>`);
    await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode ? i.decode().catch(()=>{}) : 0)); console.log(document.fonts.check('800 40px P')); });
    await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(dir, `ov_${k}.png`), omitBackground: true });
    console.log('ov_' + k + '.png');
  }
  await b.close();
})();
