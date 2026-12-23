import re,json,shutil,subprocess as sp
R='/home/user/fruehpost/'
V={
'a':dict(imp="EB+Garamond:wght@400..600&family=IBM+Plex+Sans:wght@400;500",titel='"EB Garamond"',tw=400,ts='31px',text='"EB Garamond"',w=400,fs='17.5px',lh='25px',vs='20px',vl='28px',fett=500,ui='"IBM Plex Sans"'),
'b':dict(imp="Newsreader:opsz,wght@6..72,300..500&family=Instrument+Sans:wght@400;500",titel='Newsreader',tw=300,ts='29px',text='Newsreader',w=300,fs='16.5px',lh='25px',vs='19px',vl='28px',fett=500,ui='"Instrument Sans"'),
'c':dict(imp="Hanken+Grotesk:wght@300..500",titel='"Cormorant Garamond"',tw=500,ts='32px',text='"Hanken Grotesk"',w=300,fs='15.5px',lh='24px',vs='17.5px',vl='27px',fett=500,ui='"Hanken Grotesk"')}
PF="M4 24.6C16 23.400 28 24.400 42.500 23.800M31.500 13.500C35 18 38.500 21.500 43 23.800C38.500 26.500 35 30 32 34.800"
def schrift(v):
    c=V[v]
    return f'''/* Schriften, Farben und Größen für Ausgabe und App. Nur hier ändern, dann bleibt alles ein Blatt.
   Marke: Name im Kopf · Titel: Rubriken und Überschriften · Text: alles zum Lesen · UI: Beschriftungen, Quellen, Bedienung.
   Rot steht für Zeitung und Nachrichten, Grün für Wissenschaft und Belege. */
@import url("https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family={c['imp']}&display=swap");
:root{{--marke:"Cormorant Garamond",Georgia,serif;--titel:{c['titel']},Georgia,serif;--titel-w:{c['tw']};--rubrik:{c['ts']};--text:{c['text']},Georgia,serif;--text-w:{c['w']};--fett:{c['fett']};--fs:{c['fs']};--lh:{c['lh']};--vor:{c['vs']};--vor-lh:{c['vl']};--ui:{c['ui']},system-ui,sans-serif;
--ink:#2a2726;--leise:#625b58;--rot:#8a1c2c;--rot2:#c9a9ad;--gruen:#2f5349;--gruen2:#a9bab3;--rand:max(6vw,20px)}}
'''
PUR='''
/* Ruhige Gestaltung ab Nr. 13 (body.pur). Schriften und Größen kommen aus schrift.css und gelten auch für die App.
   Alles beginnt links. Meldung zu Meldung 24, Rubrik zu Rubrik 46. */
.pur{font:var(--text-w) var(--fs)/var(--lh) var(--text)}
.pur b,.pur strong{font-weight:var(--fett)}
.pur p{margin:0 0 12px}
.pur .wrap{max-width:600px;padding:0 var(--rand)}
.pur .mast{padding:clamp(22px,6vw,40px) 0 0}
.pur .mast .logo{width:44px;height:46px;margin-bottom:6px}
.pur .mast h1{font-size:clamp(38px,10.5vw,54px)}
.pur .mast .tag{margin:6px 0 12px}
.pur .mast .dateline{align-items:center;padding:0;border-bottom:1px solid var(--ink);text-transform:none;font:13px/20px var(--ui);white-space:nowrap}
.pur .mast .dateline span{padding:9px 0}
.pur .mast .dateline a{display:flex;align-items:center;min-height:44px;margin:-3px 0;color:var(--rot)}
.pur .sec{margin:46px 0 0;padding:0}
.pur .mast+.sec{margin-top:34px}
.pur h2,.pur .greet b{display:flex;align-items:center;gap:14px;margin:0 0 12px;font:var(--titel-w) var(--rubrik)/36px var(--titel);color:var(--rot);white-space:nowrap}
.pur h2::after,.pur .greet b::after{content:"";flex:1;height:1px;margin-top:4px;background:linear-gradient(90deg,var(--rot2),transparent)}
.pur h3{margin:0 0 4px;font:var(--fett) 21px/27px var(--titel)}
.pur ul.items li,.pur .sec p,.pur .cal td{text-wrap:pretty}
.pur ul.items li{padding:0 0 24px;border:0}
.pur ul.items li:last-child{padding-bottom:0}
.pur ul.items li::before{display:none}
.pur ul.items+p,.pur h3~p+p{margin-top:24px}
.pur .sec p:last-child{margin-bottom:0}
/* Quelle am Ende der Meldung */
.pur .more{padding:0;font:12.5px/18px var(--ui);color:var(--leise);white-space:nowrap}
.pur .more:hover,.pur .more:focus-visible{color:var(--rot)}
.pur .cal,.pur .cal tbody,.pur .cal tr,.pur .cal td{display:block;width:auto;padding:0;border:0}
.pur .cal tr{padding:0 0 24px}
.pur .cal tr:last-child{padding:0}
.pur .cal td:first-child{margin:0 0 1px;font:12.5px/18px var(--ui);color:var(--leise)}
.pur .fact{padding:0}
/* Schluss: ein Fundstück von vor 100 Jahren und die Tasse */
.pur .greet{margin:46px 0 0;font-size:inherit}
.pur .greet .src{font:12.5px/18px var(--ui);color:var(--leise)}
.pur .foot{margin-top:46px;padding:22px 0 48px;border-top:3px double var(--ink);text-align:center}
.pur .foot .rule{display:none}
.pur .foot .logo{display:block;width:30px;height:32px;margin:0 auto 8px;color:var(--ink)}
.pur .foot .tw{text-wrap:balance;margin:0 0 2px;font:12.5px/20px var(--ui);color:var(--leise)}
/* Forschungszeile: Brücke zu Wissenschaft & Fakten */
.pur .fc{position:relative;display:grid;grid-template-columns:22px 1fr 18px;column-gap:8px;align-items:center;min-height:44px;margin:10px 0 0;padding:1px 0 2px 12px;row-gap:2px;border-left:1.500px solid var(--gruen);color:var(--ink)}
.pur .fc::before{grid-area:1/1;width:22px;height:22px;color:var(--gruen)}
.pur .fc::after{content:"";grid-area:1/3/3/4;width:17px;height:17px;background:var(--gruen);-webkit-mask:var(--pfeil) center/contain no-repeat;mask:var(--pfeil) center/contain no-repeat}
.pur .fc b{grid-area:1/2;font:500 12.5px/22px var(--ui);color:var(--gruen)}
.pur .fc span{grid-area:2/1/auto/3;font-size:calc(var(--fs) - 1.500px);line-height:21px;color:var(--leise)}
.pur h2,.pur h3,.pur .greet,.pur .greet b,.pur .mast .dateline{font-variant-numeric:lining-nums}
@media(max-width:350px){.pur h2,.pur .greet b{font-size:27px}.pur .mast .dateline{font-size:12px;gap:6px}}
'''
mediennamen={}
for q in json.load(open(R+'data/quellen.json')):mediennamen.setdefault(q['u'],q['med'])
kurz={'Nau.ch (Keystone-SDA)':'Nau.ch','ORF (OTS)':'ORF','Boston Globe (AP)':'Boston Globe','The New Arab (AFP)':'The New Arab','Tagesspiegel (dpa)':'Tagesspiegel','Oesterreichische Nationalbank':'Nationalbank','5 Minuten':'5min.at','ORF Wien':'wien.ORF.at','Konzerthaus':'Konzerthaus'}
def ausgabe(s):
    def med(m):
        n=mediennamen.get(m.group(2));n=kurz.get(n,n)
        if not n:print('kein Medium',m.group(2));return m.group(0)
        return m.group(1)+n+'&nbsp;<i class="pf"></i></a>'
    s=re.sub(r'(<a class="more" href="([^"]+)"[^>]*>)<i class="pf"></i></a>',med,s)
    s=re.sub(r'\n  <nav class="links".*?</nav>','',s)
    s=re.sub(r'(<div class="dateline">.*?)<span>Wien</span>',r'\1<a href="../#ausgaben" target="_top">Frühere Ausgaben</a>',s)
    g=re.search(r'\n<p class="greet">.*?</p>\n',s,re.S).group(0);s=s.replace(g,'')
    s=s.replace('\n<footer class="foot">',g+'\n<footer class="foot">\n  <svg class="logo" aria-hidden="true"><use href="#mark"/></svg>')
    s=re.sub(r'<link rel="preconnect".*?\n<link rel="stylesheet" href="https://fonts[^\n]*\n','<link rel="stylesheet" href="schrift.css">\n',s)
    return s
