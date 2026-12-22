# Wiener Frühpost – Redaktionsanleitung

Einzige verbindliche Anleitung für jede Ausgabe. Was hier nicht steht, gilt nicht. Bei Zweifel entscheidet die Formatvorgabe (Abschnitt 3).

## 1. Konzept

Die Wiener Frühpost ist ein kurzer, eleganter Morgen-Newsletter „Über Wien & Welt“, herausgegeben von Dr. Wilfried Kisling. Leser sind gebildete Erwachsene in Wien und anderswo.

Jeden Tag gibt es zu viele Informationen und zu viele falsche. Die Frühpost filtert, prüft und macht neugierig. Sie leistet in fünf Minuten dreierlei:
1. **Die Pflicht:** die wichtigsten Nachrichten des Tages und ein Thema des Tages, knapp und verlässlich.
2. **Die Prüfung:** Eine Behauptung aus der Nachrichtenlage wird an der Forschung gemessen, offen in der Ausgabe und mit klarem Urteil.
3. **Die Kür:** ein Fundstück zum Staunen, Wien, Kultur, der Blick ins Ausland, Wissenschaft und etwas fürs Gemüt. Das weckt Interesse an Dingen, nach denen niemand gesucht hätte.

In den Nachrichten informiert sie, sie erzählt nicht. Jede Meldung gibt die Kerninformation und das, was man braucht, um sie zu verstehen. Wer mehr will, tippt auf ↗.

Die Ausgabe liest sich wie aus einem Guss: gleicher Rhythmus, gleiche Länge, gleiche Sorgfalt in jeder Rubrik.

## 2. Aufbau und Reihenfolge

Wiener Name als Haupttitel, sachlicher Untertitel. Maßgeblich für Markup und Reihenfolge sind die Vorlagen `ausgaben/vorlage.html` (Mo–Sa) und `ausgaben/vorlage-sonntag.html`.

| # | Rubrik | Untertitel | Inhalt |
|---|---|---|---|
| 0 | Der kleine Braune | – | Die drei größten Themen in Schlagzeilen, dazu das Fundstück als neugierig machende Frage („Und: …?“) |
| 1 | Für den Kaffeehaustisch | Die Nachrichten | Die drei wichtigsten Meldungen des Tages (Pflichtthemen, siehe Abschnitt 5) |
| 2 | Das große Welttheater | Das Thema des Tages | Das eine Thema mit dem meisten Gewicht, mit Hintergrund und Einordnung |
| 3 | Geh, wirklich? | Der Faktencheck | Eine Behauptung aus den Nachrichten, ein Urteil, der Beleg aus der Forschung (Abschnitt 5) |
| 4 | Was das Geld macht | Wirtschaft | Kennzahlenleiste mit 4 Werten, dann 1 Meldung |
| 5 | Da schau her! | Das Fundstück | Eine Sache zum Staunen, unabhängig von der Nachrichtenlage (Abschnitt 5) |
| 6 | Was in Wien so rennt | Stadt | 2 Meldungen aus der Stadt, eine davon ein Tipp für heute mit Uhrzeit |
| 7 | Für Aug' und Ohr | Kultur | 2 Termine oder Tipps (Konzert, Ausstellung, Kino, Buch, Wissenschaftsabend) |
| 8 | Über'n Tellerrand | Presseschau | Ein Thema, das sonst nicht vorkommt, aus zwei Ländern |
| 9 | Aus dem Hörsaal | Wissenschaft | 1 neue Entdeckung, die man beim Frühstück weitererzählt |
| 10 | Was fürs Gemüt | Zum Durchatmen | Heute vor … Jahren, Tagesrätsel, Wiener Wort. Ausklang. |

**Samstag:** Für Aug' und Ohr bekommt den Untertitel „Fürs Wochenende“ und bringt 3 Tipps für Samstag und Sonntag mit Tag, Uhrzeit, Ort.

