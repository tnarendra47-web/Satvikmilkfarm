const {chromium}=require('playwright');
const O=[
 {a:'Me: "Smile for the photo, beta."',b:'The calf: 😛',bub:null},
 {a:'Photographer: "Ek decent pose."',b:'Calf: "Mera style, meri marzi." 😝',bub:null},
 {a:'When you ask the calf',b:'"Doodh kaun peeyega?" 😛🥛',bub:null},
 {a:'Farm ka asli influencer kaun?',b:'Hint: wo main nahi hoon 😅',bub:null},
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file:///home/user/satvik-instagram/source/funny_calf/post.html');await p.evaluate(()=>document.fonts.ready);
for(let i=0;i<O.length;i++){await p.evaluate(o=>{document.getElementById('a').textContent=o.a;document.getElementById('b').textContent=o.b},O[i]);
await p.waitForTimeout(250);await p.screenshot({path:`opt${i+1}.png`});}
await b.close();})();
