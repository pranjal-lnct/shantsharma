document.body.append(Object.assign(document.createElement('div'),{className:'progress'}));
const HI=document.documentElement.lang==='hi', ROOT=HI?'../':'';
const nOf=(a,b)=>HI?b+' में से '+a:a+' of '+b;
const $=id=>document.getElementById(id);
function el(tag,text,cls){ const n=document.createElement(tag); if(text) n.textContent=text; if(cls) n.className=cls; return n; }
if($('stories')) $('stories').append(...PAGE.stories.map(x=>{ const a=el('article',null,x.photo?'':'plain'), d=el('div');
  if(x.photo){ const i=el('img'); i.src=ROOT+x.photo; i.alt=x.alt||''; i.loading='lazy'; a.append(i); }
  d.append(el('h3',x.title)); const w=[x.place,x.years].filter(Boolean).join(', '); if(w) d.append(el('p',w,'where')); d.append(el('p',x.text)); a.append(d); return a; }));
const L=[...PAGE.links]; if(PAGE.email) L.unshift({label:PAGE.email,url:'mailto:'+PAGE.email});
$('links').append(...L.map(l=>{ const a=el('a',l.label); a.href=l.url; return a; }));

if($('photos')){
  let list=[], at=0; const every=PAGE.photos.flatMap(g=>g.items); list=every;
  const show=i=>{ at=(i+list.length)%list.length; const p=list[at]; $('big').src=ROOT+'images/'+p.file; $('big').alt=p.alt; $('cap').textContent=p.caption+' ('+nOf(at+1,list.length)+')'; };
  const thumb=new Map(), calm=matchMedia('(prefers-reduced-motion:reduce)');
  const morph=(img,change)=>{ if(!document.startViewTransition||calm.matches) return change(); if(img) img.style.viewTransitionName='photo'; return document.startViewTransition(change).finished.finally(()=>{ if(img) img.style.viewTransitionName=''; }); };
  const shut=()=>{ const i=thumb.get(list[at]); i.scrollIntoView({block:'nearest',behavior:'instant'}); morph(null,()=>{ $('viewer').close(); i.style.viewTransitionName='photo'; })?.finally?.(()=>{ i.style.viewTransitionName=''; }); i.style.viewTransitionName=''; };
  const boxes=PAGE.photos.map(g=>{
    const box=el('div',null,'group'), shots=el('div',null,'shots'); box.append(el('h2',g.name||g.group),shots); let row;
    g.items.forEach((p,k)=>{
      if(k%g.perRow===0){ row=el('div',null,'row'); shots.append(row); }
      const f=el('figure'), b=el('button',null,'shot'), i=el('img');
      f.style.flex=(p.w/p.h)+' 1 0'; b.type='button'; i.width=p.w; i.height=p.h; i.loading='lazy'; i.alt=p.alt; i.src=ROOT+'images/thumbs/'+p.file;
      b.append(i); b.onclick=()=>morph(i,async()=>{ i.style.viewTransitionName=''; show(list.indexOf(p)); $('viewer').showModal(); await $('big').decode().catch(()=>{}); }); thumb.set(p,i); f.append(b,el('figcaption',p.caption)); row.append(f);
      if(k===g.items.length-1 && k%2===0) f.className='wide';
    }); $('photos').append(box); return box; });
  const names=[HI?'सभी चित्र':'All photos',...PAGE.photos.map(g=>g.group.startsWith('Sundews')?(g.name||g.group).split(',')[0]:g.name||g.group)];
  const btns=names.map((t,n)=>{ const b=el('button',t); b.type='button'; b.onclick=()=>{
      btns.forEach((x,k)=>x.setAttribute('aria-pressed',k===n)); boxes.forEach((x,k)=>x.hidden=n>0&&k!==n-1); list=n?PAGE.photos[n-1].items:every; };
    b.setAttribute('aria-pressed',n===0); return b; });
  $('filters').append(...btns);
  $('prev').onclick=()=>show(at-1); $('next').onclick=()=>show(at+1); $('close').onclick=shut; $('viewer').addEventListener('cancel',e=>{ e.preventDefault(); shut(); });
  let sx=null; $('big').addEventListener('touchstart',e=>{ sx=e.touches.length===1?e.touches[0].clientX:null; },{passive:true});
  $('big').addEventListener('touchend',e=>{ if(sx===null||(window.visualViewport&&visualViewport.scale>1.05)) return; const d=e.changedTouches[0].clientX-sx; sx=null; if(Math.abs(d)>50) show(at+(d<0?1:-1)); });
  $('viewer').addEventListener('keydown',e=>{ if(e.key==='ArrowLeft') show(at-1); if(e.key==='ArrowRight') show(at+1); });
}