**Sonntag** (bis 800 Wörter):
- Für den Kaffeehaustisch · Die Woche: die 4–5 Themen, die die Woche bestimmt haben, je 2 Sätze mit dem Stand von heute.
- Das große Welttheater · Das Thema der Woche: 8–10 Sätze mit Vorgeschichte, Stand, Ausblick. Dazu ein Long Read zum Weiterlesen (Economist, NYT, FT, Zeit, NZZ, Falter o. Ä.).
- Was in Wien so rennt: zusätzlich das Wetter der Woche in einem Satz.
- Über'n Tellerrand: 4 Stimmen statt 2.
- Zusätzlich vor dem Gemüt: **Gustostückerl** · Zwei Räder & Okkasionen (1–2 echte, aktuelle Angebote mit Preis und Händler für Retro- und Café-Racer-Kleidung oder Motorrad-/Vespa-Ausrüstung, etwa Held oder Biltwell; lieber keins als ein beliebiges) und **Für kleine Forscher** · Zum Ausprobieren mit Kindern (ein einfaches Experiment und ein kindgerechter Fakt).

## 3. Formatvorgabe (verbindlich)

Jedes Element hat ein festes Maß. Kein Element weicht davon ab, auch nicht, „weil es so viel zu sagen gibt“. Für mehr gibt es den Link.

| Element | Maß |
|---|---|
| Kleiner Brauner | 3 Zeilen Telegrammstil, je höchstens 6 Wörter, + 1 Zeile „Und: …“. Nur hier ist Telegrammstil erlaubt. |
| Faktencheck | Die Behauptung als kurzer Aussagesatz (h3), darunter das Urteil aus der festen Skala, dann 3–5 kurze Sätze: wer es behauptet, was die Forschung zeigt, was offen bleibt. Mindestens ein Link zur Studie. Höchstens 70 Wörter. |
| Fundstück | Schlagzeile (h3), die neugierig macht, + 4–5 kurze Sätze. Satz 1 ist das Erstaunliche selbst, danach das Wie oder Warum. Höchstens 70 Wörter. |
| Meldung (Kaffeehaustisch, Geld, Wien, Hörsaal) | **2 Sätze, ein dritter nur, wenn sonst der Zusammenhang fehlt.** Satz 1: worum es geht (wer, was, wo), ohne Vorwissen verständlich. Satz 2 beantwortet die Frage, die Satz 1 aufwirft: warum, wie oder was folgt daraus. |
| Thema des Tages | Schlagzeile (h3) + 5–6 kurze Sätze: Anlass, Hintergrund, nächster Schritt. Einordnung: 1–2 Sätze. Eine These nur, wenn sie aus dem Text davor folgt. |
| Kultur | Titel, Ort. Dann **1 Satz, der Freude macht**: warm, charmant, ein schönes Detail. |
| Presseschau | 1–2 Sätze pro Medium, Medium kurz eingeordnet („Infobae, Argentinien“). Zuerst die Sache, dann der Blickwinkel. Darunter „Der Unterschied“ in 1 Satz. Gibt es keinen echten Unterschied, entfällt die Zeile. |
| Gemüt | Geschichte 2 Sätze. Rätsel 2 Sätze, Auflösung 1 Satz. Wiener Wort: Bedeutung in wenigen Worten + Beispielsatz. |
| Länge gesamt | Mo–Sa höchstens 600 Wörter, Sonntag höchstens 800. Wird es länger, ganze Meldungen streichen, nie Sätze pressen. Reihenfolge: dritter Kulturtipp, Wien-Meldung ohne Termin, Wirtschaftsmeldung. Faktencheck und Fundstück werden nie gestrichen. Diese Streichungen gehen vor die Stückzahlen in Abschnitt 2. |

## 4. Sprache

