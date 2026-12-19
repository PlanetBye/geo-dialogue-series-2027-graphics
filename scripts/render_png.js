const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [src,dst,size]=process.argv.slice(2);fs.mkdirSync(dst,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage();const S=+size;
await p.setViewportSize({width:S,height:S});
for(const f of fs.readdirSync(src).filter(x=>x.endsWith('.svg'))){
 const s=fs.readFileSync(path.join(src,f),'utf8').replace(/width="[^"]*" height="[^"]*"/,`width="${S}" height="${S}"`);
 await p.setContent('<html><body style="margin:0;background:transparent">'+s+'</body></html>');
 await p.locator('svg').screenshot({path:path.join(dst,f.replace('.svg','.png')),omitBackground:true});}
await b.close();})();