/* Decorative contour lines: invented terrain, not a real place */
function drawMap(){
  const c=$('map'),W=c.clientWidth,H=c.clientHeight,r=Math.min(devicePixelRatio||1,2),S=8; c.width=W*r; c.height=H*r;
  const g=c.getContext('2d'); g.scale(r,r); g.strokeStyle='#ffd9b0';
  const hills=[[.8,.3,.22,.28,1],[.15,.75,.25,.22,.8],[.35,.12,.2,.2,.55],[1,.95,.25,.22,.7]];
  const h=(x,y)=>{ const u=x/W,v=y/H; let s=.05*Math.sin(u*11+v*5)+.04*Math.sin(v*14-u*7); for(const [a,b,p,q,k] of hills) s+=k*Math.exp(-(((u-a)/p)**2+((v-b)/q)**2)); return s; };
  const nx=Math.ceil(W/S)+1,ny=Math.ceil(H/S)+1,z=[];
  for(let j=0;j<ny;j++){ z[j]=[]; for(let i=0;i<nx;i++) z[j][i]=h(i*S,j*S); }
  for(let n=1;n<22;n++){ const L=n*.06; g.lineWidth=n%5?.8:1.8; g.beginPath();
    for(let j=0;j<ny-1;j++) for(let i=0;i<nx-1;i++){ const a=z[j][i],b=z[j][i+1],d=z[j+1][i+1],e=z[j+1][i],x=i*S,y=j*S,p=[];
      if((a>L)!==(b>L)) p.push([x+S*(L-a)/(b-a),y]); if((b>L)!==(d>L)) p.push([x+S,y+S*(L-b)/(d-b)]);
      if((e>L)!==(d>L)) p.push([x+S*(L-e)/(d-e),y+S]); if((a>L)!==(e>L)) p.push([x,y+S*(L-a)/(e-a)]);
      for(let q=0;q+1<p.length;q+=2){ g.moveTo(...p[q]); g.lineTo(...p[q+1]); } } g.stroke(); }
}
if($('map')){ drawMap(); document.fonts.ready.then(drawMap); let t; addEventListener('resize',()=>{clearTimeout(t);t=setTimeout(drawMap,150)}); }

/* Home slideshow */
if($('sNext')){
  const S=[...document.querySelectorAll('.slide')], box=document.querySelector('.show');
  let n=0, timer=null, playing=!matchMedia('(prefers-reduced-motion:reduce)').matches;
  const go=i=>{ n=(i+S.length)%S.length; S.forEach((s,k)=>{ s.classList.toggle('on',k===n); s.inert=k!==n; }); $('sPos').textContent=nOf(n+1,S.length); };
  const stop=()=>{ clearInterval(timer); timer=null; }, start=()=>{ stop(); if(playing) timer=setInterval(()=>go(n+1),7000); };
  const label=()=>{ $('sPlay').textContent=playing?(HI?'रोकें':'Pause'):(HI?'चलाएँ':'Play'); };
  $('sPrev').onclick=()=>{ go(n-1); start(); }; $('sNext').onclick=()=>{ go(n+1); start(); };
  $('sPlay').onclick=()=>{ playing=!playing; label(); start(); };
  box.addEventListener('pointerenter',e=>{ if(e.pointerType==='mouse') stop(); }); box.addEventListener('pointerleave',start);
  box.addEventListener('focusin',stop); box.addEventListener('focusout',start);
  let x=null; box.addEventListener('touchstart',e=>{ x=e.touches.length===1?e.touches[0].clientX:null; },{passive:true});
  box.addEventListener('touchend',e=>{ if(x===null) return; const d=e.changedTouches[0].clientX-x; x=null; if(Math.abs(d)>50){ go(n+(d<0?1:-1)); start(); } });
  label(); start();
}

/* Language menu: close it on Escape or a click elsewhere, and keep the visitor's place on the page */
{ const m=document.querySelector('.lang');
  document.addEventListener('click',e=>{ if(!m.contains(e.target)) m.open=false; });
  m.addEventListener('keydown',e=>{ if(e.key==='Escape'){ m.open=false; m.querySelector('summary').focus(); } });
  m.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{ a.hash=location.hash; })); }