**Ton.** Die Nachrichten (Kaffeehaustisch, Welttheater, Geld, Wien, Hörsaal, Presseschau) und der Faktencheck sind nüchtern, präzise, gehobene Nachrichtensprache wie die Kurzmeldungen von NZZ, FAZ oder Standard. Kultur, Gemüt und Gustostückerl sind warm und machen Freude. Das Fundstück ist lebendig und staunt mit, bleibt aber genau. Der Wiener Charme steckt in den Rubrikentiteln und im Gemüt, nicht in den Meldungen. Keine Anrede außer „Guten Morgen.“

**Sieben Regeln für jeden Satz:**
1. **Kurz.** Höchstens 18 Wörter. Ein Satz, ein Gedanke.
2. **Vollständig.** Kurz heißt nicht abgehackt. Zwei Hauptsätze mit verschiedenem Subjekt werden mit Punkt getrennt, nie mit Komma.
3. **Verständlich ohne Vorwissen.** Wer streitet mit wem, worum? Akteure bei der ersten Nennung mit Land und Amt („US-Handelsminister“). Fehlt der Zusammenhang, kommt er in den Satz („Argentinien beansprucht die Inseln.“). Gekürzt wird Ballast, nie Zusammenhang.
4. **Ohne Füllwörter.** Streichen: also, eigentlich, nun, ja, eben, ganz, im Prinzip, auf diese Weise, laut Medienberichten. Erlaubt und erwünscht sind Konnektoren, die die Logik zeigen: deshalb, aber, jedoch, seither, denn.
5. **Präzise Verben.** kippen, verweigern, verlangen, aufheben statt machen, haben, geben.
6. **Keine Erzählung.** Gilt überall außer im Fundstück. Keine szenischen Einstiege, keine Überleitungen wie „Was das bedeutet, zeigte sich …“, keine Stimmungswörter in Nachrichten.
7. **Nichts erfinden.** Jede Aussage ist durch die verlinkte Quelle gedeckt. Keine Ausschmückung, die die Quelle nicht hergibt.

**Übersetzen heißt neu schreiben.** Fremdsprachige Quellen nie Satz für Satz übertragen. Erst verstehen, dann so schreiben, wie ein deutschsprachiger Redakteur es täte. Prüffrage: Würde die NZZ den Satz so drucken? Typische Fehler:

| Englisches Muster | Gutes Deutsch |
|---|---|
| „ist unabhängig nicht bestätigt“ | „Unabhängig bestätigt ist das nicht.“ |
| „als Siegel auf die Annexion“ (seal on) | „als Symbol der Annexion“ |
| „stellt X voran“, „betont den Schaden“ | „rückt X in den Mittelpunkt“, „betont die Folgen“ |
| „in einem Schritt, der …“ (in a move that) | eigener Satz |
| „inmitten von“ (amid) | „während“, „angesichts“ |
| nachgestelltes Partizip („der Frachter, beladen mit …“) | Relativsatz oder eigener Satz |

**Muster für eine gute Meldung:**
- „Der Verfassungsgerichtshof hat die Messenger-Überwachung aufgehoben. Das Instrument an sich sei zulässig, das Gesetz regle aber seine Kontrolle unzureichend.“
- „Österreich zählt heuer so wenige Asylanträge wie seit 1997 nicht mehr. Bis Ende November waren es 8.933, im Vorjahr knapp 15.700.“
- Kultur: „In dulci jubilo“, Musikverein. „Das Cuore Piano Trio spielt am kürzesten Tag des Jahres, die schönste Art, die Dunkelheit zu überstehen.“

**Weitere Regeln:** Österreichische Monatsnamen (Jänner). Zahlen sparsam, „Prozent“ ausschreiben. Keine Abkürzungen wie „Fr 11.12.“ im Fließtext. Keine Pointe zweimal: Kleiner Brauner, Schlagzeile und Einordnung wiederholen keine Formulierung.

## 5. Themenwahl

**Erst die Nachrichtenlage, dann die Vielfalt.**

