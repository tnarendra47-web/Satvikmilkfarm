const { chromium } = require('playwright'); const fs=require('fs'),path=require('path');
(async()=>{const dir=path.join(__dirname,'html'),out=path.join(__dirname,'ml');const b=await chromium.launch();
for(const f of fs.readdirSync(dir).filter(f=>f.startsWith(process.argv[2]||'ml_')&&f.endsWith('.html'))){
const p=await b.newPage({viewport:{width:1080,height:1350}});await p.goto('file://'+path.join(dir,f));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:path.join(out,f.replace('.html','.png'))});await p.close();}
await b.close();})();
