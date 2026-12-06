const {chromium}=require('playwright');
const L={c1:['Aapka doodh kitna taaza hai?'],c2:['Seedha hamare apne farm se'],c3:['Na paani, na milawat.','Bas doodh.'],c4:['Satvik Farm Fresh Milk']};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///home/user/satvik-instagram/source/ugc_milk/ov.html');await p.waitForTimeout(1200);
const shot=async(n,html)=>{await p.evaluate(h=>{document.getElementById('x').innerHTML=h},html);await p.waitForTimeout(300);await p.screenshot({path:n+'.png',omitBackground:true});};
for(const k in L)await shot(k,'<div class="c">'+L[k].map(s=>'<span>'+s+'</span>').join('')+'</div>');
await shot('badge','<div class="bd"><div class="m"><img src="../logo.png"></div><div><div class="n">Satvik</div><div class="s">Milk Farm · Pardi, Valsad</div></div></div><div class="ai">AI-generated, for illustration</div>');
await b.close();})();
