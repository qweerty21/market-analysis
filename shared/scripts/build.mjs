// Puts a report's data into the page template, then runs the page's own checks.
//   node build.mjs data.js report.html [pool.json]            while writing
//   node build.mjs data.js report.html [pool.json] --final    before handing over: were the readers' findings settled?
// data.js holds one statement: const R={...};
// pool.json is what facts.mjs merged. Facts and sources that data.js refers to by id are taken from it.
import fs from 'node:fs';import crypto from 'node:crypto';import os from 'node:os';import path from 'node:path';import vm from 'node:vm';import {spawnSync} from 'node:child_process';import {fileURLToPath} from 'node:url';
const final=process.argv.includes('--final'),[src,out,poolFile]=process.argv.slice(2).filter(a=>a!=='--final');
const stop=m=>{console.error(m);process.exit(1)};
if(!src||!out)stop('usage: node build.mjs data.js report.html [pool.json]');
let data=fs.readFileSync(src,'utf8').trim();
if(!/^\s*const R\s*=/m.test(data))stop('data.js must contain: const R={...};');
if(/<\/script/i.test(data))stop('data.js must not contain a closing script tag');
let meta;
try{meta=vm.runInNewContext(data+'\n;({title:R.title,search:R.search,sample:R.sample,left:R.left,facts:Object.keys(R.facts||{}),sources:Object.keys(R.sources||{})})',{},{filename:src,timeout:5000})}catch(e){stop(String(e.stack).split('\n').slice(0,4).join('\n'))}
for(const k of ['title','search'])if(!meta[k])stop(`R.${k} is missing`);
// The argument is settled before the page is written: case.md holds it, challenge.md what an opponent found, with an answer to each finding.
const home=path.dirname(path.resolve(src)),has=f=>fs.existsSync(path.join(home,f))&&fs.readFileSync(path.join(home,f),'utf8').trim();
if(!meta.sample){
  if(!has('case.md'))stop('case.md is missing beside '+src+'. Settle the argument first, as in references/case.md');
  // Every claim answers the questions that catch a false one.
  const C=[...has('case.md').matchAll(/^## *(C\d+)\b[\s\S]*?(?=^#{1,2} |(?![\s\S]))/gm)],LB=['Answer','Covers','Where in time','Reasons given','Its own answer','Rivals','Twins','Holds from','Direction','Against','Grade'],lack=[];
  if(!C.length)stop('case.md has no claims headed "## C1", as in references/case.md');
  for(const m of C)for(const l of LB){const v=(new RegExp('^[-*\\s]*(?:\\*\\*)?'+l+'(?:\\*\\*)?:(?:\\*\\*)?([\\s\\S]*?)(?=^[-*\\s]*(?:\\*\\*)?(?:'+LB.join('|')+')(?:\\*\\*)?:|(?![\\s\\S]))','m').exec(m[0])||[])[1]?.trim()||'';if(l==='Grade'?!/^\**(firm|likely|open)\b/i.test(v):v.split(/\s+/).length<4)lack.push(`${m[1]} ${l}`)}
  if(lack.length)stop(`case.md: missing or too short: ${lack.join(', ')}. Each line is a test that a claim has to pass; see references/case.md`);
  const c=has('challenge.md');if(!c)stop('challenge.md is missing beside '+src+'. Have the case attacked first, as in references/case.md');
  const F=[...c.matchAll(/^#{2,3} *(F\d+)\b[\s\S]*?(?=^#{1,3} |(?![\s\S]))/gm)],mute=F.filter(m=>!/^Settled: *\S+( +\S+){4,}/m.test(m[0])).map(m=>m[1]);
  if(!F.length&&!/^No findings/m.test(c))stop('challenge.md has no findings headed "## F1", and no line "No findings"');
  if(mute.length)stop(`challenge.md: ${mute.join(', ')} not answered. Under each finding write "Settled: " and what you changed, or the figure that shows it is wrong`);
}
let extra='',spare='',todo=[];
if(poolFile){
  const pool=JSON.parse(fs.readFileSync(poolFile,'utf8')),alias=pool.alias||{};
  // Two files may have cited one address under different ids; the merge kept one, and the other still works here.
  for(const [gone,kept] of Object.entries(alias))if(!meta.sources.includes(gone)&&!pool.sources[gone])data=data.replaceAll(`[[${gone}]]`,`[[${kept}]]`);
  const own=new Set(meta.facts),ownS=new Set(meta.sources),facts={},sources={};
  const named=id=>new RegExp(`\\{\\{${id}\\b|F\\.${id}\\b|(['"\`])${id}(\\[[^\\]]*\\])?(\\|\\w+)?\\1`).test(data);
  for(const [id,f] of Object.entries(pool.facts||{})){if(!named(id))continue;if(own.has(id))stop(`"${id}" is in both data.js and ${poolFile}; keep the pool's and remove yours`);const {q,odd,memo,exact,flag,...rest}=f;facts[id]=exact===false||!q||odd?rest:{...rest,q}}
  const want=new Set(Object.values(facts).flatMap(f=>f.s||[]));
  for(const [id,s] of Object.entries(pool.sources||{}))if(!ownS.has(id)&&(want.has(id)||[id,...Object.keys(alias).filter(k=>alias[k]===id)].some(named)||data.includes(`[[${id}]]`)))sources[id]=s;
  const show=f=>Array.isArray(f.v)?f.x.map((x,i)=>x+': '+f.v[i]).join(', '):f.v+' ('+f.p+')',who=f=>[].concat(f.s||[]).map(s=>pool.sources[s]?.[1]||s).join('; '),L=meta.left||{};
  const over=Object.entries(pool.facts||{}).filter(([id])=>!named(id)&&!own.has(id)),items=pool.items||[];
  spare='\n\n===== COLLECTED, NOT ON THE PAGE =====\n'+over.map(([id,f])=>`${id}  ${f.n}  ${f.u.replace('|',' ')} ${show(f)}  [${who(f)}]${f.flag?'  FLAG: '+f.flag:''}`).join('\n')+'\n\n===== COLLECTED IN WORDS =====\n'+items.map(i=>`${i.id}  ${i.date||''} ${i.text}  [${who(i)}]${i.flag?'  FLAG: '+i.flag:''}`).join('\n')+'\n';
  // A fact that a helper flagged as cutting against the story is used, or answered in R.left.
  const open=[...over.map(([id,f])=>[id,f.flag]),...items.map(i=>[i.id,i.flag])].filter(([id,g])=>g&&String(L[id]||'').trim().split(/\s+/).length<5);
  if(open.length)stop(open.map(([id,g])=>`R.left.${id}: flagged as "${g}". Use it, or say in R.left where the page deals with it or why it doesn't matter`).join('\n')+`\n${open.length} flagged facts to answer`);
  todo=[...items.map(i=>i.id),...over.map(([id])=>id)];
  const js=o=>JSON.stringify(o).replace(/</g,'\\u003c');
  extra=`\n// Collected facts, added by the build.\nR.facts={...${js(facts)},...R.facts};R.sources={...${js(sources)},...R.sources};{const al=${js(alias)};for(const f of Object.values(R.facts))if(f.s)f.s=Array.isArray(f.s)?f.s.map(s=>R.sources[s]?s:al[s]||s):R.sources[f.s]?f.s:al[f.s]||f.s}`;
}
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let page=fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)),'../assets/template.html'),'utf8');
const put=(re,s)=>{if(!re.test(page))stop('template.html has changed: '+re+' not found');page=page.replace(re,()=>s)};
put(/<title>.*?<\/title>/,`<title>${esc(meta.title)}</title>`);
put(/<meta name="claude:search" content="[^"]*">/,`<meta name="claude:search" content="${esc(meta.search)}">`);
put(/(?<=<script>\n)\/\/ ===== REPORT[\s\S]*?(?=\n<\/script>)/,data+extra);
fs.writeFileSync(out,page);
const dir=fs.mkdtempSync(path.join(os.tmpdir(),'report-')),js=path.join(dir,'check.cjs');
fs.writeFileSync(js,[...page.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]).join('\n'));
const r=spawnSync(process.execPath,[js],{encoding:'utf8'});
fs.rmSync(dir,{recursive:true});
const [log,text]=r.stdout.split('=====TEXT\n');process.stdout.write(log);
if(!poolFile){const n=path.join(home,'notes.md');if(fs.existsSync(n))spare='\n\n===== NOTES FROM COLLECTING =====\n'+fs.readFileSync(n,'utf8')}
const saved=v=>path.join(home,'versions',v+'.txt');
if(text){
  // The page as plain text, then what was collected and left out: read it through before handing over.
  const f=out.replace(/\.html?$/,'')+'.txt';const v=crypto.createHash('sha256').update(text).digest('hex').slice(0,8);fs.writeFileSync(f,`Version ${v}\n\n`+text+spare);
  // Every version is kept, so that the last build can see which sentences a reader has had before them.
  if(!meta.sample){fs.mkdirSync(path.join(home,'versions'),{recursive:true});fs.writeFileSync(saved(v),text)}
  console.log(`Page text${spare?' and the collected facts that are not on it':''}: ${f}`)}
