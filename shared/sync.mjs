// Copies the shared files into each skill, so that every skill folder works alone.
//   node shared/sync.mjs          copy
//   node shared/sync.mjs --check  only report differences, exit 1 if there are any
import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url)),skills=path.join(here,'../skills'),only=process.argv.includes('--check');
const page=['assets/template.html','scripts/build.mjs','references/method.md','references/case.md','references/challenge.md','references/page.md','references/review.md','references/sweep.md','scripts/facts.mjs','references/collector.md'],
 team=[...page,'references/helpers.md','references/company-types.md'],
 USE={'market-deep-dive':page,'company-full-report':[...team,'references/ownership.md'],'company-financial-report':team,'company-event-report':[...team,'references/ownership.md']};
let n=0;const say=(f,m)=>{n++;console.log(m+' '+path.relative(path.join(here,'..'),f))};
for(const [skill,files] of Object.entries(USE)){
  for(const f of files){const a=fs.readFileSync(path.join(here,f)),t=path.join(skills,skill,f);if(fs.existsSync(t)&&fs.readFileSync(t).equals(a))continue;say(t,only?'differs:':'copied:');if(!only){fs.mkdirSync(path.dirname(t),{recursive:true});fs.writeFileSync(t,a)}}
  for(const d of ['assets','scripts','references']){const p=path.join(skills,skill,d);if(fs.existsSync(p))for(const f of fs.readdirSync(p))if(!files.includes(d+'/'+f))say(path.join(p,f),'not in shared/:')}
}
if(!n)console.log('All skills match shared/.');else if(only)process.exitCode=1;
