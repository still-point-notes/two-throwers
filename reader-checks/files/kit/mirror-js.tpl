(() => {
const mm=$('mm'), mb=$('mb'), mg=$('mg'), mi=$('mitem'), bank=%%MIRROR_ROWS%%;
let rows=[];
function add(el,cls,txt,par){
 const t=document.createElement(el);t.className=cls;t.textContent=txt;par.append(t);return t
}
function display(){
 let r=rows[+mi.value]; if(!r)return;
 const raw=[r.f,r.r],avg=(raw[0]+raw[1])/2,first=avg>0?0:1;
 const desc=[['Forward',raw[0]],['Reverse, aligned',raw[1]],['Mean',avg]];
 if(r.h){desc.push(['Hint · '+r.options[first],r.h[0]],['Hint · '+r.options[1-first],r.h[1]])}
 $('mcase').textContent='Which is bigger?   '+r.options[0]+'   or   '+r.options[1];
 const lim=Math.max(1e-10,...desc.map(x=>Math.abs(x[1]))),el=$('mbars');el.replaceChildren();
 for(let [t,s] of desc){
  const h=add('div','mrow','',el);add('span','',t,h);
  let y=add('div','mtrack','',h),a=s>0?0:s<0?1:null;
  const z=add('div','mfill','',y);
  const c=a===null?'#76838a':a===r.key?'#125c9f':'#b34411';
  z.style.backgroundColor=c;z.style.width=(Math.abs(s)*50/lim)+'%';z.style.left=(50+Math.min(0,s)*50/lim)+'%';
  let fmt=Math.abs(s)>0 && Math.abs(s)<.001?s.toExponential(1):s.toFixed(3);
  let label=add('span','mnum',(s>0?'+':'')+fmt,h);label.style.color=c;
  add('span','mout',a===null?'Hold':r.options[a],h).style.color=c
 }
 $('mkey').textContent='Answer key · '+r.options[r.key]+'   /   '+(r.group==='split'?'Opposite values, same seat':r.group==='same'?'Same value, opposite seats':'Score tie');
}
function refill(){
 const base=bank[mm.value][mb.value];
 for(const o of mg.options)o.disabled=o.value!=='all'&&!base.some(r=>r.group===o.value);
 if(mg.options[mg.selectedIndex].disabled)mg.value='all';
 rows=base.filter(r=>mg.value==='all'||r.group===mg.value);mi.replaceChildren();
 rows.forEach((r,i)=>{mi.add(new Option(r.i+' · '+r.options.join(' / '),i))});
 const right=fn=>rows.filter(r=>fn(r)*(r.key?-1:1)>0).length;
 $('msummary').textContent=rows.length+' comparisons   ·   Correct forward '+right(r=>r.f)+'   /   reverse '+right(r=>r.r)+'   /   mean '+right(r=>r.f+r.r);
 $('mexplain').textContent='Blue is right. Orange is wrong. Each item has its own scale. '+(mb.value==='new'?'The last two rows each average two fresh orders with one named expression suggested in advance. Each letter is scored even if the unrestricted response would have been different.':'Earlier pairs combine Bigger and Max scores. No hints were tested on this sample.');
 display()
}
[mm,mg,mb].forEach(x=>x.onchange=refill);mi.onchange=display;
function step(s){mi.selectedIndex=(mi.selectedIndex+rows.length+s)%rows.length;display()}
$('mprev').onclick=()=>step(-1);$('mnext').onclick=()=>step(1);refill()
})();