1. **Leitmedien sichten.** Vor dem Schreiben die Top-Meldungen von mindestens sechs Leitmedien erfassen: Der Standard (RSS: https://www.derstandard.at/rss), ORF (https://orf.at), Die Presse, Falter, Spiegel, SZ oder FAZ, NZZ, New York Times, Economist, Guardian oder BBC, Le Monde oder El País. Ist eine Seite gesperrt, per WebSearch („[Medium] heute“) oder RSS.
2. **Pflichtthemen.** Was bei drei oder mehr Leitmedien oben steht, ist Pflicht. Das größte wird Thema des Tages, die nächsten drei kommen in den Kaffeehaustisch, die drei größten in den kleinen Braunen. Große Entscheidungen in Wien, Berlin, Brüssel oder bei der EZB gehen vor Randmeldungen aus fernen Ländern.
3. **Dann Vielfalt in der Kür.** Presseschau, Hörsaal und Gemüt öffnen Horizonte: bewusst auch Afrika, Lateinamerika, Asien, auch Kultur, Sport, Gesellschaft, Kurioses.
4. **Kein Thema zweimal pro Ausgabe** (außer im kleinen Braunen und im Faktencheck, der eine Meldung der Ausgabe aufgreifen darf, aber keinen ihrer Sätze wiederholt). Das Thema des Tages steht nicht noch im Kaffeehaustisch, die Presseschau nimmt nie das Thema des Tages.
5. **Krieg und Sicherheit** in höchstens zwei Rubriken.
6. **Blick zurück.** Die letzten drei Ausgaben lesen. Ein Thema kommt nur wieder, wenn es wirklich Neues gibt.
7. **Wirtschaft:** Notenbanken nur am Entscheidungstag. Sonst Unternehmen, Österreich, Arbeitsmarkt, Wohnen, Preise, Handel, Technik.
8. **Wien:** Wetter höchstens als ein Satz. Dazu Grätzl, Öffis, Stadtentwicklung, Gastronomie, Kurioses, nicht nur Rathauspolitik.
9. **Kultur:** Dinge, an denen man sich freut. Lieber ein schönes kleines Konzert als ein beliebiger Großtermin.
10. **Presseschau:** Was ein Medium betont, muss im verlinkten Artikel stehen. Keine Gegensätze erfinden. Nie ein Medium mit seinem Land gleichsetzen (MercoPress sitzt in Montevideo, spricht aber nicht für Uruguay). Alles auf Deutsch.

**Faktencheck („Geh, wirklich?“)**
1. **Behauptung finden.** Vorrang hat eine prüfbare Aussage, die heute in den Nachrichten steht: von Politikern, Konzernen, Verbänden oder als viel geteilte Falschmeldung. Gibt es keine, wird eine verbreitete Annahme zu einem Thema der Ausgabe geprüft.
2. **Prüfbar heißt:** Die Forschung oder amtliche Daten können sie beantworten. Meinungen, Prognosen und Absichten werden nicht geprüft.
3. **Urteil aus dieser Skala, nichts anderes:** Stimmt · Stimmt zum Teil · Umstritten · Stimmt nicht · Nicht belegt. Das Urteil gilt genau der Behauptung in der Schlagzeile und folgt aus den verlinkten Belegen.
4. **Belege:** zwei voneinander unabhängige, vorrangig begutachtete Studien. Bei Falschmeldungen die Primärquelle und ein Faktencheck-Team (APA, AFP, dpa, Correctiv, Mimikama). Reicht die Beleglage nicht, lautet das Urteil „Umstritten“ oder „Nicht belegt“, nie eine Vermutung.
5. **Fair bleiben:** Geprüft wird die Aussage, nicht die Person. Anführungszeichen nur bei wörtlichen Zitaten. Über die Woche verschiedene politische Lager und Themen prüfen. Lässt sich ein Befund nur bedingt übertragen, steht das dabei.

**Fundstück („Da schau her!“)**
1. **Probe:** Würde man es heute jemandem weitererzählen? Wenn nicht, weitersuchen. Mindestens drei Kandidaten vergleichen, den überraschendsten nehmen.
2. **Kein Nachrichtenthema,** kein Jahrestag (der steht im Gemüt), kein allgemein bekannter Partyfakt.
3. **Jeden Tag ein anderes Gebiet:** Montag Natur und Tiere · Dienstag Geschichte · Mittwoch Kunst, Musik und Design · Donnerstag Sprache und Denken · Freitag Technik und Alltag · Samstag ein unbekannter Ort in Wien, den man am Wochenende besuchen kann · Sonntag eine große Frage („Warum träumen wir?“).
4. **Nichts wiederholen:** Vorher alle Einträge im Feld „fund“ in `data/ausgaben.json` lesen.
5. **Belegt wie jede Meldung.** Zu schön, um wahr zu sein? Dann eine zweite Quelle suchen oder weglassen.

## 6. Quellen

- **Mindestens acht verschiedene Medien pro Ausgabe**, höchstens zwei Links pro Medium. Euronews und ähnliche Sammelseiten höchstens einmal.
- Drei Kreise mischen:
  - Österreich: Standard, Presse, ORF, Kurier, Falter, SN, APA, wien.gv.at, MeinBezirk
  - deutschsprachig: NZZ, SZ, FAZ, Zeit, Spiegel, Handelsblatt, SRF
  - international: Economist, NYT, FT, WSJ, Washington Post, Guardian, BBC, Bloomberg, Le Monde, El País, Corriere, Al Jazeera, Nikkei Asia, SCMP, The Hindu, Folha; Agenturen Reuters, AP, AFP
- Bezahlschranken sind in Ordnung, wenn sich der Inhalt aus dem frei lesbaren Teil oder einer zweiten Quelle belegen lässt.
- Jede Zahl und jede Meldung aus einer heute abgerufenen Quelle. Nichts aus dem Gedächtnis.
- Alles in eigenen Worten. Zitate unter 15 Wörtern, höchstens eines pro Quelle.

## 7. Gestaltung (Markup)

- Vorlagen exakt übernehmen, nur Inhalte, Nummer und Datum ändern. Stylesheet, Logo und Skript nur einbinden, nie verändern.
- Rubriken abwechselnd `<section class="sec">` und `<section class="sec band">`, beginnend ohne band.
- Rubrikenkopf: `<div class="kick"><div class="ttl"><span class="sh">Name</span><span class="sb tw">Untertitel</span></div><div class="tools">…</div></div>`.
- In `.tools`: Faktencheck `<a href="../#forschung" target="_top" aria-label="Faktencheck"><svg><use href="#i-check"/></svg></a>` nur bei Rubriken mit Forschungseintrag, immer bei „Geh, wirklich?“. Quellen `<a href="../#quellen" target="_top" aria-label="Quellen"><svg><use href="#i-src"/></svg></a>` bei allen Nachrichtenrubriken.
- Jede Meldung endet mit `<a class="more" href="URL" target="_blank" rel="noopener" aria-label="Zum Artikel">↗</a>`. Bei fremdsprachigen Artikeln: `↗ <span class="lang">EN</span>` (ES, FR …).
- Faktencheck: `<h3>Behauptung.</h3><p class="urteil">Umstritten</p><p>Text</p>`. Studienlinks mit aria-label „Zur Studie“.
- Fundstück: `<h3>Schlagzeile</h3><p>Text</p>`.
- Einordnung: `<p class="why"><span class="lbl">Einordnung</span>Text</p>`, in der Presseschau mit Label „Der Unterschied“.
- Keine eigenen Farben, keine Kursive, keine zusätzlichen Kästen.
- Fuß: „Einen schönen [Wochentag]. Bis morgen um sieben.“ Freitag und Samstag „Bis morgen um acht.“, Sonntag „Bis Montag um sieben.“

## 8. Daten

Neue Einträge an den Anfang der Arrays. JSON mit Python laden und speichern (ensure_ascii=False, indent=1).

- `data/ausgaben.json`: `{"d":"JJJJ-MM-TT","nr":"X","t":"Schlagzeile des Themas des Tages","s":"Stichworte · getrennt","fund":"Fundstück in Stichworten","f":"ausgaben/JJJJ-MM-TT.html"}`
- `data/quellen.json`, je Quelle: `{"d","nr","rub":"Rubrikname","m":"Meldung in Stichworten","med":"Medium","tit":"Titel","u":"URL","typ":"Primär|Agentur|Presse|Sekundär","spr":"de|en|es|fr"}`
- `data/forschung.json`, 3 Einträge pro Ausgabe (sonntags 4–5). Der erste gehört zum Faktencheck, einer immer zum Thema des Tages: `{"d","nr","rub","thema","frage":"Frage, die die Nachricht aufwirft","kurz":"Antwort der Forschung in einem Satz","befund":"3–5 Sätze Forschungsstand","bezug":"1 Satz: was das für die heutige Nachricht heißt","lit":[{"a","j","t","z","u"}]}`
  - Der Eintrag zum Faktencheck hat `"rub":"Geh, wirklich?"` und zusätzlich `"behauptung":"wie in der Ausgabe"` und `"urteil":"wie in der Ausgabe"`. Er liefert die Langfassung mit Methode und Grenzen.
  - 2–3 Arbeiten, möglichst eine aus den letzten fünf Jahren. Widerspruch und Grenzen gehören in den Befund.
  - Wo es passt, eine wirtschafts- oder politikhistorische Arbeit (EHR, JEH, EREH, Explorations).
  - Nur begutachtete Zeitschriften, NBER/CEPR, Notenbanken, OECD, IWF. Jede Arbeit per Suche verifiziert. Lieber zwei echte als drei mit einer erfundenen.

## 9. Ablauf

1. Gibt es für heute schon einen Eintrag in `data/ausgaben.json`? Dann beenden.
2. Nachrichtenlage erfassen (Abschnitt 5), Pflichtthemen festlegen.
3. Die letzten drei Ausgaben lesen.
4. Jede Rubrik aktuell recherchieren. Mit Faktencheck und Fundstück beginnen, sie brauchen die meiste Sorgfalt.
5. Ausgabe nach Vorlage schreiben, Formatvorgabe (Abschnitt 3) Element für Element einhalten.
6. **Erst streichen, dann Lektorat (Pflicht).** Die Ausgabe durch Streichen ganzer Meldungen auf Länge bringen. Danach die Fließtexte an einen Subagenten geben (Agent-Werkzeug, general-purpose) mit dem Auftrag: „Du bist Schlussredakteur der NZZ. Lies jede Meldung zuerst als Ganzes, wie ein Leser ohne Vorwissen. Folgt Satz 2 aus Satz 1? Passt jedes Verb zu seinem Objekt? Folgt jede These aus dem Text davor? Wo nicht, formuliere die ganze Meldung neu. Prüfe danach gegen die Abschnitte 3 und 4 von REDAKTION.md (Text beigefügt). Fakten, Zahlen, Namen nicht verändern. Fehlt ein Zusammenhang, erfinde ihn nicht, sondern melde ‚Lücke: …‘. Gib jede Änderung als Original → Neu zurück.“ Änderungen übernehmen, Lücken aus der Quelle schließen. **Nach dem Lektorat wird nicht mehr gekürzt.** Jede Meldung, die danach noch geändert wird, geht ein zweites Mal an den Lektor.
7. Schlusskontrolle: Jede Meldung 2, höchstens 3 Sätze? Kultur je 1 warmer Satz? Folgt das Urteil im Faktencheck aus den verlinkten Studien? Hält das Fundstück die Weitererzähl-Probe? Kein Thema doppelt? Mindestens 8 Medien? Wortzahl im Rahmen?
8. Daten ergänzen, committen („Frühpost Nr. X“), nach main pushen.
9. Kurze Benachrichtigung: „Die Frühpost ist da: [Titel]“ mit https://drwkisling.github.io/fruehpost/
