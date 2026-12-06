const { chromium } = require('playwright');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1600,height:2000}});
 for (const n of ['green','pink']) { await p.goto(`file://${process.argv[2]}/invite-scene.html?n=${n}`); await p.waitForTimeout(700);
   await p.screenshot({path:`${process.argv[3]}/invite-${n}-mockup.jpg`, type:'jpeg', quality:86}); }
 await b.close(); })();