if(r.stderr)process.stderr.write(r.stderr.split('\n').slice(0,12).join('\n')+'\n');
if(final&&!meta.sample){
  // The page is ready when two referees have read it, everything collected was held against it, and each finding has an answer.
  const N=[],settled=(f,re)=>{const t=has(f);if(!t){N.push(`${f} is missing: ${re}`);return''}const F=[...t.matchAll(/^## *([RS]\d+)\b[\s\S]*?(?=^## |(?![\s\S]))/gm)];if(!F.length&&!/^No findings/m.test(t))N.push(`${f} has no findings headed "## R1", and no line "No findings"`);const m=F.filter(x=>!/^Settled: *\S+( +\S+){4,}/m.test(x[0])).map(x=>x[1]);if(m.length)N.push(`${f}: ${m.join(', ')} not answered with a line "Settled: …"`);return t};
  const a=settled('review-1.md','have the page refereed, as in references/page.md'),b=settled('review-2.md','the second referee reads the repaired page; it was skipped'),ver=t=>/version\b[^\n]{0,20}?\b([0-9a-f]{8})\b/i.exec(t)?.[1];
  if(a&&b){if(!ver(a)||!ver(b))N.push('each review names the version it read, from the top of report.txt');else if(ver(a)===ver(b)&&/^## *R\d/m.test(a))N.push('both referees read the same version; the second one reads the repaired page')}
  // The delivered page may have lost sentences since the last reading, or got back ones read earlier. Anything else is new and needs a reader.
  const R3=[a,b,settled('review-3.md','the sentences written after the second reading have been read by nobody')];for(let n=4;has(`review-${n}.md`);n++)R3.push(settled(`review-${n}.md`,''));
  if(R3.every(Boolean)&&text){const cut=t=>t.split('\n').flatMap(l=>l.split(/(?<=[.?!])\s+/)).map(s=>s.replace(/\s+/g,' ').trim()).filter(Boolean),read=new Set;
    R3.forEach((t,i)=>{const v=ver(t);if(!v||!fs.existsSync(saved(v)))N.push(`review-${i+1}.md: ${v?`version ${v} was never built here`:'names no version'}; copy the one at the top of report.txt that was read`);else cut(fs.readFileSync(saved(v),'utf8')).forEach(s=>read.add(s))});
    const fresh=[...new Set(cut(text))].filter(s=>!read.has(s));if(!N.length&&fresh.length)N.push(`${fresh.length} lines on the page were written after the last reading. Cut them, restore the old ones, or have a new reader check them and write review-${R3.length+1}.md:\n`+fresh.slice(0,8).map(s=>'  '+(s.length>160?s.slice(0,160)+'…':s)).join('\n'))}
  if(poolFile){const t=has('sweep.md')||'';if(!t)N.push('sweep.md is missing: have everything collected held against the page, as in references/sweep.md');else{const L=Object.fromEntries(t.split('\n').map(l=>/^\W*(\w+)\s*\|\s*(used|nothing|adds|weakens|contradicts)\b(.*)$/i.exec(l)).filter(Boolean).map(m=>[m[1],m])),no=todo.filter(i=>!L[i]);if(no.length)N.push(`sweep.md: no line for ${no.slice(0,12).join(', ')}${no.length>12?` and ${no.length-12} more`:''}`);const un=Object.values(L).filter(m=>/adds|weakens|contradicts/i.test(m[2])&&!/Settled: *\S+( +\S+){3,}/.test(m[3])).map(m=>m[1]);if(un.length)N.push(`sweep.md: ${un.slice(0,12).join(', ')} not answered with "Settled: …" on its line`)}}
  if(r.status||N.length){console.log((N.length?N.join('\n')+'\n':'')+'NOT READY');process.exit(1)}
  console.log('READY');
}
process.exit(r.status??1);
