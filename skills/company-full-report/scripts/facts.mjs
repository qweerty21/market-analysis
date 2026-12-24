// Checks, merges and looks up collected facts.
//   node facts.mjs check facts.json              every fact complete, and its value found in its quote
//   node facts.mjs merge pool.json a.json b.json joins the files, reports conflicts
//   node facts.mjs merge pool.json pool.json c.json adds to an earlier pool (name it first)
//   node facts.mjs list pool.json [word]         one line per fact and item
//   node facts.mjs show pool.json id [id ...]    full entry with quote and source
//   node facts.mjs moves pool.json [id] [from to] the largest moves of every long series, or of one, between two dates
import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';
const [cmd,file,...rest]=process.argv.slice(2),stop=m=>{console.error(m);process.exit(1)};
const KIND=['person','holder','event','claim','reason','peer'],GRADE=['reported','press','market','estimate'];
const read=f=>{try{return JSON.parse(fs.readFileSync(f,'utf8'))}catch(e){stop(`${f}: ${e.message}`)}};
// The page's own lists of sites that republish data, and of words about the work, so both checks agree.
let AGG=null,LEFT=null,CHG=null;try{const t=fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)),'../assets/template.html'),'utf8');AGG=new RegExp(t.match(/const AGG=\/(.+?)\/,isP=/)[1]);LEFT=new RegExp(t.match(/,LEFT=\/(.+?)\/i;/)[1],'i');CHG=new RegExp(t.match(/const CHG=\/(.+?)\/i,/)[1],'i')}catch{}
const isDate=d=>/^\d{4}-\d\d-\d\d$/.test(d)&&!isNaN(Date.parse(d));

// A value matches its quote if some number there has the same digits, whatever the scale, separators or rounding.
const mant=x=>{x=Math.abs(x);return x?x/10**Math.floor(Math.log10(x)+1e-12):0};
function numbers(q){const out=[];for(const t of String(q).match(/\d[\d.,\u00a0' ]*\d|\d/g)||[])for(const p of [t,...t.split(/\s+/)]){const c=p.replace(/[\s\u00a0']/g,'');out.push(+c.replace(/[.,]/g,''));const m=/^(.*)[.,](\d+)$/.exec(c);if(m)out.push(+(m[1].replace(/[.,]/g,'')+'.'+m[2]))}return out.filter(isFinite)}
function inQuote(v,q){if(v===0)return /\b0|nil|none|nihil|zero|[-–—]/i.test(q);const s=String(Math.abs(v)).replace(/^0\.0*|\./g,'').length,tol=Math.max(.51*10**(1-s),1e-9),m=mant(v);return numbers(q).some(n=>{const k=mant(n);return Math.abs(k-m)<=tol||Math.abs(k-m*10)<=tol*10||Math.abs(k*10-m)<=tol})}

// known: sources of files merged earlier, which a later file may cite by id.
function check(d,name,known={},fresh=false){const P=[],bad=(w,m)=>P.push(`${name} ${w}: ${m}`),S=d.sources||{},used=new Set;
  for(const [k,s] of Object.entries(S)){const [t,p,u,dt,pr,cut]=Array.isArray(s)?s:[];if(cut!==undefined&&cut!=='part')bad('sources.'+k,"the sixth value can only be 'part': the document was read only in part");let U=null;try{U=new URL(u)}catch{}
    if(!t||!p)bad('sources.'+k,'needs a title and a publisher');
    if(U?.protocol!=='https:')bad('sources.'+k,'needs a full https address');else{if(U.pathname==='/'&&!U.search)bad('sources.'+k,'links to a home page; link the document');if(pr===true&&AGG?.test(U.hostname))bad('sources.'+k,`${U.hostname} republishes data, so it is not primary`)}
    if(!isDate(dt))bad('sources.'+k,'date must be YYYY-MM-DD');if(typeof pr!=='boolean')bad('sources.'+k,'fifth value must be true (primary) or false')}
  const src=(w,s)=>{const a=[].concat(s||[]);if(!a.length)bad(w,'has no source (s)');a.forEach(x=>{used.add(x);if(!S[x]&&!known[x])bad(w,`source "${x}" is not in sources`)});return a};
  for(const [k,f] of Object.entries(d.facts||{})){const w='facts.'+k;if(!/^[a-z]\w*$/i.test(k))bad(w,'id must be letters, digits and _');
    if(!f.n)bad(w,'needs a name (n)');if(typeof f.u!=='string'||!f.u.includes('|'))bad(w,"needs a unit (u) as before|after, such as 'Rp|tn'");if(!GRADE.includes(f.g))bad(w,'g must be '+GRADE.join(', '));
    const a=src(w,f.s);if(f.g==='reported'&&a.some(x=>{const z=S[x]||known[x];return z&&z[4]!==true}))bad(w,'is graded reported, but a source is not primary');
    const series=Array.isArray(f.x);if(series?!Array.isArray(f.v)||f.v.length!==f.x.length:typeof f.v!=='number')bad(w,series?'x and v differ in length':'v must be a number');if(!series&&!f.p)bad(w,'needs a period (p)');if(fresh&&!f.from&&/%/.test(f.u||'')&&CHG?.test(f.n||'')&&!/\bshare of\b/i.test(f.n))bad(w,`is a change, so add from: what the source measures it against, as a period ("9M 2025") or its words ("before the war")`);const wk=LEFT?.exec(f.note||'');if(wk)bad(w,`note is printed for the reader, so "${wk[0]}" belongs in memo`);
    const q=[].concat(f.q||[]).join(' \n ');if(!q.trim())bad(w,'has no quote (q)');else if(!f.odd){const miss=[].concat(f.v).filter(v=>typeof v==='number'&&!inQuote(v,q));if(miss.length)bad(w,`${miss.join(', ')} is not in the quote; correct it, or say why in "odd"`)}}
  (d.items||[]).forEach((i,n)=>{const w='items.'+(i.id||n);if(!i.id||!KIND.includes(i.kind)||!i.text)bad(w,'needs id, text and kind ('+KIND.join(', ')+')');src(w,i.s);if(!i.q)bad(w,'has no quote (q)');if(i.kind==='event'&&!/^\d{4}(-\d\d){0,2}$/.test(i.date||''))bad(w,'an event needs a date')});
  for(const k of Object.keys(S))if(!used.has(k))bad('sources.'+k,'supports nothing; remove it');
  return P}

