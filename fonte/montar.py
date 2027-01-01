import re,json,subprocess,sys
import os;HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path.insert(0,HERE);from i18n_data import ROWS,THL,LOG
s=open('index.src.html',encoding='utf-8').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)>=1,'NÃO ACHEI: '+a[:80]; s=s.replace(a,b) if cnt==0 else s.replace(a,b,cnt)
# ---------- motor: diário estruturado ----------
rep("log:['A partida começou. '+players[turn].name+' joga primeiro.']","log:[{k:'start',n:players[turn].name}]")
rep("say(S,(a[0]?a[0].name:'Ninguém')+' venceu a partida!')","say(S,{k:'win',n:a[0]?a[0].name:null})")
rep("say(S,p.name+' perdeu '+th(S).roles[p.cards[i].r]+'.')","say(S,{k:'lost',n:p.name,r:p.cards[i].r})")
rep("say(S,p.name+' está fora do jogo.')","say(S,{k:'out',n:p.name})")
rep("say(S,me.name+' recebeu '+coins(S,n)+'.')","say(S,{k:'gain',n:me.name,c:n})",0)
rep("say(S,me.name+' pegou '+coins(S,n)+' de '+tg.name+'.')","say(S,{k:'steal',n:me.name,c:n,m:tg.name})")
rep("say(S,ch.name+' contestou, mas '+c.name+' tinha mesmo '+R+' e troca essa carta por outra do baralho.')","say(S,{k:'chalFail',n:ch.name,m:c.name,r:role})")
rep("say(S,ch.name+' contestou e acertou: '+c.name+' não tinha '+R+'.')","say(S,{k:'chalOk',n:ch.name,m:c.name,r:role})")
rep("say(S,me.name+': '+actName(S,x.a)+(tg?' em '+tg.name:'')+(D.role?' (diz ter '+th(S).roles[D.role]+')':'')+'.')","say(S,Object.assign({k:'act',n:me.name,a:x.a},tg?{m:tg.name}:{},D.role?{r:D.role}:{}))")
rep("say(S,'O bloqueio de '+P(S,S.block.by).name+' valeu. A ação não acontece.')","say(S,{k:'blockOk',n:P(S,S.block.by).name})")
rep("say(S,P(S,x.pid).name+' bloqueia dizendo ter '+th(S).roles[x.role]+'.')","say(S,{k:'block',n:P(S,x.pid).name,r:x.role})")
rep("say(S,me.name+' trocou cartas com o baralho.')","say(S,{k:'exch',n:me.name})")
assert "say(S,'" not in s and "say(S,me.name+" not in s
# ---------- interface ----------
rep("S.log.slice().reverse().map(t=>'<li>'+esc(t)+'</li>')","S.log.slice().reverse().map(e=>'<li>'+esc(logText(e))+'</li>')")
rep("if($('gamenote').textContent.startsWith('Não'))note('')","if($('gamenote').textContent===_L('Não consegui salvar agora. Tente de novo.'))note('')")
rep("/* ---------- ajustes ---------- */","""/* ---------- ajustes ---------- */
const logText=e=>{if(typeof e==='string')return e;const th=TH[S&&S.theme]||TH.classico,G=I18N.LOG,f=(k,o)=>(G[k]||'').replace(/\\{(\\w)\\}/g,(m,x)=>o[x]);
  const o={n:e.n==null?G.nobody:e.n,m:e.m,r:e.r?th.roles[e.r]:'',c:e.c!=null?e.c+' '+th.coin[e.c===1?0:1]:'',a:e.a?Engine.actName(S||{},e.a):'',o:e.o};
  return e.k==='act'?f('act',o)+(e.m?f('on',o):'')+(e.r?f('claims',o):'')+'.':f(e.k,o)};
const LANGS=[['pt','Português'],['en','English'],['es','Español'],['fr','Français']];""")
rep("  if(d.cfgclose){","  if(d.lang){if(d.lang!==I18N.lang){ls.set('amem.lang',d.lang);location.reload()}return}\n  if(d.cfgclose){")
i=s.rindex("</style>")
s=s[:i]+""".lgs{display:grid;grid-template-columns:1fr 1fr;gap:8px}.lgs button{padding:12px 6px;font-size:15px}.lgs button.on{background:var(--ac);color:#111}
"""+s[i:]
# ---------- embrulhar os textos da interface ----------
m=re.search(r'(<script id="ui">)([\s\S]*?)(</script>)',s);ui=m.group(2)
open('/tmp/ui.js','w').write(ui)
# 1ª passada só para colher os trechos de texto que existem
json.dump({},open('/tmp/d0.json','w'))
subprocess.run(['node','i18n_wrap.js','/tmp/ui.js','/tmp/d0.json','/tmp/runs.json'],check=True,capture_output=True,env=dict(os.environ,NODE_PATH=os.environ.get('AMEM_NODE_PATH','/home/claude/t/node_modules')))
runs=json.load(open('/tmp/runs.json'))
a=s.index('<body');b=s.index('<script id="engine">');body=re.sub(r'<style.*?</style>','',s[a:b],flags=re.S)
runs+= [t for t in re.findall(r'>([^<>]+)<',body)]+re.findall(r'(?:placeholder|aria-label)="([^"]+)"',body)
trimmed={r.strip() for r in runs}|set(runs)
D={'en':{},'es':{},'fr':{}};unused=[]
for k,en,es,fr in ROWS:
    keys=[k]
    if k.endswith('~'):
        keys=[r for r in trimmed if r.startswith(k[:-1])]
        if len(set(x.strip() for x in keys))!=1:print('PREFIXO',repr(k),'casou',len(keys));
        keys=list({x.strip() for x in keys})
    elif k not in trimmed and k.strip() not in trimmed and not k.startswith('v:'):unused.append(k)
    for kk in keys:D['en'][kk]=en;D['es'][kk]=es;D['fr'][kk]=fr
