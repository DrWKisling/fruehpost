// Lädt Logo und Symbole und verbindet die Symbole (Wissenschaft & Fakten, Quellen) mit der App.
fetch('sprite.svg').then(r=>r.text()).then(t=>{const d=document.createElement('div');d.style.display='none';d.innerHTML=t;document.body.prepend(d)}).catch(()=>{});
document.addEventListener('click',e=>{
  const a=e.target.closest('a[href*="#forschung"],a[href$="#ausgaben"],a[href$="#quellen"]');
  if(!a)return;
  const ziel=a.getAttribute('href').split('#')[1];
  if(window.parent&&window.parent!==window){e.preventDefault();window.parent.postMessage({fruehpost:ziel},'*')}
});
// Eine auf dem Handy offen gebliebene alte App-Fassung kennt huelleAktuell nicht: dann die ganze App einmal neu laden.
try{const p=window.parent;if(p!==window&&p.document.getElementById('frame')&&!p.huelleAktuell&&Date.now()-(+p.sessionStorage.getItem('neuGeladen')||0)>300000){
  p.sessionStorage.setItem('neuGeladen',Date.now());p.location.reload()}}catch(e){}
// „Teilen“ im Kopf jeder Ausgabe: öffnet das Teilen-Menü mit Titel und direktem Link, sonst wird der Link kopiert.
{const z=document.querySelector('.mast .dateline');if(z){
  const b=document.createElement('button');b.type='button';b.className='teilen';b.setAttribute('aria-label','Diese Ausgabe teilen');
  b.innerHTML='<svg viewBox="0 0 16 18" aria-hidden="true"><path d="M8 11.5V1.5M4.8 4.4 8 1.2l3.2 3.2M5 7H2.5v9.5h11V7H11"/></svg><span>Teilen</span>';
  const wort=b.lastChild,[nr,tag]=[...z.children].map(e=>e.textContent.trim()),url=location.origin+location.pathname;
  z.parentElement.append(b);
  b.addEventListener('click',async()=>{
    try{if(navigator.share){await navigator.share({title:'Wiener Frühpost · '+nr,text:'Wiener Frühpost, '+nr+', '+tag,url});return}}catch(e){if(e&&e.name==='AbortError')return}
    try{await navigator.clipboard.writeText(url);b.classList.add('ok');wort.textContent='Kopiert';setTimeout(()=>{b.classList.remove('ok');wort.textContent='Teilen'},2000)}catch(e){prompt('Link zur Ausgabe',url)}});
}}