const num=v=>typeof v==='number'?v.toLocaleString('en-US',{maximumFractionDigits:4}):'–';
const val=f=>{const [a,b]=f.u.split('|'),z=v=>a+num(v)+b;return Array.isArray(f.x)?f.x.map((x,i)=>`${x}: ${z(f.v[i])}`).join(', '):`${z(f.v)} (${f.p})`};
const line=(id,f,S)=>`${id}  ${f.n}  ${val(f)}  [${f.g}, ${[].concat(f.s).map(s=>S[s]?.[1]||s).join('; ')}]${f.note?'  '+(f.note.length>90?f.note.slice(0,90)+'…':f.note):''}${f.odd?'  ODD: '+f.odd:''}${f.exact===false?'  (not an exact row)':''}${f.flag?'  FLAG: '+f.flag:''}`;

if(cmd==='check'){if(!file)stop('usage: node facts.mjs check facts.json');const d=read(file),P=check(d,path.basename(file),{},true);console.log(P.length?P.join('\n')+`\n${P.length} to fix`:`OK: ${Object.keys(d.facts||{}).length} facts, ${(d.items||[]).length} items, ${Object.keys(d.sources||{}).length} sources`);process.exitCode=P.length?1:0}
else if(cmd==='merge'){if(!file||!rest.length)stop('usage: node facts.mjs merge pool.json a.json b.json');
  const out={sources:{},facts:{},items:[]},P=[],C=[],byUrl={},alias={},seen={},same=(a,b)=>JSON.stringify(a)===JSON.stringify(b),
   // 706 and 705.7 are one figure, rounded
   dp=x=>(String(x).split('.')[1]||'').length,near=(a,b)=>same(a,b)||[].concat(a).length===[].concat(b).length&&[].concat(a).every((x,i)=>{const y=[].concat(b)[i],d=Math.min(dp(x),dp(y));return typeof x==='number'&&typeof y==='number'&&(d>0||Math.min(Math.abs(x),Math.abs(y))>=100)?Math.abs(x-y)<=.501*10**-d:x===y});
  for(const f of rest){if(path.resolve(f)===path.resolve(file)&&f!==rest[0])continue;const d=read(f),n=path.basename(f),map={};
    // An earlier pool brings the ids that its own merge gave up; pages and later files may still use them.
    const from=Object.entries(d.alias||{}).filter(([k,id])=>d.sources?.[id]&&!alias[k]&&!out.sources[k]);for(const [k,id] of from)alias[k]=id;
    P.push(...check(d,n,Object.fromEntries(Object.entries(alias).map(([k,id])=>[k,out.sources[id]]))));
    for(const [k,s] of Object.entries(d.sources||{})){if(!Array.isArray(s))continue;const u=s[2];if(byUrl[u]){map[k]=byUrl[u];const o=out.sources[byUrl[u]];if(o[4]!==s[4]){C.push(`source ${u}: called primary in one file and not in another; taken as not primary`);o[4]=false}}else{let id=k,i=2;while(out.sources[id]||alias[id])id=k+'_'+i++;map[k]=byUrl[u]=id;out.sources[id]=[...s]}}
    for(const [k,id] of from)if(map[id])alias[k]=map[id];
    // A later file may cite a source by the id any earlier file gave it, also when that id was merged into another.
    for(const k in map)alias[k]??=map[k];const to=x=>map[x]||alias[x]||x,re=s=>Array.isArray(s)?[...new Set(s.map(to))]:to(s);
    for(const [k,v] of Object.entries(d.facts||{})){const g={...v,s:re(v.s)},key=[v.n,v.p||[].concat(v.x||[]).join(),v.u].join('|').toLowerCase();if(out.facts[k]){const df=[['v','value'],['p','period'],['x','series'],['u','unit'],['n','name'],['note','basis or note'],['from','starting point'],['flag','flag']].filter(([a])=>!same(out.facts[k][a],g[a])).map(a=>a[1]);if(df.length)C.push(`id ${k} is used twice with a different ${df.join(', ')}, in ${n} and an earlier file; the first is kept. Rename one if they are two facts`);continue}if(seen[key]&&!near(out.facts[seen[key]].v,g.v))C.push(`${seen[key]} and ${k}: "${v.n}" ${v.p||''} is ${num([].concat(out.facts[seen[key]].v)[0])} in one and ${num([].concat(g.v)[0])} in the other`);seen[key]??=k;out.facts[k]=g}
    for(const i of d.items||[]){if(out.items.some(o=>o.id===i.id)){C.push(`item id ${i.id} is used twice; the first is kept`);continue}out.items.push({...i,s:re(i.s)})}}
  const gone=Object.entries(alias).filter(([k,id])=>k!==id&&!out.sources[k]);if(gone.length)out.alias=Object.fromEntries(gone);
  fs.writeFileSync(file,JSON.stringify(out,null,1));
  console.log(`${Object.keys(out.facts).length} facts, ${out.items.length} items, ${Object.keys(out.sources).length} sources in ${file}`);if(C.length)console.log('\nCONFLICTS to settle at the source:\n'+C.join('\n'));if(P.length){console.log('\nFAULTS, do not use these until fixed:\n'+P.join('\n'));process.exitCode=1}}
