// Puts a report's data into the page template, then runs the page's own checks.
//   node build.mjs data.js report.html [pool.json]
// data.js holds one statement: const R={...};
// pool.json is what facts.mjs merged. Facts and sources that data.js refers to by id are taken from it.
import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import vm from 'node:vm';import {spawnSync} from 'node:child_process';import {fileURLToPath} from 'node:url';
const [src,out,poolFile]=process.argv.slice(2);
const stop=m=>{console.error(m);process.exit(1)};
if(!src||!out)stop('usage: node build.mjs data.js report.html [pool.json]');
let data=fs.readFileSync(src,'utf8').trim();
if(!/^\s*const R\s*=/m.test(data))stop('data.js must contain: const R={...};');
if(/<\/script/i.test(data))stop('data.js must not contain a closing script tag');
let meta;
try{meta=vm.runInNewContext(data+'\n;({title:R.title,search:R.search,left:R.left,facts:Object.keys(R.facts||{}),sources:Object.keys(R.sources||{})})',{},{filename:src,timeout:5000})}catch(e){stop(String(e.stack).split('\n').slice(0,4).join('\n'))}
for(const k of ['title','search'])if(!meta[k])stop(`R.${k} is missing`);
let extra='',spare='';
if(poolFile){
  const pool=JSON.parse(fs.readFileSync(poolFile,'utf8')),alias=pool.alias||{};
  // Two files may have cited one address under different ids; the merge kept one, and the other still works here.
  for(const [gone,kept] of Object.entries(alias))if(!meta.sources.includes(gone)&&!pool.sources[gone])data=data.replaceAll(`[[${gone}]]`,`[[${kept}]]`);
  const own=new Set(meta.facts),ownS=new Set(meta.sources),facts={},sources={};
  const named=id=>new RegExp(`\\{\\{${id}\\b|F\\.${id}\\b|(['"\`])${id}(\\[[^\\]]*\\])?(\\|\\w+)?\\1`).test(data);
  for(const [id,f] of Object.entries(pool.facts||{})){if(!named(id))continue;if(own.has(id))stop(`"${id}" is in both data.js and ${poolFile}; keep the pool's and remove yours`);const {q,odd,memo,exact,flag,...rest}=f;facts[id]=rest}
  const want=new Set(Object.values(facts).flatMap(f=>f.s||[]));
  for(const [id,s] of Object.entries(pool.sources||{}))if(!ownS.has(id)&&(want.has(id)||[id,...Object.keys(alias).filter(k=>alias[k]===id)].some(named)||data.includes(`[[${id}]]`)))sources[id]=s;
  const show=f=>Array.isArray(f.v)?f.x.map((x,i)=>x+': '+f.v[i]).join(', '):f.v+' ('+f.p+')',who=f=>[].concat(f.s||[]).map(s=>pool.sources[s]?.[1]||s).join('; '),L=meta.left||{};
  const over=Object.entries(pool.facts||{}).filter(([id])=>!named(id)&&!own.has(id)),items=pool.items||[];
  spare='\n\n===== COLLECTED, NOT ON THE PAGE =====\n'+over.map(([id,f])=>`${id}  ${f.n}  ${f.u.replace('|',' ')} ${show(f)}  [${who(f)}]${f.flag?'  FLAG: '+f.flag:''}`).join('\n')+'\n\n===== COLLECTED IN WORDS =====\n'+items.map(i=>`${i.id}  ${i.date||''} ${i.text}  [${who(i)}]${i.flag?'  FLAG: '+i.flag:''}`).join('\n')+'\n';
  // A fact that a helper flagged as cutting against the story is used, or answered in R.left.
  const open=[...over.map(([id,f])=>[id,f.flag]),...items.map(i=>[i.id,i.flag])].filter(([id,g])=>g&&String(L[id]||'').trim().split(/\s+/).length<5);
  if(open.length)stop(open.map(([id,g])=>`R.left.${id}: flagged as "${g}". Use it, or say in R.left where the page deals with it or why it doesn't matter`).join('\n')+`\n${open.length} flagged facts to answer`);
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
if(!poolFile){const n=path.join(path.dirname(path.resolve(src)),'notes.md');if(fs.existsSync(n))spare='\n\n===== NOTES FROM COLLECTING =====\n'+fs.readFileSync(n,'utf8')}
if(text){
  // The page as plain text, then what was collected and left out: read it through before handing over.
  const f=out.replace(/\.html?$/,'')+'.txt';fs.writeFileSync(f,text+spare);console.log(`Page text${spare?' and the collected facts that are not on it':''}: ${f}`)}
if(r.stderr)process.stderr.write(r.stderr.split('\n').slice(0,12).join('\n')+'\n');
process.exit(r.status??1);
