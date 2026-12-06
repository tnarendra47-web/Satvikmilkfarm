const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///home/user/satvik-instagram/source/storyboard/endcard_milk.html');await p.waitForTimeout(1500);
for(let i=0;i<90;i++){const t=16.3+i/30;await p.evaluate(t=>window.setT(t),t);
await p.screenshot({path:`/home/user/satvik-instagram/source/ugc_milk/ec/f${String(i).padStart(3,'0')}.png`});}
await b.close();})();
