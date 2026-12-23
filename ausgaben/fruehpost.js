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
