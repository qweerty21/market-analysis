// Prints a report page as a reader meets it, then what changes with every control.
//   node states.mjs report.html
// Needs Playwright with Chromium. Folds are opened first.
import path from 'node:path';import {createRequire} from 'node:module';import {pathToFileURL} from 'node:url';
const require=createRequire(import.meta.url);let pw;
try{pw=require('playwright')}catch{try{pw=require(path.resolve('node_modules/playwright'))}catch{console.log('Playwright is not available: check the controls by reading the code.');process.exit(2)}}
const url=pathToFileURL(path.resolve(process.argv[2])).href,b=await pw.chromium.launch(),errors=new Set();
async function open(width){const p=await b.newPage({viewport:{width,height:844}});p.on('pageerror',e=>errors.add(e.message));
  await p.goto(url);await p.waitForTimeout(500);await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));
  const over=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);if(over>1)console.log(`SIDEWAYS SCROLL at ${width}px: ${over}px too wide`);return p}
const text=p=>p.evaluate(()=>document.body.innerText+'\n'+[...document.querySelectorAll('svg text')].map(t=>t.textContent).join('\n'));
// Two other values for a number box: its bounds, or half and one and a half times what it holds.
const numbers=k=>{const v=+k.value||0;return [...new Set([k.min===''?(v?v*.5:-1):+k.min,k.max===''?(v?v*1.5:1):+k.max])].filter(x=>x!==v).map(x=>String(+x.toFixed(4)))};
const changed=(a,c)=>{const s=new Set(a.split('\n'));return c.split('\n').filter(l=>l.trim()&&!s.has(l))};
await(await open(1280)).close();
const p=await open(390),base=await text(p);console.log('===== PAGE\n'+base);
const sel='button,select,input,[role=button],[role=tab],[onclick]';
const n=await p.locator(sel).count();console.log(`\n===== ${n} CONTROLS`);
for(let i=0;i<n;i++){const q=await open(390),c=q.locator(sel).nth(i);
  const k=await c.evaluate(e=>({tag:e.tagName,type:e.type,name:(e.getAttribute('aria-label')||e.labels?.[0]?.innerText||e.innerText||e.id||'').trim().slice(0,60),min:e.min,max:e.max,value:e.value,options:e.options&&[...e.options].map(o=>o.value)}));
  const tries=k.tag==='SELECT'?k.options:k.type==='range'?[k.min||'0',k.max||'100']:k.type==='number'?numbers(k):[null];
  for(const v of tries){const before=await text(q);try{
      if(k.tag==='SELECT')await c.selectOption(v,{timeout:2000});
      else if(k.type==='range'||k.type==='number')await c.evaluate((e,v)=>{e.value=v??e.value;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))},v);
      else await c.click({timeout:2000});
    }catch{console.log(`\n-- ${i+1} ${k.name}: could not be used`);continue}
    const d=changed(before,await text(q));console.log(`\n-- ${i+1} ${k.name}${v!=null?' = '+v:''}: ${d.length?'\n'+d.slice(0,25).join('\n'):'no text changes'}`)}
  await q.close()}
console.log(errors.size?'\nSCRIPT ERRORS:\n'+[...errors].join('\n'):'\nNo script errors.');await b.close();
