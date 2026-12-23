// Puts a report's data into the page template, then runs the page's own checks.
//   node build.mjs data.js report.html [pool.json]
// data.js holds one statement: const R={...};
// pool.json is what facts.mjs merged. Facts and sources that data.js refers to by id are taken from it.
import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import vm from 'node:vm';import {spawnSync} from 'node:child_process';import {fileURLToPath} from 'node:url';
const [src,out,poolFile]=process.argv.slice(2);
const stop=m=>{console.error(m);process.exit(1)};
if(!src||!out)stop('usage: node build.mjs data.js report.html [pool.json]');
const data=fs.readFileSync(src,'utf8').trim();
if(!/^\s*const R\s*=/m.test(data))stop('data.js must contain: const R={...};');
if(/<\/script/i.test(data))stop('data.js must not contain a closing script tag');
let meta;
try{meta=vm.runInNewContext(data+'\n;({title:R.title,search:R.search,facts:Object.keys(R.facts||{}),sources:Object.keys(R.sources||{})})',{},{filename:src,timeout:5000})}catch(e){stop(String(e.stack).split('\n').slice(0,4).join('\n'))}
for(const k of ['title','search'])if(!meta[k])stop(`R.${k} is missing`);
let extra='';
if(poolFile){
  const pool=JSON.parse(fs.readFileSync(poolFile,'utf8')),own=new Set(meta.facts),ownS=new Set(meta.sources),facts={},sources={};
  const named=id=>new RegExp(`\\{\\{${id}\\b|F\\.${id}\\b|(['"\`])${id}(\\[[^\\]]*\\])?(\\|\\w+)?\\1`).test(data);
  for(const [id,f] of Object.entries(pool.facts||{})){if(!named(id))continue;if(own.has(id))stop(`"${id}" is in both data.js and ${poolFile}; keep the pool's and remove yours`);const {q,odd,...rest}=f;facts[id]=rest}
  const want=new Set(Object.values(facts).flatMap(f=>f.s||[]));
  for(const [id,s] of Object.entries(pool.sources||{}))if(!ownS.has(id)&&(want.has(id)||named(id)||data.includes(`[[${id}]]`)))sources[id]=s;
  const js=o=>JSON.stringify(o).replace(/</g,'\\u003c');
  extra=`\n// Collected facts, added by the build.\nR.facts={...${js(facts)},...R.facts};R.sources={...${js(sources)},...R.sources};`;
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
process.stdout.write(r.stdout);if(r.stderr)process.stderr.write(r.stderr.split('\n').slice(0,12).join('\n')+'\n');
process.exit(r.status??1);
