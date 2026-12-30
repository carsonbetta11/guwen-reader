const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const CH=process.argv[2];const go=async(name,w,h,touch,set={})=>{const c=await b.newContext({viewport:{width:w,height:h},hasTouch:touch,isMobile:touch});await c.route(/googleapis|gstatic/,r=>r.abort());const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',name,e.message));
await p.addInitScript(s=>{if(!localStorage['zz-reader-v1'])localStorage['zz-reader-v1']=JSON.stringify({font:'kai',seen:1,...s})},set);
await p.goto('http://localhost:8123/#'+CH+'');await p.waitForSelector('.text .s');await p.waitForTimeout(900);
const info=()=>p.evaluate(()=>{const t=document.querySelector('.text.vb'),W=t.getBoundingClientRect();const wraps=[...t.querySelectorAll('.sg')].filter(e=>{const g=[...e.querySelectorAll('.g')];return g.length&&g[g.length-1].getBoundingClientRect().top-g[0].getBoundingClientRect().top>20}).length;
 return {wide:t.classList.contains('vwide'),room:Math.round(W.width),need:Math.round(Math.max(...[...t.querySelectorAll('.g')].map(e=>e.getBoundingClientRect().right))-W.left),wrapped:wraps,over:document.documentElement.scrollWidth-innerWidth}});
console.log(name,JSON.stringify(await info()));
await p.screenshot({path:'/root/w/shot/'+CH+'-'+name+'.png'});
if(0){
 await p.locator('.text .s').nth(1).locator('.ch').first().click();await p.waitForTimeout(300);await p.screenshot({path:'/root/w/shot/'+CH+'-desk-sel.png'});
 for(let i=0;i<5;i++)await p.click('#fsUp');await p.screenshot({path:'/root/w/shot/'+CH+'-big.png'});console.log('bigger type',JSON.stringify(await info()));for(let i=0;i<5;i++)await p.click('#fsDown');console.log('back',JSON.stringify(await info()));
 await p.click('#bw');await p.waitForTimeout(200);console.log('bw',await p.evaluate(()=>[...document.querySelectorAll('.text .g')].map(e=>Math.round(e.getBoundingClientRect().left)).filter((x,i,a)=>x<90).length),'rows');await p.screenshot({path:'/root/w/shot/'+CH+'-bw.png'});await p.click('#bw');console.log('bw off',JSON.stringify(await info()));
 await p.setViewportSize({width:700,height:860});await p.waitForTimeout(300);console.log('resized 700',JSON.stringify(await info()));await p.setViewportSize({width:420,height:860});await p.waitForTimeout(300);console.log('resized 420',JSON.stringify(await info()));
 await p.goto('http://localhost:8123/#yangshengzhu');await p.waitForFunction(()=>document.querySelector('h1').textContent==='養生主');console.log('zz',await p.locator('.ln,.sg').count(),await p.locator('.text .s').count());}
await c.close();};
await Promise.all([go('desk',1280,900),go('desk1440py',1440,900,false,{py:'on'}),go('ipadP',820,1180,true),go('ipadL',1180,820,true),go('ipadMini',744,1133,true),go('ipadPro',1366,1024,true),go('phone',390,844,true),go('phonepy',360,740,true,{py:'on'})]);await b.close();})().catch(e=>{console.error(e);process.exit(1)})
