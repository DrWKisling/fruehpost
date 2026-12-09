// Lädt Logo und Symbole einmal und stellt sie der Seite zur Verfügung.
fetch('sprite.svg').then(r=>r.text()).then(t=>{const d=document.createElement('div');d.style.display='none';d.innerHTML=t;document.body.prepend(d)}).catch(()=>{});
