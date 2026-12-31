/* The four drawings in "Water for Amarwara" */
document.querySelectorAll('.scene[data-w]').forEach(s=>{
  const t=JSON.parse(s.dataset.t), say=s.querySelector('.play p'), b=[...s.querySelectorAll('.play button')], kind=s.dataset.w;
  if(kind==='rain') b[0].onclick=()=>{ const on=s.classList.toggle('on'); b[0].textContent=t[on?1:0]; say.textContent=t[on?3:2]; b[0].setAttribute('aria-pressed',on); };
  if(kind==='pump'){ let n=0; const h=s.querySelector('.handle');
    b[0].onclick=()=>{ n=n===5?0:n+1; s.classList.toggle('silt',n===4); s.classList.toggle('clear',n===5); say.textContent=t[2][n]; b[0].textContent=t[n===5?1:0];
      if(n&&!matchMedia('(prefers-reduced-motion:reduce)').matches) h.animate([{rotate:'0deg'},{rotate:'-34deg'},{rotate:'0deg'}],{duration:650,easing:'ease-in-out'}); }; }
  if(kind==='ask'){ const m=s.querySelectorAll('.mk'); b.forEach((x,k)=>x.onclick=()=>{ m[k].classList.add('on'); x.setAttribute('aria-pressed',true); const all=[...m].every(q=>q.classList.contains('on')); s.classList.toggle('on',all); say.textContent=t[all?1:0]; }); }
  if(kind==='year'){ const r=s.querySelector('input'), lv=[.35,.7,1,.97,.9,.82,.73,.63,.53,.43,.33,.28];
    const set=()=>{ const n=+r.value; s.style.setProperty('--lvl',(1-lv[n])*100+'%'); s.classList.toggle('dry',n>2&&n<11); s.classList.toggle('hot',n>7&&n<11); say.replaceChildren(Object.assign(document.createElement('b'),{textContent:t[0][n]}),' '+t[1][n]); r.setAttribute('aria-valuetext',t[0][n]); };
    r.oninput=set; set(); }
});
