/* Story library: search, filters, views and the drawn covers */
{
const HIN=document.documentElement.lang==='hi', L=HIN?'hi':'en', BASE=document.documentElement.dataset.root??(HIN?'../':'');
const ver=(document.querySelector('script[src*="library.js"]').src.match(/v=\w+/)||[''])[0];
const W=HIN?{none:'इससे मेल खाती कोई कहानी नहीं मिली।',clear:'सभी कहानियाँ दिखाएँ',more:'और कहानियाँ दिखाएँ',n:(a,b)=>a===b?`${b} कहानियाँ`:`${b} में से ${a} कहानियाँ`,all:'सभी विषय',copied:'लिंक कॉपी हो गया',dec:d=>`${d} का दशक`,every:'सभी स्थान',any:'सभी वर्ष',noyear:'वर्ष ज्ञात नहीं',fail:'कहानियाँ लोड नहीं हो सकीं। कृपया पृष्ठ दोबारा खोलें।'}
 :{none:'No story matches that.',clear:'Show all stories',more:'Show more stories',n:(a,b)=>a===b?`${b} ${b===1?'story':'stories'}`:`${a} of ${b} stories`,all:'All themes',copied:'Link copied',dec:d=>`${d}s`,every:'All places',any:'All years',noyear:'Year not recorded',fail:'The stories could not load. Please reopen the page.'};
const mk=(t,x,c)=>{ const n=document.createElement(t); if(x!=null) n.textContent=x; if(c) n.className=c; return n; };
let themes={};
/* A cover drawn from the story's own name: the same story always gets the same hills */
function cover(id,theme,big){
  let h=2166136261; for(const c of id) h=Math.imul(h^c.charCodeAt(0),16777619); const r=()=>{ h=Math.imul(h^h>>>15,2246822519); h=Math.imul(h^h>>>13,3266489917); return ((h^=h>>>16)>>>0)/4294967296; };
  const NS='http://www.w3.org/2000/svg', s=document.createElementNS(NS,'svg'), Wd=big?1200:400, H=big?500:300; s.setAttribute('viewBox',`0 0 ${Wd} ${H}`); s.setAttribute('preserveAspectRatio','xMidYMid slice'); s.setAttribute('aria-hidden','true');
  const cx=Wd*(.55+r()*.4), cy=H*(.05+r()*.5), k=[r()*6,r()*6,.12+r()*.16,.06+r()*.1], sq=.6+r()*.35, step=big?30:17;
  for(let i=1;i<(big?22:15);i++){ let d=''; for(let a=0;a<=60;a++){ const t=a/60*Math.PI*2, R=i*step*(1+k[2]*Math.sin(2*t+k[0])+k[3]*Math.sin(3*t+k[1]+i*.12)); d+=(a?'L':'M')+(cx+R*Math.cos(t)).toFixed(1)+' '+(cy+R*sq*Math.sin(t)).toFixed(1); }
    const p=document.createElementNS(NS,'path'); p.setAttribute('d',d+'Z'); p.setAttribute('stroke-width',i%5?1.1:2.4); s.append(p); }
  const c=mk('div',null,'cover'); c.style.setProperty('--c',themes[theme]?.colour||'#1b3023'); c.append(s); return c;
}
function dress(card,s){ const c=cover(s.id,s.th.at(-1)); if(s.ph){ const i=mk('img'); i.src=BASE+'images/thumbs/'+s.ph; i.alt=''; i.loading='lazy'; c.replaceChildren(i); } else c.append(mk('span',s.area,'giant')); if(+s.y) c.append(mk('em',s.y)); card.prepend(c); }
const get=f=>fetch(BASE+f+'?'+ver).then(r=>{ if(!r.ok) throw r; return r.json(); });

(async()=>{
  const box=document.getElementById('storyList');
  try{ themes=await get('stories/themes.json'); }catch(e){ if(!box) return; }
  document.querySelectorAll('.scard[data-id]').forEach(a=>dress(a,{id:a.dataset.id,th:[a.dataset.theme],area:a.dataset.area,y:a.dataset.year,ph:a.dataset.photo}));
  document.querySelectorAll('.shead:not(.pictured)').forEach(h=>h.prepend(cover(h.dataset.id,h.dataset.theme,true)));
  document.querySelectorAll('.copy').forEach(b=>b.onclick=async()=>{ const t=b.textContent; await navigator.clipboard.writeText(location.href.split('#')[0]); b.textContent=W.copied; setTimeout(()=>b.textContent=t,2000); });
  if(!box) return;
  let all; try{ all=(await get('stories/index.json')).map(s=>({id:s.id,y:s.y,th:s.th,ph:s.ph,title:s[L][0],place:s[L][1],area:s[L][2],sum:s[L][3],other:s[HIN?'en':'hi'].join(' ')})); }catch(e){ return; }
  const q=document.getElementById('q'), pl=document.getElementById('fPlace'), de=document.getElementById('fYear'), chips=document.getElementById('fTheme'), count=document.getElementById('count'), views=[...document.querySelectorAll('#views button')];
  const u=new URLSearchParams(location.search), st={theme:u.get('theme')||'',place:u.get('place')||'',dec:u.get('years')||'',q:u.get('q')||'',view:u.get('view')||'cards',n:24};
  let full=null; const norm=s=>s.normalize('NFC').toLocaleLowerCase();
  const loadFull=()=>{ full??=get(`stories/text-${L}.json`).catch(()=>({})); return full; };
  const tally=f=>{ const m=new Map(); all.forEach(s=>[f(s)].flat().forEach(k=>m.set(k,(m.get(k)||0)+1))); return m; };
  const T=tally(s=>s.th); [['',W.all,all.length],...Object.keys(themes).filter(k=>T.has(k)).map(k=>[k,themes[k][L],T.get(k)])].forEach(([k,t,n])=>{ const b=mk('button',t+' '); b.type='button'; b.append(mk('small',n)); b.dataset.k=k; b.onclick=()=>{ st.theme=k; st.n=24; draw(true); }; chips.append(b); });
  const fillSel=(e,first,opts)=>{ e.append(new Option(first,'')); opts.forEach(([v,t])=>e.append(new Option(t,v))); e.closest('label').hidden=opts.length<2; };
  fillSel(pl,W.every,[...tally(s=>s.area)].sort((a,b)=>a[0].localeCompare(b[0],L)).map(([k,n])=>[k,`${k} (${n})`]));
  fillSel(de,W.any,[...tally(s=>s.y?[Math.floor(s.y/10)*10]:[])].sort((a,b)=>a[0]-b[0]).map(([k,n])=>[k,`${W.dec(k)} (${n})`]));
  const card=s=>{ const a=mk('a',null,'scard'); a.href=`stories/${s.id}.html`; a.append(mk('h3',s.title),mk('p',s.place,'pl'),mk('p',s.sum)); dress(a,s); return a; };
  const line=s=>{ const a=mk('a',null,'sline'); a.href=`stories/${s.id}.html`; a.append(mk('b',s.title),mk('span',st.view==='place'?s.y||'':s.place)); return a; };
  async function draw(push){
    const text=st.q?await loadFull():null, words=norm(st.q).split(/\s+/).filter(Boolean);
    const hit=all.filter(s=>(!st.theme||s.th.includes(st.theme))&&(!st.place||s.area===st.place)&&(!st.dec||Math.floor(s.y/10)*10==st.dec)&&(!words.length||(h=>words.every(w=>h.includes(w)))(norm([s.title,s.place,s.area,s.sum,s.y,s.other,text[s.id]||''].join(' ')))));
    [...chips.children].forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===st.theme)); views.forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===st.view)); pl.value=st.place; de.value=st.dec; if(q.value!==st.q) q.value=st.q;
    count.textContent=W.n(hit.length,all.length); box.replaceChildren();
    if(!hit.length){ const b=mk('button',W.clear,'btn'); b.onclick=()=>{ Object.assign(st,{theme:'',place:'',dec:'',q:'',n:24}); draw(true); }; const d=mk('div',null,'none'); d.append(mk('p',W.none),b); box.append(d); }
    else if(st.view==='cards'){ const g=mk('div',null,'sgrid'); g.append(...hit.slice(0,st.n).map(card)); box.append(g);
      if(hit.length>st.n){ const b=mk('button',W.more,'btn'); b.onclick=async()=>{ const k=st.n; st.n+=24; await draw(); box.querySelectorAll('.scard')[k]?.focus({preventScroll:true}); }; const d=mk('div',null,'more'); d.append(b); box.append(d); } }
    else { const m=new Map(); hit.forEach(s=>{ const k=st.view==='place'?s.area:s.y||9999; m.has(k)?m.get(k).push(s):m.set(k,[s]); }); const ks=[...m.keys()].sort((a,b)=>st.view==='place'?a.localeCompare(b,L):a-b);
      ks.forEach(k=>{ const g=mk('section',null,'sgroup'), d=mk('div',null,'slines'); d.append(...m.get(k).map(line)); g.append(mk('h3',k===9999?W.noyear:k,'giant'),d); box.append(g); }); }
    if(push){ const p=new URLSearchParams(); if(st.theme)p.set('theme',st.theme); if(st.place)p.set('place',st.place); if(st.dec)p.set('years',st.dec); if(st.q)p.set('q',st.q); if(st.view!=='cards')p.set('view',st.view); history.replaceState(null,'',(p.size?'?'+p:location.pathname)+'#library'); }
  }
  let t; q.oninput=()=>{ clearTimeout(t); t=setTimeout(()=>{ st.q=q.value.trim(); st.n=24; draw(true); },180); }; q.onfocus=loadFull;
  pl.onchange=()=>{ st.place=pl.value; st.n=24; draw(true); }; de.onchange=()=>{ st.dec=de.value; st.n=24; draw(true); }; views.forEach(b=>b.onclick=()=>{ st.view=b.dataset.v; draw(true); });
  document.getElementById('tools').hidden=false; draw();
})();
}