print('chaves sem uso:',unused)
json.dump(D['en'],open('/tmp/den.json','w'),ensure_ascii=False)
r=subprocess.run(['node','i18n_wrap.js','/tmp/ui.js','/tmp/den.json','/tmp/runs.json'],check=True,capture_output=True,env=dict(os.environ,NODE_PATH=os.environ.get('AMEM_NODE_PATH','/home/claude/t/node_modules')),text=True)
print(r.stderr.strip());ui2=r.stdout
s=s[:m.start(2)]+ui2+s[m.end(2):]
# trechos com letras que ficaram sem tradução
has=lambda x:x in D['en'] or x.strip() in D['en']
falta=sorted({x.strip() for x in runs if re.search(r'[A-Za-zÀ-ÿ]{3,}',x) and not has(x) and (' ' in x.strip() or re.search(r'[À-ÿ]',x) or re.match(r'^[A-ZÀ-Ý][a-zà-ÿ]+[.!?:]?$',x.strip()))})
print('SEM TRADUÇÃO (%d):'%len(falta));[print('  ',repr(x)[:150]) for x in falta]
# ---------- script de idiomas ----------
rt=open('i18n_rt.js').read()
i18n='''<script id="i18n">
'''+rt+'''
const I18N=(()=>{const DICT='''+json.dumps(D,ensure_ascii=False,separators=(',',':'))+''',THL='''+json.dumps(THL,ensure_ascii=False,separators=(',',':'))+''',LOGS='''+json.dumps(LOG,ensure_ascii=False,separators=(',',':'))+''';
  let lang=null;try{lang=localStorage.getItem('amem.lang')}catch(e){}
  if(!LOGS[lang]){const n=((typeof navigator!=='undefined'&&navigator.language)||'pt').slice(0,2).toLowerCase();lang=LOGS[n]?n:'pt'}
  if(THL[lang])for(const k in THL[lang])Object.assign(Engine.TH[k],THL[lang][k]);
  const L=lang==='pt'?(x=>x):makeL(DICT[lang]);
  if(lang!=='pt'&&typeof document!=='undefined'){document.documentElement.lang=lang;
    const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const p=n.parentNode&&n.parentNode.nodeName;if(p==='SCRIPT'||p==='STYLE')continue;const v=n.nodeValue,r=L.tr?L.tr(v):v;if(r!==v)n.nodeValue=r}
    for(const el of document.querySelectorAll('[placeholder],[aria-label]'))for(const a of ['placeholder','aria-label']){const v=el.getAttribute(a);if(v&&L(v)!==v)el.setAttribute(a,L(v))}}
  return {lang,L,LOG:LOGS[lang]}})();
const _L=I18N.L;
</script>

'''
rep('<script id="art">',i18n+'<script id="art">')
import time,hashlib
BUILD=time.strftime('%Y%m%d-%H%M')+'-'+hashlib.md5(s.encode()).hexdigest()[:6]
s=s.replace('__BUILD__',BUILD);open('../versao.json','w').write(json.dumps({'v':BUILD}))
# ---------- política de segurança: só roda o script que saiu daqui ----------
import base64
H=["'sha256-"+base64.b64encode(hashlib.sha256(x.encode()).digest()).decode()+"'" for x in re.findall(r'<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>',s)]
CSP="default-src 'self'; script-src 'self' "+' '.join(H)+"; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: blob:; media-src 'self' blob:; connect-src 'self' https://0.peerjs.com wss://0.peerjs.com; worker-src 'self'; manifest-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'"
s=s.replace('__CSP__','<meta http-equiv="Content-Security-Policy" content="'+CSP+'">')
open('../index.html','w',encoding='utf-8').write(s);print('ok',len(s)//1024,'KB')