def app(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
    s=re.sub(r'<link rel="stylesheet" href="https://fonts[^\n]*','<link rel="stylesheet" href="ausgaben/schrift.css">',s)
    s=re.sub(r'"Source Serif 4"(,Georgia)?,serif','var(--ui)',s);s=re.sub(r'"Cormorant Garamond"(,Georgia)?,serif','var(--titel)',s)
    i=s.index('/* VOICE');j=s.index('*{box-sizing')
    s=s[:i]+'''/* Eine kleine Wiener Zeitung: Ausgabe, Wissenschaft & Fakten, Quellen. Schriften, Farben und Größen kommen aus ausgaben/schrift.css.
   Jede Seite hat denselben Kopf mit Tasse, Name, Nummer und Datum. Darunter beginnt alles links. */
:root{color-scheme:light;--bg:#f4f3f0;--rule:#e4e0db;--cu:var(--rot);--rust:var(--rot);--card:#f4f3f0}
'''+s[j:]
    r('font:17px/1.55 var(--ui);overflow:hidden','font:var(--text-w) var(--fs)/var(--lh) var(--text);overflow:hidden')
    i=s.index('h1{margin:0;text-align:center');j=s.index('a{color:var(--ink)')
    s=s[:i]+'''b{font-weight:var(--fett)}
.kopf{text-align:center}
.kopf .marke{display:flex;align-items:center;justify-content:center;gap:9px;margin:0 0 12px;font:500 27px/32px var(--marke);letter-spacing:.01em}
.kopf svg{width:30px;height:32px;color:var(--ink)}
.kopf .dl{display:flex;justify-content:space-between;align-items:center;gap:10px;border-top:3px double var(--ink);border-bottom:1px solid var(--ink);font:13px/20px var(--ui);white-space:nowrap}
.kopf .dl button{min-height:44px;margin:-3px 0;padding:0;color:var(--cu)}
h1{margin:34px 0 0;font:var(--titel-w) 36px/42px var(--titel);color:var(--ink)}
.lead2{margin:2px 0 6px;color:var(--leise)}
h2{display:flex;align-items:center;gap:14px;margin:46px 0 12px;font:var(--titel-w) var(--rubrik)/36px var(--titel);color:var(--cu);white-space:nowrap}
h2::after{content:"";flex:1;height:1px;margin-top:4px;background:linear-gradient(90deg,var(--rot2),transparent)}
'''+s[j:]
    # Reiterleiste: weicher Übergang statt harter Kante, gewählt = rot
    r('border-top:1px solid var(--rule);background:var(--bg)}','background:var(--bg)}\nnav::before{content:"";position:absolute;left:0;right:0;bottom:100%;height:22px;pointer-events:none;background:linear-gradient(transparent,var(--bg))}')
    r('nav button[aria-selected=true]{color:var(--cu);text-decoration:underline;text-underline-offset:5px}','nav button[aria-selected=true]{color:var(--cu);font-weight:500}')
    r('font:15px var(--ui);color:var(--ink);min-height:44px','font:14px var(--ui);color:var(--leise);min-height:44px')
    # Kopfleiste erst beim Scrollen
    r('#reader:not([hidden]){height:100%;display:flex;flex-direction:column}','#reader:not([hidden]){position:relative;height:100%;display:flex;flex-direction:column}')
    r('border-bottom:1px solid var(--rule);min-height:52px}','border-bottom:1px solid var(--rule);min-height:52px;position:absolute;z-index:2;top:0;left:0;right:0;background:var(--bg);opacity:0;visibility:hidden;transform:translateY(-8px);transition:opacity .2s,transform .2s,visibility .2s}\n.bar.an{opacity:1;visibility:visible;transform:none}')
    r('.bar .home span{font:600 19px/1 var(--titel)}','.bar .home span{font:600 19px/1 var(--marke)}')
    r('font:600 21px/26px var(--titel)','font:var(--fett) 21px/26px var(--titel)');r('.row{display:block;width:100%;padding:0;margin:0 0 24px;text-align:left;font-size:15px;line-height:23px}','.row{display:block;width:100%;padding:0;margin:0 0 24px;text-align:left}')
    r('.seg{display:flex;justify-content:space-between;gap:0 24px;flex-wrap:wrap;border-top:3px double var(--ink)}','.seg{display:flex;gap:0 24px;flex-wrap:wrap}\n.seg:not(:has(>:not([hidden]))){display:none}')
    r('.seg button[aria-pressed=true]{color:var(--cu);text-decoration:underline;text-underline-offset:5px}','.seg button{color:var(--leise)}\n.seg button[aria-pressed=true],.seg button:not([aria-pressed]){color:var(--cu);font-weight:500}\n#v-forschung .seg button[aria-pressed=true]{color:var(--gruen)}')
    r('.kat button::before{width:28px;height:28px;color:var(--cu)}','.kat button::before{width:28px;height:28px;color:var(--gruen)}')
    r('.kat button[aria-pressed=true]{color:var(--cu);text-decoration:underline;text-underline-offset:5px}','.kat button[aria-pressed=true]{color:var(--gruen);font-weight:500}')
    # Forschung
    i=s.index('.graf{margin:30px');j=s.index('</style>',i);g=s[i:j];g=g[:g.index('/* Eine Kante')]
    g=g.replace('var(--cu)','var(--gruen)').replace('font:600 20px/24px','font:var(--fett) 19px/25px').replace('font:14px/20px var(--ui);color:var(--leise)','font:13px/19px var(--ui);color:var(--leise)').replace('.graf .qu{font-size:14px;line-height:20px','.graf .qu{font:12.5px/19px var(--ui)').replace('margin:0 0 14px;font-size:14px;line-height:20px}','margin:0 0 12px;font:13px/20px var(--ui)}').replace('.graf .hb i{display:inline-block;height:10px','.graf .hb i{display:inline-block;height:9px').replace('font-size:14px;margin-bottom:12px','font:13px/20px var(--ui);margin-bottom:12px').replace('margin:0;font-size:14px;line-height:44px','margin:0;font:13px/44px var(--ui)')
    s=s[:i]+g+'''.graf b{font-weight:500}
.graf .hb small{margin-left:8px;font-size:12.5px;color:var(--leise)}
.graf a,.chk a,.src a{text-decoration:underline;text-decoration-color:var(--gruen2);text-decoration-thickness:1px;text-underline-offset:3px}
.chk{position:relative;padding:46px 0 0;font-variant-numeric:lining-nums}
.chk:focus{outline:none}
.chk p{margin:0 0 14px;text-wrap:pretty}
.chk .lab{gap:10px;margin:0 0 14px;color:var(--gruen)}
.chk .lab::before{width:32px;height:32px;margin:0}
.chk .lab::after{margin:4px 0 0 4px;background:linear-gradient(90deg,var(--gruen2),transparent)}
.chk .eb{margin:34px 0 6px;font:var(--titel-w) 21px/28px var(--titel);color:var(--gruen)}
/* Die Meldung: nur der Auslöser, darum gedämpft neben einer feinen Linie */
.chk .aus{padding:0 0 0 14px;border-left:1px solid var(--rot2);color:var(--leise)}
.chk .aus .eb{margin:0 0 2px;font:500 12.5px/18px var(--ui);color:var(--rot)}
.chk .aus p{margin:0}
.chk .aus a{white-space:nowrap;text-decoration:none;font:12.5px/18px var(--ui);color:var(--leise)}
.chk .q{margin:0 0 8px;font:var(--titel-w) 27px/32px var(--titel);text-wrap:balance}
.chk .kz{margin-bottom:16px;font-size:var(--vor);line-height:var(--vor-lh)}
.chk .urt{color:var(--gruen)}
/* Erkennungszeichen jedes Beitrags: was die Forschung nicht weiß */
.chk .nicht{margin:26px 0 0;padding:2px 0 2px 14px;border-left:4px double var(--gruen)}
.chk .nicht b{display:block;margin-bottom:3px;font:500 12px/18px var(--ui);letter-spacing:.07em;text-transform:uppercase;color:var(--gruen)}
.chk .nicht p{margin:0}
/* Belege: Art der Quelle und Jahr, Titel, Autoren, Kernaussage */
.chk .lit{margin:0 0 22px}
.chk .lit>*{display:block;margin:0}
.chk .lit .art,.chk .lit .wer{font:12.5px/19px var(--ui);color:var(--leise)}
.chk .lit .art{color:var(--gruen);font-weight:500}
.chk .lit .wer{margin:3px 0 8px}
.chk .lit a{display:inline}
.chk summary{display:inline-flex;align-items:center;min-height:44px;cursor:pointer;list-style:none;font:13px var(--ui);color:var(--gruen)}
.chk summary::-webkit-details-marker{display:none}
.chk summary::after{content:"+";margin-left:6px;font-size:16px}
.chk details[open]>summary::after{content:"–"}
.chk .akt{display:flex;gap:24px;margin:0}
.chk .akt button{font:13px var(--ui);color:var(--cu);padding:0;min-height:44px}
h1,h2,.chk .q,.chk .eb,.graf h4,.graf h3{font-variant-numeric:lining-nums}
@media(max-width:350px){h1{font-size:31px;line-height:36px}h2{font-size:27px}.kopf .dl{font-size:12px;gap:6px}}
'''+s[j:]
    r('.src{margin:0 0 24px;font-size:15px;line-height:23px}','.src{margin:0 0 24px}');r('.src p+p{font-weight:500}','.src p+p{font-weight:var(--fett)}');r('margin-top:2px;font-weight:400;color:var(--leise)','margin-top:2px;font-weight:var(--text-w);color:var(--leise)')
    r('.src a{text-decoration-color:var(--rot2);text-decoration-thickness:1px}\n','');r('font:500 26px/30px var(--titel)','font:var(--titel-w) 26px/30px var(--titel)')
    kopf='<header class="kopf"><p class="marke"><svg aria-hidden="true"><use href="#mark"/></svg>Wiener Frühpost</p><div class="dl"><span class="kNr"></span><span class="kTag"></span><button type="button" class="zurueck">Frühere Ausgaben</button></div></header>\n    <h1>'
    s=re.sub(r'\n    <h1>(?=Alle Ausgaben|Wissenschaft|Quellen)','\n    '+kopf,s);assert s.count('class="kopf"')==3
    i=s.index("const card=p=>");j=s.index("let heftNr=null;")
    s=s[:i]+"""const card=p=>'<article class="chk"'+(p.id?' id="fc-'+esc(p.id)+'" tabindex="-1"':'')+'><h2 class="lab fz '+(KAT[p.kat]?p.kat:'')+'">'+(KAT[p.kat]||esc(NAME))+'</h2>'
  +(p.meldung?'<div class="aus"><h3 class="eb">Die Meldung'+nr(p)+'</h3><p>'+esc(p.meldung.t)+' <a href="'+esc(p.meldung.u)+'" target="_blank" rel="noopener">'+esc(p.meldung.med)+'&nbsp;<i class="pf"></i></a></p></div>':'')
  +'<h3 class="eb">Was die Forschung sagt'+(p.meldung?'':nr(p))+'</h3><p class="q">'+esc(p.behauptung||p.frage||p.thema)+'</p>'
  +(p.kurz||p.urteil?'<p class="kz">'+(p.urteil?'<b class="urt">'+esc(p.urteil)+'.</b> ':'')+esc(p.kurz||'')+'</p>':'')+grafik(p.daten)
  +'<p>'+esc(p.befund||p.w||'')+'</p>'+(p.bezug?'<p>'+esc(p.bezug)+'</p>':'')
  +(p.grenzen?'<div class="nicht"><b>Was wir nicht wissen</b><p>'+esc(p.grenzen)+'</p></div>':'')
  +'<h3 class="eb">'+((p.lit||[]).length>1?'Die Studien':'Die Studie')+'</h3>'+(p.lit||[{a:p.a,j:p.j,t:p.t,z:p.z,u:p.u}]).map(l=>'<div class="lit"><p class="art">'+(l.typ?esc(l.typ)+' · ':'')+esc(l.j)+'</p><p><a href="'+esc(l.u)+'" target="_blank" rel="noopener">'+esc(l.t)+'</a></p><p class="wer">'+esc(l.a)+'. '+esc(l.z)+'</p>'+(l.kern?'<p>'+esc(l.kern)+'</p>':'')+'</div>').join('')
  +(p.id?'<p class="akt"><button type="button" data-heft="'+esc(p.nr)+'">Zur Ausgabe Nr. '+esc(p.nr)+'</button><button type="button" data-teil="'+esc(p.id)+'">Teilen</button></p>':'')+'</article>';
"""+s[j:]
    r("const eh=d.einheit||'',mit=v=>zahl(v)+(eh?' '+eh:'')","const eh=d.einheit||'',mit=v=>zahl(v)+(eh&&!(d.typ==='balken'&&(d.unter||'').includes(eh))?' '+eh:'')")
    r("const breit=14+7.4*Math.max(...P.map(p=>mit(p.v).length));","const breit=14+7.4*Math.max(...P.map(p=>mit(p.v).length+(p.n?p.n.length+1:0)));")
    r("<b>'+esc(mit(p.v))+'</b></div>'","<b>'+esc(mit(p.v))+'</b>'+(p.n?'<small>'+esc(p.n)+'</small>':'')+'</div>'")
    r("const drawIssues=()=>{","""const kopf=()=>{const i=[...ISS].sort((a,b)=>b.d.localeCompare(a.d))[0];if(!i)return;const [y,m,t]=i.d.split('-').map(Number);
  const tag=['Sonntag','Montag','Dienstag','Mittwoch','Donnerstag','Freitag','Samstag'][new Date(y,m-1,t).getDay()]+', '+t+'. '+M[m-1]+' '+y;
  document.querySelectorAll('.kNr').forEach(e=>e.textContent='Nr. '+i.nr);document.querySelectorAll('.kTag').forEach(e=>e.textContent=tag)};
fetch('ausgaben/sprite.svg').then(r=>r.text()).then(t=>{const d=document.createElement('div');d.style.display='none';d.innerHTML=t;document.body.prepend(d)}).catch(()=>{});
document.querySelectorAll('.zurueck').forEach(b=>b.addEventListener('click',()=>goTo('ausgaben')));
// Die Kopfleiste erscheint erst, wenn der Zeitungskopf aus dem Bild ist.
$('frame').addEventListener('load',()=>{try{const w=$('frame').contentWindow,f=()=>$('reader').querySelector('.bar').classList.toggle('an',w.scrollY>190);w.addEventListener('scroll',f,{passive:true});f()}catch(e){$('reader').querySelector('.bar').classList.add('an')}});
const drawIssues=()=>{kopf();""")
    return s
def daten(d):
    for p in d:
        if p.get('id')=='14-chips':
            assert 'Ihr Börsenwert sank um rund 130 Milliarden Dollar, auch' in p['befund']
            p['befund']=p['befund'].replace('Ihr Börsenwert sank um rund 130 Milliarden Dollar, auch Gewinne und Beschäftigung gingen zurück.','Auch ihre Gewinne, ihre Beschäftigung und die Kredite der Banken an sie gingen zurück.')
            l=p['lit'][0];l['typ']='Arbeitspapier';l['kern']='Betroffene Lieferanten beendeten Geschäfte mit chinesischen Kunden und fanden kaum Ersatz.'
        if p.get('id')=='14-starship':
            p['kurz']='Ein Kilo in die erdnahe Umlaufbahn kostete mit dem Space Shuttle rund 23-mal so viel wie mit der Falcon\u00a09.'
            p['daten']['punkte'][0]['n']='23-mal Falcon\u00a09';p['daten']['punkte'][3]['n']='halb so viel'
            p['daten']['hinweis']='In Dollar von 2018. Für Falcon 9 und Falcon Heavy sind es beworbene Listenpreise, keine tatsächlichen Kosten.'
            a=p['befund'];i=a.index('Das Space Shuttle brauchte');j=a.index('vor allem auf das kommerzielle')
            p['befund']=a[:i]+'Seine Zahlen zeigen, von welchem Preis Starship ausgeht: In Dollar von 2018 kostete ein Kilo mit dem Space Shuttle rund 61.700 Dollar, mit der Falcon 9 von SpaceX laut Listenpreis 2.700. Den Rückgang führt Jones '+a[j:]
            p['bezug']='Genau hier setzt Starship an: Wer beide Stufen auffängt, kann die ganze Rakete wieder fliegen lassen. Bei der Falcon 9 hielt Jones durch Wiederverwendung eine Halbierung der Kosten für möglich. Was Starship spart, muss sich erst zeigen.'
            l=p['lit'][0];l['typ']='Konferenzbeitrag';l['kern']='Kommerzielle Raketen haben den Transport in die erdnahe Umlaufbahn stark verbilligt, Wiederverwendung bis 2018 noch nicht.'
        if p.get('id')=='14-western':
            p['lit'][0]['typ']='Dissertation';p['lit'][0]['z']='University of Nottingham';p['lit'][1]['typ']='Fachbuch'
    return d
for v in V:
    D=f'/tmp/neu/{v}/'
    open(D+'ausgaben/schrift.css','w').write(schrift(v))
    c=sp.check_output(['git','-C',R,'show','HEAD:ausgaben/fruehpost.css'],text=True);i=c.index('/* Ruhige Gestaltung')
    c=c[:i].rstrip()+'\n'+PUR;open(D+'ausgaben/fruehpost.css','w').write(c)
    z=open(D+'ausgaben/zeichen.css').read();z=re.sub(r'\n:root\{--pfeil.*','',z)
    open(D+'ausgaben/zeichen.css','w').write(z.rstrip()+f'\n:root{{--pfeil:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 48 48%22%3E%3Cpath fill=%22none%22 stroke=%22%23000%22 stroke-width=%223.200%22 stroke-linecap=%22round%22 d=%22{PF}%22/%3E%3C/svg%3E")}}\n')
    for f in ['2026-12-23','2026-12-22']:
        s=sp.check_output(['git','-C',R,'show',f'HEAD:ausgaben/{f}.html'],text=True);open(D+f'ausgaben/{f}.html','w').write(ausgabe(s))
    open(D+'index.html','w').write(app(open('/tmp/neu/basis.html').read()))
    json.dump(daten(json.load(open(R+'data/forschung.json'))),open(D+'data/forschung.json','w'),ensure_ascii=False,indent=1)
