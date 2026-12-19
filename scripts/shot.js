const { chromium } = require('playwright');
const fs=require('fs'),path=require('path');
(async()=>{const dir=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:3800}});
const files=fs.readdirSync(dir).filter(f=>f.endsWith('.svg')).sort();
let h='<body style="margin:0;background:#fff;font:20px sans-serif">'+files.map(f=>`<div>${f}</div><img src="file://${path.join(dir,f)}" style="width:1920px;border:1px solid #ccc;max-height:640px;object-fit:contain">`).join('')+'</body>';
fs.writeFileSync('/tmp/claude-0/s/378135735719/scratchpad/render/m.html',h);
await p.goto('file:///tmp/claude-0/s/378135735719/scratchpad/render/m.html');await p.screenshot({path:'/tmp/claude-0/s/378135735719/scratchpad/render/motifs.png',fullPage:true});await b.close();})();
