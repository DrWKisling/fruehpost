// Lädt Logo und Symbole und verbindet die Symbole (Wissenschaft & Fakten, Quellen) mit der App.
fetch('sprite.svg').then(r=>r.text()).then(t=>{const d=document.createElement('div');d.style.display='none';d.innerHTML=t;document.body.prepend(d)}).catch(()=>{});
document.addEventListener('click',e=>{
  const a=e.target.closest('a[href*="#forschung"],a[href$="#ausgaben"],a[href$="#quellen"]');
  if(!a)return;
  const ziel=a.getAttribute('href').split('#')[1];
  if(window.parent&&window.parent!==window){e.preventDefault();window.parent.postMessage({fruehpost:ziel},'*')}
});
