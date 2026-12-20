import {execFileSync} from 'node:child_process';
import {existsSync,cpSync,mkdtempSync,rmSync,readFileSync,lstatSync,readdirSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
process.chdir(fileURLToPath(new URL('.',import.meta.url)));
const git=(...args)=>execFileSync('git',args,{encoding:'utf8'}).trim();
function check(dir,name){
 if(!readFileSync(join(dir,'SKILL.md'),'utf8').split(/\r?\n/).some(x=>x.trim()==='name: '+name)) throw Error('Invalid skill '+name);
 console.log('OK',name);
}
const base='.opencode/skills/';
for(const name of ['latex-polish','latex-paper-en']) check(base+name,name);
for(const [repo,folder,name] of [
 ['Dracoqhl/latex-paper-polisher','','latex-paper-polisher'],
 ['logicface/codex-local-skills','global-skills/research-writing-polish','research-writing-polish']
]){
 const dest=base+name;
 if(!existsSync(dest)){
 const temp=mkdtempSync(join(tmpdir(),'ieee-skills-'));
 try{
 git('clone','--depth','1','https://github.com/'+repo+'.git',temp);
 console.log(repo,git('-C',temp,'rev-parse','HEAD'));
 const src=join(temp,folder);
 if(lstatSync(src).isSymbolicLink()) throw Error('Unexpected symlink');
 check(src,name);
 cpSync(src,dest,{recursive:true,errorOnExist:true,force:false,filter:p=>!p.split(/[\\/]/).includes('.git')&&!lstatSync(p).isSymbolicLink()});
 }finally{rmSync(temp,{recursive:true,force:true})}
 }
 check(dest,name);
}
console.log('Review downloaded files before use. DeepL key present:',Boolean(process.env.DEEPL_API_KEY));
