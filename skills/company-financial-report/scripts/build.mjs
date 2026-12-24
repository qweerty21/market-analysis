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
try{meta=vm.runInNewContext(data+'\n;({title:R.title,search:R.search,sample:R.sample,left:R.left,hero:[R.hero?.headline,R.hero?.lead,R.hero?.but].flat().filter(Boolean).join(" "),calc:Object.fromEntries(Object.entries(R.facts||{}).map(([k,f])=>[k,String(f.f||"")])),facts:Object.keys(R.facts||{}),sources:Object.keys(R.sources||{})})',{},{filename:src,timeout:5000})}catch(e){stop(String(e.stack).split('\n').slice(0,4).join('\n'))}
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
  // The headline is chosen after the facts are read: moves first, then what speaks against each candidate.
  const part=h=>(new RegExp('^## *'+h+'\\b[^\\n]*\\n([\\s\\S]*?)(?=^#{1,2} |(?![\\s\\S]))','m').exec(has('case.md'))||[])[1]?.trim()||'',rows=t=>t.split('\n').filter(l=>/^\s*(?:[-*]|\d+[.)])\s+\S/.test(l)),mv=part('Moves'),ag=rows(part('Against')),hl=rows(part('Headlines tried'));
  if(rows(mv).length<2&&mv.split(/\s+/).length<12)stop('case.md lacks "## Moves": the largest moves from facts.mjs moves, each with its cause or "not known", as in references/case.md');
  const dunno=rows(mv).filter(l=>/\b(?:cause|reason)s?\b[^.;]{0,20}\b(?:unknown|not (?:known|collected|found))|\bno (?:known )?(?:cause|reason) (?:is |was )?(?:known|found|collected|in the pool)/i.test(l)&&(l.match(/Searched:[^]*/i)?.[0].match(/["\u201c][^"\u201c\u201d]{6,}["\u201d]/g)||[]).length<2&&!/Searched: *no web/i.test(l));
  if(dunno.length)stop("case.md Moves: a cause may be called unknown only after a search for those very days. Add to the line Searched: and at least two queries in double quotes that name the thing and the date, or Searched: no web, if this run has none\n"+dunno.map(l=>'  '+l.slice(0,120)).join('\n'));
  if(ag.length<3)stop('case.md lacks "## Against": the three to six strongest facts that don\'t fit the easy story, strongest first, one line each as "- id: …", as in references/case.md');
  if(hl.length<3||!hl.some(l=>/\bchosen\b/i.test(l)))stop('case.md lacks "## Headlines tried": at least three, each with the fact from Against that hurts it most, and one marked "chosen", as in references/case.md');
  if(poolFile){const pool=JSON.parse(fs.readFileSync(poolFile,'utf8')),al=pool.alias||{},known=id=>pool.facts?.[id]||(pool.items||[]).find(i=>i.id===id)||(meta.facts.includes(id)?{}:null),idOf=l=>(l.match(/\b[A-Za-z]\w*\b/g)||[]).filter(known),no=ag.filter(l=>!idOf(l).length);
    if(no.length)stop('case.md Against: no fact or item of the pool is named in\n'+no.map(l=>'  '+l.slice(0,120)).join('\n'));
    // The strongest one stands beside the headline: printed there, used in a figure printed there, or its source cited there.
    const top=idOf(ag[0]),toks=[...meta.hero.matchAll(/\{\{(\w+)/g)].map(m=>m[1]),deep=(k,n=0)=>n>6?[]:[k,...[...(meta.calc[k]||'').matchAll(/F\.(\w+)/g)].flatMap(m=>deep(m[1],n+1))],shown=new Set(toks.flatMap(k=>deep(k))),cites=new Set([...meta.hero.matchAll(/\[\[(\w+)\]\]/g)].map(m=>al[m[1]]||m[1]));
    if(!top.some(id=>shown.has(id)||(pool.items||[]).some(i=>i.id===id&&[].concat(i.s||[]).some(s=>cites.has(al[s]||s)))))stop(`The strongest fact against the headline (${top.join(', ')}, first line of Against in case.md) is not on the first screen. Put it into hero.but or the lead, and weaken the headline if it doesn't survive beside it`)}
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
  // Repairs cut or weaken. A figure that wasn't on the page at the first reading is a new claim, unless the finding was that it was missing.
  if(a&&text){const v=ver(a);if(v&&fs.existsSync(saved(v))){const old=fs.readFileSync(saved(v),'utf8'),dig=s=>s.match(/\d[\d.,]*\d|\d/g)||[],had=new Set(dig(old)),flat=s=>s.replace(/[^\p{L}\d]+/gu,' ').trim().toLowerCase(),was=new Set(old.split('\n').flatMap(l=>l.split(/(?<=[.?!])\s+/)).map(flat)),said=flat(['sweep.md',...Array.from({length:9},(_,i)=>`review-${i+1}.md`)].map(f=>has(f)||'').join('\n').split('\n').filter(l=>/Settled: *added\b/i.test(l)).join(' ')),
    more=[...new Set(text.split('===== NOTES ON')[0].split('\n').flatMap(l=>l.split(/(?<=[.?!])\s+/)).map(s=>s.trim()))].filter(s=>s&&!was.has(flat(s))&&dig(s).some(d=>!had.has(d))&&!said.includes(flat(s).slice(0,40).trim()));
    if(more.length)N.push(`${more.length} lines bring a figure that wasn't on the page at the first reading:\n${more.slice(0,8).map(s=>'  '+(s.length>160?s.slice(0,160)+'…':s)).join('\n')}\nA repair cuts or weakens the sentence that was wrong; it doesn't replace it with another claim. Cut these. Only where the finding was that a fact or caveat is missing, keep the line and quote its first words in that finding: Settled: added "…"`)}}
  if(poolFile){const t=has('sweep.md')||'';if(!t)N.push('sweep.md is missing: have everything collected held against the page, as in references/sweep.md');else{const L=Object.fromEntries(t.split('\n').map(l=>/^\W*(\w+)\s*\|\s*(used|nothing|adds|weakens|contradicts)\b(.*)$/i.exec(l)).filter(Boolean).map(m=>[m[1],m])),no=todo.filter(i=>!L[i]);if(no.length)N.push(`sweep.md: no line for ${no.slice(0,12).join(', ')}${no.length>12?` and ${no.length-12} more`:''}`);const mt=/^# *Main thing[\s\S]*/m.exec(t)?.[0];if(!mt||!/Settled: *\S+( +\S+){4,}/.test(mt))N.push('sweep.md: the main thing against the headline has no line "Settled: …" saying where on the first screen the reader meets it, or how the headline was weakened');const un=Object.values(L).filter(m=>/adds|weakens|contradicts/i.test(m[2])&&!/Settled: *\S+( +\S+){3,}/.test(m[3])).map(m=>m[1]);if(un.length)N.push(`sweep.md: ${un.slice(0,12).join(', ')} not answered with "Settled: …" on its line`)}}
  if(r.status||N.length){console.log((N.length?N.join('\n')+'\n':'')+'NOT READY');process.exit(1)}
  console.log('READY');
}
process.exit(r.status??1);
