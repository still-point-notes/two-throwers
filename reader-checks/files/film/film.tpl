<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Through Zero · A film in nine scenes</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#06131e;color:#f6f3e9;min-height:100svh;display:grid;place-items:center;font:16px system-ui}main{width:min(100vw,1440px)}canvas{display:block;width:100%;aspect-ratio:16/9;cursor:pointer}footer{display:flex;gap:12px;align-items:center;padding:14px;background:#102535;font-size:14px}button,select{font:inherit;background:#18374a;color:inherit;border:1px solid #507080;padding:8px 12px;border-radius:5px;cursor:pointer}button:hover,select:hover{background:#25516b}button{min-width:72px}input{min-width:50px;flex:1;accent-color:#75f2cf}time{font-variant-numeric:tabular-nums}main:fullscreen{display:flex;flex-direction:column;justify-content:center;background:#06131e}main:fullscreen canvas{max-height:calc(100vh - 72px);object-fit:contain}@media(max-width:680px){footer{flex-wrap:wrap;gap:7px}input{order:-1;flex-basis:100%}select{max-width:36%;padding:7px}button{min-width:auto;font-size:13px;padding:8px}time{font-size:11px}}
</style>
<main id="box"><canvas width="1280" height="720" aria-label="Through Zero. A silent film about geometry, reader measurements and interpretation."></canvas>
<footer><button id="toggle">Play</button><input type="range" min="0" max="162" step=".01" value="0" aria-label="Time"><time></time><select aria-label="Scene"></select><button id="wide">Expand</button></footer></main>
<script>
'use strict';
const D=%%DATA%%,canvas=document.querySelector('canvas'),g=canvas.getContext('2d',{alpha:false}),$=x=>document.querySelector(x);
const pi=Math.PI,tw=2*pi,{sin,cos,sqrt,abs,hypot,atan2,round,min,max,floor}=Math;
const A='#ff915c',B='#60bcff',P='#75f2cf',W='#f5f0e2',G='#a1b6c2',S='#6e8999',L='#2b4354',N='#091823',Y='#f6cc77';
const clamp=x=>max(0,min(1,x)),step=(t,a,b)=>clamp((t-a)/(b-a)),ease=(t,a,b)=>.5-.5*cos(pi*step(t,a,b)),mix=(a,b,t)=>a+(b-a)*t,alpha=(c,a)=>c+round(clamp(a)*255).toString(16).padStart(2,'0');
function path(pts,c,l=2,f=null,close=false){if(!pts.length)return;g.beginPath();pts.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y));if(close)g.closePath();if(f){g.fillStyle=f;g.fill()}if(c&&l){g.lineWidth=l;g.strokeStyle=c;g.stroke()}}
function line(x,y,u,v,c=L,l=2){path([[x,y],[u,v]],c,l)}
function circ(x,y,r,c,w=0,b=null){g.beginPath();g.arc(x,y,r,0,tw);if(c){g.fillStyle=c;g.fill()}if(b){g.strokeStyle=b;g.lineWidth=w;g.stroke()}}
function aura(x,y,r,c,v=.25){let d=g.createRadialGradient(x,y,0,x,y,r);d.addColorStop(0,alpha(c,v));d.addColorStop(1,alpha(c,0));g.fillStyle=d;g.fillRect(x-r,y-r,r*2,r*2)}
function tex(s,x,y,z=24,c=W,a='center',face='sans',w=400){g.textAlign=a;g.fillStyle=c;g.font=w+' '+z+'px '+(face=='serif'?'Georgia, Liberation Serif, serif':face=='mono'?'DejaVu Sans Mono, monospace':'Arial, Liberation Sans, sans-serif');g.fillText(s,x,y)}
function lab(s,x,y,c=G,z=18,a='center'){g.letterSpacing='1.5px';tex(s,x,y,z,c,a,'sans',600);g.letterSpacing='0px'}
function within(v,fn){if(v<=0)return;g.save();g.globalAlpha*=min(1,v);fn();g.restore()}
const arc=(x,y,r,d)=>[x+r*sin(d),y-r*cos(d)],seq=(n,f)=>Array.from({length:n},(_,i)=>f(i));
function caption(s,sub=''){tex(s,640,sub?619:638,33,W,'center','serif');if(sub)tex(sub,640,658,22,G)}
const names=['The star','Crossing zero','The field','The pulse','The blind spot','Flip and step','The readers','The three temples','Coming back'];
const cut=[0,16,34,53,72,93,107,132,148,162],total=162;
let scene=0,txt='';
function frame(k,t){
 g.fillStyle=N;g.fillRect(0,0,1280,720);g.lineCap='round';g.lineJoin='round';aura(632,312,500,'#25435b',.39);
 const tag=['EXACT','EXACT','EXACT','EXACT  /  TOY MODEL','EXACT','EXACT','MEASURED','PICTURE','PICTURE'][k],cc=k===6?B:k>6?Y:P;
 lab('0'+(k+1)+'   /   09',55,54,cc,19,'left');tex(names[k],202,57,35,W,'left','serif');lab(tag,1223,54,cc,19,'right');line(55,83,1225,83,L,1);
 for(let j=0;j<9;j++){let x=55+j*131;line(x,691,x+120,691,L,3);let h=step(t,cut[j],cut[j+1]);if(h)line(x,691,x+120*h,691,cc,3)}
}
// A cube's even and odd corners. Change orthonormal basis so z lies on a body diagonal.
const basis=([x,y,z])=>[(x-y)/sqrt(2),(x+y-2*z)/sqrt(6),(x+y+z)/sqrt(3)];
const top4=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]].map(basis),oct=[[1,0,0],[0,1,0],[0,0,1],[-1,0,0],[0,-1,0],[0,0,-1]].map(basis);
function proj(v,a,b,x,y,s){let [u,d,z]=v,q=u*cos(a)-d*sin(a),r=d*cos(a)+u*sin(a);return [x+s*q,y-s*(r*cos(b)+z*sin(b)),z*cos(b)-r*sin(b)]}
function gem(pts,c,lim,v=1){
 within(v,()=>{let E=[];for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++){if(lim===6&&j-i===3)continue;E.push([pts[i],pts[j]])}
 E.sort((a,b)=>a[0][2]+a[1][2]-b[0][2]-b[1][2]);E.forEach(([a,b],i)=>path([a,b],alpha(c,.42+.58*i/E.length),i>E.length/2?3.4:2.1));pts.forEach(([u,v])=>circ(u,v,4.4,c))})
}
function stone(x,y,r,angle=0,b=1.18,v=1){
 let ps=oct.map(p=>proj(p,angle,b,x,y,r));within(v,()=>{aura(x,y,1.25*r,P,.14);for(let i=0;i<8;i++){let f=[0,1,2].map(j=>ps[j+3*((i>>j)&1)]);path(f,null,0,alpha(P,.045+.02*(i%4)),true)}gem(ps,P,6)})
}
function star(x,y,s,a,b,z=1,splay=0,v=1,heart=0){
 for(let j of [1,-1]){let pts=top4.map(([u,d,h])=>proj([u*j,d*j,h*j*z],a,b,x-splay*j,y,s));gem(pts,j==1?A:B,4,v)}
 if(heart)stone(x,y,s,a,b,heart)
}
function one(t){
 let split=265*(1-ease(t,2.5,5.7)),b=mix(1.24,0,ease(t,10.4,14)),a=mix(-.65,pi,ease(t,0,14)),h=ease(t,5.5,7.3)*(1-ease(t,10.6,12));
 star(640,328,128,a,b,1,split,1-.66*h,h);
 if(t<5.6){lab('UP   /   FIRE',226,546,A);lab('DOWN   /   WATER',1054,546,B);caption('Two tetrahedra occupy opposite corners of one cube.')}
 else if(t<11.6){line(647,328,831,237,P,1);circ(640,328,5,W);tex('(0, 0, 0)',848,243,24,P,'left','mono');caption('Their shared heart is an octahedron.','The two solids share a centre.')}
 else caption('Look straight down a long diagonal of the cube.','The shadow forms a six-pointed star.')
}
function two(t){
 let th=pi/2*(ease(t,1.5,4.8)+ease(t,6.3,9.4)+ease(t,11,13.7)+ease(t,14,17.2)),z=cos(th);
 let b=1.28*ease(t,0,1.8);
 line(120,329,757,329,L);star(451,329,135,pi,b,z);lab('3D PROJECTION',450,574,G,17)
 let x=990,y=313,r=123;
 circ(x,y,r,null,1.6,S);line(x-r-26,y,x+r+26,y,L);line(x,y-r-25,x,y+r+25,L);tex('w',x,147,24,G);tex('z',x+r+43,y+8,24,G)
 let u=x+z*r,v=y-sin(th)*r;line(u,v,u,y,G,1.5);line(x,y,u,v,P,3);circ(u,v,7,P);line(x,y,u,y,A,4)
 tex(round(180*th/pi)+'°',x,503,36,P,'center','mono');tex('z′ = z cos θ',x,549,24,W,'center','mono')
 if(t<4)caption('Turn the star in the plane of depth and a fourth axis.','The original fourth coordinate is zero.')
 else if(t<7.3)caption('At a quarter turn, the projected depth reaches zero.','The star stays whole in four dimensions.')
 else if(t<12)caption('Half a turn reverses depth. The upper tip is now below.')
 else caption('Cross zero again. One full turn brings the star home.')
}
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),diff=(u,v)=>u.map((x,j)=>x-v[j]);
function slice(w,t){
 let pol=[];
 for(let cell of D.F){let a=[];
 for(let j=0;j<6;j++)for(let k=j+1;k<6;k++){
 let u=cell[j],v=cell[k];if(dot(u,v)!=.5||u[0]==v[0])continue;let h=(w-u[0])/(v[0]-u[0]);if(h<0||h>1)continue;
 let y=u.slice(1).map((n,i)=>mix(n,v[i+1],h));if(!a.some(b=>hypot(...diff(y,b))<1e-7))a.push(y)}
 if(a.length<3)continue;
 let pts=a.map(p=>proj(p,t*.27,.92,471,328,220)),s=pts.reduce((a,v)=>v.map((x,j)=>a[j]+x/pts.length),[0,0,0]);
 pts.sort((a,b)=>atan2(a[1]-s[1],a[0]-s[0])-atan2(b[1]-s[1],b[0]-s[0]));pol.push([s[2],pts])}
 pol.sort((a,b)=>a[0]-b[0]);pol.forEach(([h,p])=>path(p,h>0?W:S,h>0?2.6:1.3,alpha(h>0?B:S,h>0?.11:.05),true));
 let x=917;line(x,157,x,511,S);for(let i=-2;i<=2;i++){let y=334-88.5*i;line(x-10,y,x+10,y,G,1);tex((i/2).toFixed(1),x+34,y+7,20,G,'left','mono')}
 let y=334-177*w;line(x-46,y,x+21,y,P,4);circ(x,y,7,P);lab('SLICE',x,120,P)
}
const group=i=>i<6?0:i<18?1:2,shade=[A,G,B];
function graph(y=328,s=1){return D.V.map((v,i)=>{let j=group(i),r=j==1?12:6,k=i-[0,6,18][j];return arc(640+s*(j-1)*379,y,(j==1?162:112)*s,tw*k/r)})}
function web(ps,lit=0,z=.7){for(let [i,j] of D.E)path([ps[i],ps[j]],alpha(group(i)==group(j)?S:lit?P:G,(group(i)==group(j)?.32:.37)*z),1.4)}
function three(t){
 if(t<9){slice(.98*sin(pi*(ease(t,.3,8.7)-.5)),t);caption('A moving three-dimensional slice through the 24-cell.','The slice changes as the fourth coordinate moves.')}
 else{let ps=graph();within(ease(t,9,9.6),()=>{web(ps,t>13);ps.forEach(([x,y],i)=>{circ(x,y,12,shade[group(i)],2,N)})
 ;[6,12,6].forEach((n,j)=>{tex(n,640+(j-1)*379,562,34,shade[j],'center','mono')})
 if(t>13)for(let x of [440,840]){lab('24 LINKS',x,144,P);line(x,170,x,491,alpha(P,.3),1)}
 });caption(t<13?'Each dot stands for one octahedral cell.':'Two boundaries. Exactly 24 links across each.','A link joins two cells that share a face. Each cell has eight neighbours.')}
}
function four(t){
 let tick=min(14,floor((t-.8)/.99));tick=max(0,tick);if(t>10.7&&t<14.2)tick=10;if(t>=14.2)tick=11+floor(t-14.2)
 let a=D.diffuse[tick],b=D.wave[tick];lab('STEP  '+String(tick).padStart(2,'0'),640,132,P,20)
 for(let j=0;j<2;j++){
 let d=[a,b][j],x=324+632*j;
 tex(j?'With one step of memory':'Averaging neighbours',x,189,30,W,'center','serif');let ps=graph(313,.5).map(([u,y])=>[u-640+x,y]);web(ps,0,.57);
 ps.forEach(([x,y],i)=>{let q=d.v[i],c=q>=0?P:A,v=clamp(abs(q)*7);circ(x,y,6,L);aura(x,y,29,c,.45*v);circ(x,y,4+v*6,alpha(c,.08+.92*v))});
 line(x-260,495,x+260,495,S,1.4);d.g.forEach((y,k)=>{let u=x+(k-1)*189,c=y<0?A:P;line(u-52,495-y*57,u+52,495-y*57,c,2);g.fillStyle=alpha(c,.52);g.fillRect(u-52,495,104,-y*57);tex((abs(y)<.005?0:y).toFixed(2),u,566,25,c,'center','mono')})
 }
 line(640,174,640,560,L,1.5)
 if(t<5)caption('Start with one unit in a single cell.','The bars total the values in each of the three layers.')
 else if(t<10.7)caption('Averaging settles at ¼, ½, ¼. The wave can overshoot.','Orange bars are negative. The values here are signed.')
 else if(t<14.2)caption('At step 10, the far layer carries 0.82 of the starting unit.','This number comes from one particular choice of memory rule.')
 else caption('The wave comes back. The average stays still.','The two rules use exactly the same neighbours.')
}
function five(t){
 let f=ease(t,8.1,10.3),bad=t>9.2,S0=bad?D.bad:D.good,ps=graph(327,.54).map(([x,y])=>[x-320,y]);
 let left=bad?[8,9,12,15,14,11]:[8,9,13,10,14,15];
 lab('9 SENSORS',320,152,B);web(ps,0,.65)
 ps.forEach(([x,y],i)=>{let sel=S0.includes(i),opp=S0.includes(23-i);circ(x,y,sel?10:8,sel?B:opp?L:N,2,sel?W:opp?S:P)})
 line(640,150,640,565,L,1)
 circ(133,508,7,B);tex('Sensor',151,515,20,W,'left')
 circ(133,543,7,L,1,S);tex('Opposite cell',151,550,20,W,'left')
 circ(330,508,7,N,2,P);tex('Neither',348,515,20,W,'left')
 lab('6 CELLS OUTSIDE THE PAIRS',930,152,P)
 let good=[[8,9,13],[10,14,15]],ring=[8,9,12,15,14,11];
 within(1-f,()=>{good.forEach((tr,j)=>{let p=tr.map((v,k)=>arc(818+230*j,327,102,tw*k/3));path(p,P,3,alpha(P,.06),true);p.forEach(([x,y],k)=>{circ(x,y,19,N,2,P);tex(tr[k]+1,x,y+7,18,W,'center','mono')})})})
 within(f,()=>{let p=ring.map((v,k)=>arc(932,343,145,tw*k/6));path(p,P,2.3,alpha(P,.03),true)
 let idx=step(t,10,20.8)*12,h=floor(idx)%6,frac=idx-floor(idx);let v=p[h],u=p[(h+1)%6];line(...v,...u,P,4);aura(mix(v[0],u[0],frac),mix(v[1],u[1],frac),53,P,.6);
 p.forEach(([x,y],k)=>{let c=k%2?A:B;circ(x,y,26,N,2.5,c);tex(k%2?'+':'−',x,y+10,31,c);})
 })
 tex(bad?'Sensor readings stay at zero':'48 of 48 values recovered',930,550,24,bad?A:P)
 if(t<5.5)caption('A well-placed nine can recover the whole wave.','Six readings in time recover each cell’s present and previous value.')
 else if(t<9.2)caption('Set aside the nine sensors and their opposite cells.','With this placement, the remaining six form two triangles.')
 else if(t<14)caption('Move two sensors. Now the remaining six form a ring.','The alternating pattern on this ring is invisible to all nine sensors.')
 else caption('The plus and minus contributions cancel at every sensor.','Start the same pattern at rest. Each step multiplies it by a common factor.')
}
function six(t){
 let f=ease(t,6.3,7.8),rot=step(t,1.2,5.8)*3,ang=rot*tw/12;
 let x=340,y=329,r=193;
 for(let i=0;i<12;i++){
 let p=arc(x,y,r,i*tw/12),q=arc(x,y,r,(i+1)*tw/12);path([p,q],S,2);
 circ(...p,15,N,1.5,S);let a=ang+i*tw/12;let u=x+r*sin(a)*cos(pi*f),v=y-r*cos(a);circ(u,v,12,i===0?P:i===1?A:G)
 }
 if(t>5.8)line(x,y-225,x,y+225,alpha(B,.48),1.8)
 for(let j=0;j<2;j++){
 let yy=216+j*170;lab(j?'FLIP, THEN STEP':'STEP',684,yy,'#b6d5df',19,'left');
 for(let i=0;i<12;i++){let xx=698+i*42;let pa=step(t-j*4-.27*i,.2,1.2);
 within(pa,()=>{circ(xx,yy+56,15,N,1.2,S);path([0,1,2].map((h)=>arc(xx,yy+56,11,(i+(j?-1:1)*h)*tw/12)),j?B:P,2.7);circ(...arc(xx,yy+56,11,i*tw/12),3,j?B:P)})}
 }
 tex('12 + 12 = 24',915,542,37,W,'center','mono')
 caption(t<6?'A step moves to the next band. A flip reverses the direction.':'Twelve rotations and twelve reflections give 24 moves.','This count belongs to the ring. A link to the 24-cell would need its own proof.')
}
function emblem(x,y,j){
 let c=[Y,W,B][j];circ(x,y,26,null,1.4,alpha(c,.41))
 if(j===0){circ(x,y,11,Y);for(let i=0;i<10;i++)path([arc(x,y,15,tw*i/10),arc(x,y,19,tw*i/10)],Y,1.6)}
 if(j===1){circ(x,y,18,W);circ(x+8,y-5,16,N)}
 if(j===2){circ(x,y,17,'#365b88',1,B);g.beginPath();g.ellipse(x,y,9,17,0,0,tw);g.strokeStyle=B;g.lineWidth=1.6;g.stroke();line(x-16,y,x+16,y,B,1.3)}
}
function chart(which,t){
 let q=!which,base=517,X=119,Wid=1042,pts=[],data=q?D.S:D.R
 tex(q?'Qwen 0.5B    /    96 lookups':'SmolLM2    /    48 lookups',90,143,27,W,'left','serif')
 ;[B,A].forEach((c,i)=>{circ(937+107*i,133,7.5,c);tex(i?'Wrong':'Right',953+107*i,140,20,W,'left')})
 for(let i=0;i<=(q?6:4);i++){let u=i/(q?6:4),x=X+u*Wid;line(x,177,x,base,L,1);tex(q?i*4:u,x,base+31,19,G,'center','mono')}
 line(X,base,X+Wid,base,S,1.6)
 data.slice().sort((a,b)=>a[0]-b[0]||a[1]-b[1]).forEach(([u,m,id],j)=>{
 let x=X+Wid*u/(q?24:1),y=base-15;while(pts.some(([a,b])=>hypot(x-a,y-b)<22))y-=22;
 pts.push([x,y]);let h=ease(t, .5*id/data.length,.5*id/data.length+1.42);
 let from=arc(640,342,145,tw*id/data.length);circ(mix(from[0],x,h),mix(from[1],y,h),9.5,m?A:B)
 })
 lab(q?'ORDERS KEEPING THE ANSWER':'WEIGHTED DISAGREEMENT FROM THE TWO QWENS',640,579,G,16)
}
function seven(t){
 if(t<6){
 let j=min(23,floor(4*t)),n=D.perm[j],v=D.perm[max(j-1,0)],g=ease(t%0.25,.001,.18);
 lab('MIA’S CODE?',328,151,P)
 ;['Mia       6','Uri       2','Miah      4','Gale      1'].forEach((s,i)=>{let y=227+67*mix(v.indexOf(i),n.indexOf(i),g);tex(s,328,y,32,i?G:W,'center','mono')})
 tex(String(j+1).padStart(2,'0')+' / 24',328,528,28,P,'center','mono');line(620,144,620,553,L,2)
 ;['Qwen 0.5B','Qwen 1.5B','SmolLM2 360M'].forEach((v,j)=>{emblem(775,222+j*114,j);tex(v,833,231+j*114,26,W,'left')})
 caption('Four names and four codes. The facts stay put.','Change the order, then check whether the answer changes.')
 }else if(t<13.1){chart(0,t-6);caption('On these pages, many wrong answers changed with the order.','Some right answers changed too. Each dot is one page.')}
 else if(t<20.1){chart(1,t-13.1);caption('The two Qwens often disagreed with SmolLM2’s wrong answers.','These are the original 48 lookup pages.')}
 else{tex('What carried over?',640,202,50,W,'center','serif')
 ;[['24-cell layer choices','No advantage observed',G],['Shuffling the records','Useful on lookups',P],['Asking two other readers','Useful on lookups',P]].forEach(([a,b,c],k)=>{let y=299+k*85;line(192,y+26,1088,y+26,L,1);tex(a,198,y,26,W,'left');tex(b,1082,y,26,c,'right')});
 caption('The geometry suggested a test. The readers supplied the evidence.','Neither warning met the same standard on addition.')}
}
function eight(t){
 let s=t<3.5?0:t<7?1:t<11?2:3;
 lab(['ARK','FIRST TEMPLE','SECOND TEMPLE','THIRD TEMPLE'][s],640,140,Y,21)
 if(s<=1){let h=ease(t,3.4,6.8);stone(640,344,126,t*.28,1.13,1-.49*h);star(640,344,126,t*.28,1.13,1,0,h);circ(640,344,5,P);if(!s)tex('(0, 0, 0)',640,526,21,P,'center','mono')}
 else if(s==2){let ps=graph(354,.94);web(ps,1);ps.forEach(([x,y],i)=>stone(x,y,20,t*.3,1.19,.78))}
 else{
 let v=ease(t,10.9,14.5);g.save();g.beginPath();g.rect(0,155,1280,410);g.clip()
 for(let j=0;j<9;j++){
 let a=(j+v*4)%9,r=92+780*(a/9)**2;
 let pts=seq(6,i=>arc(640,353,r,tw*i/6+.045*a+t*.03));let strength=sin(a*pi/9)*.55;
 within(strength,()=>{path(pts,S,2,null,true);pts.forEach(([x,y])=>circ(x,y,3,G))})
 }
 aura(640,353,169,P,.24);path([[456,353],[532,306],[589,285],[640,279],[691,285],[748,306],[824,353],[748,400],[691,421],[640,427],[589,421],[532,400]],W,2,N,true);stone(640,353,59,t*.5);g.restore()
 }
 g.fillStyle=N;g.fillRect(0,575,1280,107)
 caption(['An ark around the quiet centre.','The star grows outward from its heart.','One centre becomes a field of many cells.','The field, seen from inside.'][s],s==3?'“that I may dwell in them”   ·   an inward reading of Exodus 25:8':'A symbolic reading')
}
function nine(t){
 let k=min(3,floor(t/3.35)),u=t-3.35*k;
 if(k==0){
 let x=200+u*270;
 line(114,332,1166,332,L,1.5)
 let f=x=>{let s=(x-150)%284;return 332+24*Math.exp(-(((s-91)/9)**2))-140*Math.exp(-(((s-107)/7)**2))+57*Math.exp(-(((s-122)/9)**2))-39*Math.exp(-(((s-178)/22)**2))};
 path(seq(1053,i=>[i+114,f(i+114)]),alpha(P,.4),2);path(seq(280,i=>[x-280+i,f(x-280+i)]).filter(q=>q[0]>=114),P,4);aura(x,f(x),60,P,.5);circ(x,f(x),6,P)
 }else if(k==1){for(let i=0;i<15;i++){let j=i%5,y=177+133*floor(i/5),x=329+j*156,h=ease(u,.05*i,.05*i+.8);circ(x,y,20,alpha(G,.48));path([[x-37,y+57],[x-31,y+33],[x,y+23],[x+31,y+33],[x+37,y+57]],null,0,alpha(G,.48),true);within(h,()=>tex('4',x+42,y-5,25,A,'center','mono'))}
 tex('6',98,330,46,B,'center','mono');lab('KEY',98,369,B,15)
 }else if(k==2){
 aura(640,366,230,A,.34)
 for(let i=0;i<9;i++){
 let x=640+33*(i-4),y=422,top=y-269+abs(i-4)*41+33*sin(6*u+i);
 g.beginPath();g.moveTo(x-23,y);g.bezierCurveTo(x-75,y-91,x+26,top+84,x+20*sin(5*u+i),top);g.bezierCurveTo(x+2,top+70,x+88,y-80,x+23,y);g.fillStyle=alpha(i%2?A:Y,.52);g.fill()}
 path([[437,411],[843,411],[777,486],[503,486]],W,2,N,true);line(462,426,818,426,Y,8);aura(640,416,136,Y,.24)
 }else{
 let q=ease(u,0,2.35),x=640,dy=294;
 circ(x,dy-50,102,null,2,S);g.beginPath();g.moveTo(x-204,510);g.bezierCurveTo(x-183,282,x+183,282,x+204,510);g.strokeStyle=S;g.lineWidth=2;g.stroke();
 star(x,422,41,pi+.6*q,1.17,cos(tw*q));aura(x,422,111,P,.29)
 }
 caption(['A heartbeat carries a rhythm forward.','A crowd can share one mistake.','What survives the fire?','Turn inward, then come back.'][k])
}
function draw(t){
 t=max(0,min(total-.001,t));let k=cut.findLastIndex(e=>e<=t);scene=k;
 let time=t-cut[k],d=cut[k+1]-t;
 frame(k,t);g.save();g.beginPath();g.rect(0,92,1280,584);g.clip();
 within(min(k?step(time,0,.36):1,step(d,0,.36)),()=>[one,two,three,four,five,six,seven,eight,nine][k](time));g.restore()
}
let position=0,running=false,prev=0;
const toggle=$('#toggle'),select=$('select'),bar=$('input'),time=$('time');
function clock(n){return floor(n/60)+':'+('0'+floor(n%60)).slice(-2)}
names.forEach((x,i)=>select.add(new Option((i+1)+'   '+x,i)))
function set(v){position=max(0,min(total,v));draw(position===total?total-.45:position);bar.value=position;select.value=scene;time.textContent=clock(position)+' / '+clock(total)}
function run(v){running=v;prev=performance.now();if(v&&position>=total)set(0);toggle.textContent=v?'Pause':position>=total?'Replay':'Play';if(v)requestAnimationFrame(loop)}
function loop(now){if(!running)return;set(position+(now-prev)/1000);prev=now;if(position>=total)run(false);else requestAnimationFrame(loop)}
toggle.onclick=canvas.onclick=()=>run(!running);bar.oninput=()=>set(+bar.value);select.onchange=()=>set(cut[+select.value]+.45)
document.addEventListener('keydown',e=>{if(['INPUT','SELECT','BUTTON'].includes(e.target.nodeName))return;if(e.code==='Space'){e.preventDefault();run(!running)}if(e.key=='ArrowLeft')set(position-5);if(e.key=='ArrowRight')set(position+5)})
$('#wide').onclick=()=>document.fullscreenElement?document.exitFullscreen():$('#box').requestFullscreen()
document.addEventListener('visibilitychange',()=>{if(document.hidden)run(false)})
window.render=draw;set(0)
</script></html>
