const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();
for(const [w,h,k,out] of [[1584,396,'p','banner-personal-1584x396.png'],[1128,191,'c','banner-company-1128x191.png']]){
 const pg=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
 await pg.goto('file://'+path.resolve(__dirname,'banner.html')+`?w=${w}&h=${h}&k=${k}`);
 await pg.waitForTimeout(1500);
 console.log(out, await pg.evaluate(()=>document.fonts.check('700 20px Manrope')));
 await pg.screenshot({path:path.resolve(__dirname,'..',out),clip:{x:0,y:0,width:w,height:h}});}
await b.close()})();
