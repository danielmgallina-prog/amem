/* tradução em tempo de execução: troca cada trecho de texto (fora das marcações) pelo equivalente no idioma */
function makeL(D){const cache=new Map(),has=k=>Object.prototype.hasOwnProperty.call(D,k);
  const tr=seg=>{if(has(seg))return D[seg];const m=seg.match(/^(\s*)([\s\S]*?)(\s*)$/);return has(m[2])?m[1]+D[m[2]]+m[3]:seg};
  const L=s=>{if(typeof s!=='string')return s;let c=cache.get(s);if(c!==undefined)return c;
    let out='',buf='',tag=false;
    for(const ch of s){if(ch==='<'){if(buf){out+=tr(buf);buf=''}tag=true;out+=ch}else if(ch==='>'){if(tag){tag=false;out+=ch}else{out+=buf+ch;buf=''}}else if(tag)out+=ch;else buf+=ch}
    if(buf)out+=tr(buf);
    out=out.replace(/(placeholder|aria-label)="([^"]+)"/g,(m,a,v)=>has(v)?a+'="'+D[v]+'"':m);
    cache.set(s,out);return out};
  L.tr=tr;return L}
