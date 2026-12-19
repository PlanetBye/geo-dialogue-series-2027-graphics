const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();
const jobs=JSON.parse(process.argv[2]);
for(const [src,out,w,h] of jobs){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:2});
const html=out+'.html';fs.writeFileSync(html,`<html><body style="margin:0;background:transparent"><img src="file://${src}" style="width:${w}px;height:${h}px;display:block"></body></html>`);
await p.goto('file://'+html);await p.waitForLoadState('load');await p.screenshot({path:out,omitBackground:true});fs.unlinkSync(html);await p.close();}
await b.close();})();
