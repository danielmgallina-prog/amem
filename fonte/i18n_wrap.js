// uso: node i18n_wrap.js <ui.js> <dict-en.json> -> escreve ui embrulhado em stdout; relatório em stderr
const fs=require('fs'),acorn=require('acorn');eval(fs.readFileSync(__dirname+'/i18n_rt.js','utf8'));
const src=fs.readFileSync(process.argv[2],'utf8'),D=JSON.parse(fs.readFileSync(process.argv[3],'utf8')),L=makeL(D);
const ast=acorn.parse(src,{ecmaVersion:2022});const reps=[],runs=new Set();
const textRuns=s=>{const r=[];let buf='',tag=false;for(const ch of s){if(ch==='<'){if(buf)r.push(buf);buf='';tag=true}else if(ch==='>'){if(!tag){buf=''}tag=false}else if(!tag)buf+=ch}if(buf)r.push(buf);return r};
(function walk(n,p,key){if(!n||typeof n!=='object')return;if(Array.isArray(n)){n.forEach(x=>walk(x,p,key));return}
  if(n.type==='Literal'&&typeof n.value==='string'){
    const skip=(p.type==='Property'&&key==='key'&&!p.computed)||(p.type==='BinaryExpression'&&/^[=!]==?$/.test(p.operator))||p.type==='SwitchCase'||(p.type==='MemberExpression'&&key==='property');
    textRuns(n.value).forEach(x=>runs.add(x));
    if(!skip&&L(n.value)!==n.value)reps.push([n.start,n.end])}
  for(const k in n)if(k!=='type'&&n[k]&&typeof n[k]==='object')walk(n[k],n,k)})(ast,{type:'Root'},'');
let out=src;reps.sort((a,b)=>b[0]-a[0]).forEach(([a,b])=>{out=out.slice(0,a)+'_L('+out.slice(a,b)+')'+out.slice(b)});
acorn.parse(out,{ecmaVersion:2022});
fs.writeFileSync(process.argv[4],JSON.stringify([...runs]));process.stdout.write(out);console.error('literais embrulhados:',reps.length);
