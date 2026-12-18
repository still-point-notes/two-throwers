<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The question and the check · Reader study</title>
<style>
*{box-sizing:border-box}html{scroll-padding-top:75px}body{margin:0;background:#faf9f4;color:#112e3d;font:17px/1.55 Arial,sans-serif}header{background:#102e3e;color:#fffaf1;padding:40px 5vw 44px}header div,main{width:min(1080px,92%);margin:auto}main{padding-bottom:8vh}header div{width:min(1080px,100%)}h1,h2{font:normal clamp(36px,5vw,65px)/1.1 Georgia,serif;letter-spacing:-.025em;margin:16px auto 18px}h2{font-size:clamp(29px,4vw,43px);margin-top:60px;padding-top:20px;border-top:1px solid #b9c5c9}header p{margin:6px 0;font-size:18px;color:#e0ecef}small,.tag{font-size:13px;letter-spacing:.06em;font-weight:650;text-transform:uppercase}header .tag{color:#9cedd8}nav{position:sticky;top:0;z-index:5;border-bottom:1px solid #ccd8da;display:flex;gap:18px;align-items:center;background:#faf9f4;padding:12px max(calc(50% - 540px),4%)}nav a{color:inherit;white-space:nowrap;font-weight:600}nav select{flex:1;max-width:465px}button,select{padding:8px 12px;background:white;color:#102e3e;min-width:0;border:1px solid #9aafb5;border-radius:6px;font:inherit;font-size:15px}button,select,input{cursor:pointer}select{min-height:42px;line-height:1.3;font-family:Arial,sans-serif;font-size:16px}#cohort{height:44px}#explore{margin:30px auto 8px}#cohort{width:100%;font-size:17px}label{display:block;font-weight:600;font-size:15px}label select{margin-top:6px}.options{display:flex;align-items:center;flex-wrap:wrap;margin-top:16px;gap:12px 22px}.options label{display:flex;align-items:center;gap:12px}input{accent-color:#1766b2}.options label:nth-child(2){flex:1}input[type=range]{width:100%;min-width:85px}.stats{display:grid;grid-template-columns:repeat(4,1fr);border-block:1px solid #b9c5c9;margin:28px 0 16px;gap:12px;padding:12px 0}.stats span{display:block;font-size:15px}.stats b{display:block;font:40px Georgia,serif;font-variant-numeric:tabular-nums}.blue{color:#125c9f}.orange{color:#b34411}.legend{display:flex;align-items:center;gap:22px;flex-wrap:wrap;font-size:14px}.legend span{font-weight:bold}#dots{display:grid;grid-template-columns:repeat(24,1fr);gap:4px;padding-block:14px}#dots button{border-radius:50%;background:var(--color);aspect-ratio:1;border:none;padding:2px;color:white;font-size:12px;opacity:.71}#dots button.in{opacity:1;box-shadow:inset 0 0 0 2px #fff,0 0 0 1px var(--color)}#dots button[aria-pressed=true]{outline:3px solid #102e3e;outline-offset:0;opacity:1}#details{background:#edf2f1;display:grid;grid-template-columns:1fr 1fr;gap:22px;padding:20px 24px}h3{font:normal 24px Georgia,serif;margin:2px 0 8px}#details p{margin:5px auto;font-size:15px}#detailText{word-break:break-word}#strip{display:grid;grid-template-columns:repeat(8,1fr);gap:4px;margin-top:9px}#strip span{text-align:center;background:white;font-size:16px;padding:5px;overflow:hidden;border-radius:3px}#strip .match{background:#294b5c;color:white}.scroller{overflow:auto;margin:24px 0;border-block:1px solid #c1cdd0}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.35;font-variant-numeric:tabular-nums}td,th{text-align:right;padding:10px 12px}th{background:#173849;color:#fff}th:first-child,td:first-child{text-align:left;min-width:147px}td{white-space:nowrap}td:last-child{white-space:normal}tr:nth-of-type(even){background:#e8f0f0}p{max-width:770px}a{color:#175586}article p{margin-block:1em}code,pre{font-family:monospace}footer{color:#49616b;font-size:13px}output{font-variant-numeric:tabular-nums}
@media(max-width:780px){body{font-size:16px}.stats{grid-template-columns:repeat(2,1fr)}.stats b{font-size:32px}#dots{grid-template-columns:repeat(12,1fr)}#details{grid-template-columns:1fr;gap:12px}.options label{width:100%}.options label:nth-child(2){flex-basis:100%}.options label select{width:65%}.legend{gap:8px}#dots button{font-size:10px}h2{margin-top:32px}nav{gap:10px}nav a{font-size:14px}header{padding:25px 5%}}
@media print{nav,#explore{display:none}header{background:white;color:#102e3e;padding:0}header div{width:100%}header p,header .tag{color:#102e3e}main,header div{width:100%}h1{font-size:32px}h2{font-size:21px;break-after:avoid;margin-top:18px}body{font-size:11px}table{font-size:9px}td,th{padding:4px;white-space:normal}th:first-child,td:first-child{min-width:0}th{background:#eee;color:#102e3e}.scroller{overflow:visible;break-inside:avoid}}
</style>
<header id="top"><div><span class="tag">Reader experiments</span><h1>The question and the check</h1><p>Which answers would you send for review?</p></div></header>
<nav><a href="#explore">Review desk</a><select id="jump" aria-label="Go to section"><option value="">Study results</option>%%NAV%%</select></nav>
<main>
<section id="explore">
<label>Sample<select id="cohort"><option value="enlarged">New · Qwen 0.5B · 269 steady lookups</option><option value="new-lookup-smol">New · SmolLM2 · 48 lookups</option><option value="new-lookup-qwen">New · Qwen 0.5B · first 48 lookups</option><option value="new-sum-smol">New · SmolLM2 · 48 sums</option><option value="new-sum-qwen">New · Qwen 0.5B · 48 sums</option><option value="old-lookup-smol">Replay · SmolLM2 · 48 lookups</option><option value="old-lookup-qwen">Replay · Qwen 0.5B · 48 lookups</option><option value="old-lookup-large">Replay · Qwen 1.5B · 48 lookups</option></select></label>
<div class="options">
<label>Warning <select id="method"><option value="order">Fewest orders kept</option><option value="gap">Smallest original lead</option><option value="risk">Qwen disagreement</option></select></label>
<label>Reviews <input id="budget" type="range" min="0" max="269" value="53"><output id="val"></output></label><button id="reset">Study budget</button></div>
<div class="stats" aria-live="polite"><div class="blue"><b id="rf"></b><span>Right answers flagged</span></div><div class="orange"><b id="ef"></b><span>Mistakes caught</span></div><div><b id="ra"></b><span>Expected at random</span></div><div><b id="em"></b><span>Mistakes missed</span></div></div>
<div class="legend"><span class="blue">● Right</span><span class="orange">● Wrong</span><span>Ring = sent for review</span> Highest risk first · ties by page ID</div>
<div id="dots"></div><section id="details"><div id="detailText"></div><div><h3>All 24 record orders</h3><div id="strip"></div><p>Dark squares repeat the original reply. Hover for the row order.</p></div></section>
<p>Each dot is one page. Select a dot to inspect its replies. The study budget is one fifth of each sample rounded down. Moving the slider explores other budgets after the fact. The first 48 and the steady subset overlap.</p></section>
<article>%%DOC%%</article><footer>Offline copy · All computation on this page uses recorded replies.</footer></main>
<script>
const data=%%DATA%%, $=id=>document.getElementById(id),m=$('method'),c=$('cohort'),k=$('budget');
let ranked=[],selected=0;
function inspect(i){
 selected=i;let q=ranked[i];
 for(let a of $('dots').children)a.setAttribute('aria-pressed',String(+a.dataset.id===i))
 const box=$('detailText');box.replaceChildren();
 let put=(tag,s)=>{let u=document.createElement(tag);u.textContent=s;box.append(u)};
 put('h3','Page '+q.i+'   ·   '+(q.bad?'Wrong':'Right'));put('p',q.page.map(x=>x.join(' = ')).join('    ·    '));
 put('p',q.ask+'   ·   Key '+q.key+'   ·   Original '+(q.choice||'∅')+'   ·   Reversed '+(q.back||'∅'));
 put('p',q.count+'/24 kept   ·   Lead '+q.gap.toFixed(3)+(q.risk!=null?'   ·   Disagreement '+q.risk.toFixed(3):''));
 let f=$('strip');f.replaceChildren();let ord=[];
 function step(pre,rest){if(rest.length===0)ord.push(pre);else rest.forEach((v,i)=>step(pre.concat(v),rest.filter(x=>x!==v)))}
 step([],[0,1,2,3]);
 q.orders.forEach((x,j)=>{let a=document.createElement('span');a.textContent=x||'∅';a.title=ord[j].map(k=>q.page[k][0]).join(' · ');if(x===q.choice)a.className='match';f.append(a)})
}
function count(){
 let n=+k.value,bad=ranked.reduce((a,x)=>a+x.bad,0),got=ranked.slice(0,n).reduce((a,x)=>a+x.bad,0);
 $('val').textContent=n;$('rf').textContent=n-got;$('ef').textContent=got+' / '+bad;$('em').textContent=bad-got;$('ra').textContent=(n*bad/ranked.length).toFixed(2)
 for(let a of $('dots').children)a.classList.toggle('in',+a.dataset.id<n)
}
function show(reset){
 let d=data[c.value],has=d[0].risk!=null;
 m.options[2].disabled=!has;
 if(reset){m.value=has?'risk':'order';k.max=d.length;k.value=Math.floor(d.length/5)}
 let score=r=>m.value==='order'?-r.count:m.value==='gap'?-r.gap:r.risk;
 ranked=d.slice().sort((a,b)=>score(b)-score(a)||a.i-b.i);
 $('dots').replaceChildren();
 ranked.forEach((r,i)=>{let a=document.createElement('button');a.dataset.id=i;a.title='Page '+r.i+' · '+(r.bad?'Wrong':'Right');a.textContent=r.i;a.setAttribute('aria-label',a.title);a.style.setProperty('--color',r.bad?'#b34411':'#125c9f');a.onclick=()=>inspect(i);$('dots').append(a)})
 inspect(0);count()
}
m.onchange=()=>show(false);c.onchange=()=>show(true);k.oninput=count;$('reset').onclick=()=>{k.value=Math.floor(ranked.length/5);count()}
$('jump').onchange=e=>{if(e.target.value)$(e.target.value).scrollIntoView();e.target.value=''}
show(true)
</script></html>
