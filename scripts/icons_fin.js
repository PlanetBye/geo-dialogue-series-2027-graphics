const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const [src,dst]=process.argv.slice(2);
fs.mkdirSync(dst+'/SVG',{recursive:true});fs.mkdirSync(dst+'/PNG',{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const f of fs.readdirSync(src).filter(x=>x.endsWith('.svg'))){
 let s=fs.readFileSync(path.join(src,f),'utf8');
 await p.setContent('<html><body style="margin:0">'+s+'</body></html>');
 const bb=await p.evaluate(()=>{const r=document.getElementById('c').getBBox();return {x:r.x,y:r.y,w:r.width,h:r.height}});
 const pad=Math.max(4,Math.max(bb.w,bb.h)*0.02);
 const vb=[bb.x-pad,bb.y-pad,bb.w+2*pad,bb.h+2*pad].map(v=>+v.toFixed(1));
 s=s.replace(/viewBox="[^"]*"/,`viewBox="${vb.join(' ')}" width="${vb[2]}" height="${vb[3]}"`);
 fs.writeFileSync(path.join(dst,'SVG',f),s);
 const scale=Math.min(8,1200/Math.max(vb[2],vb[3]));
 const W=Math.round(vb[2]*scale),H=Math.round(vb[3]*scale);
 const s2=s.replace(/width="[^"]*" height="[^"]*"/,`width="${W}" height="${H}"`);
 await p.setViewportSize({width:W,height:H});
 await p.setContent('<html><body style="margin:0;background:transparent">'+s2+'</body></html>');
 await p.locator('svg').screenshot({path:path.join(dst,'PNG',f.replace('.svg','.png')),omitBackground:true});
 console.log(f,vb.join(' '),W+'x'+H);
}
await b.close();})();