else if(cmd==='list'){if(!file)stop('usage: node facts.mjs list pool.json [word]');const d=read(file),w=rest.join(' ').toLowerCase(),L=[...Object.entries(d.facts).map(([k,f])=>line(k,f,d.sources)),...d.items.map(i=>`${i.id}  ${i.kind}${i.date?' '+i.date:''}  ${i.text}  [${[].concat(i.s).map(s=>d.sources[s]?.[1]||s).join('; ')}]${i.flag?'  FLAG: '+i.flag:''}`)];console.log(L.filter(l=>l.toLowerCase().includes(w)).join('\n'))}
else if(cmd==='show'){if(!file||!rest.length)stop('usage: node facts.mjs show pool.json id');const d=read(file);for(const id of rest){const f=d.facts[id]||d.items.find(i=>i.id===id);console.log(f?`${id} ${JSON.stringify(f,null,1)}\n${[].concat(f.s).map(s=>`source ${s}: ${(d.sources[s]||[]).join(' | ')}`).join('\n')}`:`${id}: not found`)}}
else if(cmd==='moves'){if(!file)stop('usage: node facts.mjs moves pool.json [id] [from to]');const d=read(file),big=(()=>{const t=fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)),'../assets/template.html'),'utf8');return new Function(t.match(/^function bigMoves.*$/m)[0]+';return bigMoves')()})(),[id,a,b]=rest,L=Object.entries(d.facts).filter(([k,f])=>Array.isArray(f.x)&&(id?k===id:f.x.length>=8));if(!L.length)stop(id?`${id}: no such series`:'No series with eight points or more. Collect the price by day or week, or the accounts by quarter');
  for(const [k,f] of L){const i=f.x.map((x,j)=>j).filter(j=>f.v[j]!=null&&(!a||f.x[j]>=a)&&(!b||f.x[j]<=b));if(i.length<3)continue;const [u,v]=f.u.split('|');console.log(`${k}  ${f.n}, ${i.length} points, ${f.x[i[0]]} to ${f.x[i[i.length-1]]}: ${u}${num(f.v[i[0]])}${v} to ${u}${num(f.v[i[i.length-1]])}${v}`);for(const m of big(i.map(j=>f.x[j]),i.map(j=>f.v[j]),/%/.test(f.u)))console.log(`  ${m.from} to ${m.to}: ${num(m.a)} to ${num(m.b)}${m.g==null?'':`, ${m.g>0?'+':''}${m.g.toFixed(1)}%`}${m.part==null||Math.abs(m.part)>999?'':`, ${m.part.toFixed(0)}% of the whole change`}`)}}
else stop('usage: node facts.mjs check|merge|list|show|moves ...');
