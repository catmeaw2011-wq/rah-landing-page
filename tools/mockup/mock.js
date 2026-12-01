const { chromium } = require('playwright');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1600,height:2000}});
 for (const n of ['pets','flowers','wild']) { await p.goto(`file://${process.argv[2]}/scene.html?n=${n}`); await p.waitForTimeout(600);
   await p.screenshot({path:`${process.argv[3]}/${n}-mockup.jpg`, type:'jpeg', quality:86}); }
 await b.close(); })();
