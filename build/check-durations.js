const { chromium } = require('playwright');
const base=(process.argv[2]||'http://127.0.0.1:8941/').replace(/\/?$/,'/');const shot=process.argv[3];
(async()=>{const b=await chromium.launch();let fail=0;const errs=[];
for(const vp of [{width:360,height:800},{width:390,height:844}]) for(const [bk,other] of [['jews','persians'],['persians','jews']]){
 const ctx=await b.newContext({viewport:vp,deviceScaleFactor:2});await ctx.addInitScript(()=>{localStorage.setItem('tlm.notice','1');localStorage.setItem('tlm.intro','1');});
 const p=await ctx.newPage();p.on('pageerror',e=>errs.push(e.message));
 await p.goto(base+'?book='+bk+'&ch=1',{waitUntil:'networkidle'});await p.evaluate(()=>{const i=document.getElementById('intro');if(i)i.hidden=true;});
 await p.click('#bookpill');
 
 await p.waitForTimeout(600);
 for(const id of [bk,other]){
  if(id===other){await p.click('#bkpage .cxbook[data-book="'+id+'"] > .cxhead');await p.waitForTimeout(500);await p.click('#bkpage .cxrow[data-key="'+id+':1"]');}
  else if(!(await p.$('#bkpage li.cxch.open'))) await p.click('#bkpage .cxrow[data-key="'+id+':1"]');
  await p.click('#bkpage li.cxch.open [data-act="cplay"]');await p.waitForTimeout(1200);
  const r=await p.evaluate(()=>{const bs=[...document.querySelectorAll('#bkpage li.cxch.open .cxlen button')];return bs.map(x=>({t:x.querySelector('b').textContent,ov:x.scrollWidth>x.clientWidth+1,h:x.getBoundingClientRect().height}))});
  const good=r.length===2&&r.every(x=>/\((\d+) min\)/.test(x.t)&&!x.ov)&&Math.abs(r[0].h-r[1].h)<1;
  if(!good)fail++;console.log((good?'PASS ':'FAIL ')+vp.width+' '+bk+' -> '+id+' ch1: '+JSON.stringify(r));
  if(shot&&vp.width===390&&bk==='persians'&&id==='persians')await p.screenshot({path:shot});
 }
 await ctx.close();}
console.log('pageerrors',errs.length,errs.slice(0,3));await b.close();process.exit(fail||errs.length?1:0);})();