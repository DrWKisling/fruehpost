# Wiener Frühpost – Redaktionsanleitung

Einzige verbindliche Anleitung für jede Ausgabe. Was hier nicht steht, gilt nicht. Bei Zweifel entscheidet die Formatvorgabe (Abschnitt 3).

## 1. Konzept

Die Wiener Frühpost ist ein kurzer, eleganter Morgen-Newsletter „Über Wien & Welt“, herausgegeben von Dr. Wilfried Kisling. Leser sind gebildete Erwachsene in Wien und anderswo.

Jeden Tag gibt es zu viele Informationen und zu viele falsche. Die Frühpost filtert, prüft und macht neugierig. Sie leistet in zwei Minuten dreierlei:
1. **Filtern:** nur das Wichtigste, zuerst aus der Welt, dann aus Wien. Wenige Rubriken, kurze Texte. Was fehlt, fehlt mit Absicht.
2. **Prüfen:** Eine Behauptung aus den Nachrichten wird direkt an der Meldung an der Forschung gemessen, mit klarem Urteil. Das ist das Markenzeichen.
3. **Neugierig machen:** Kultur, die Lust aufs Hingehen macht, und zum Schluss etwas Kurioses, nach dem niemand gesucht hätte.

In den Nachrichten informiert sie, sie erzählt nicht. Jede Meldung gibt die Kerninformation und das, was man braucht, um sie zu verstehen. Wer mehr will, tippt auf ↗.

Die Ausgabe liest sich wie aus einem Guss: gleicher Rhythmus, gleiche Länge, gleiche Sorgfalt in jeder Rubrik.

## 2. Aufbau und Reihenfolge

Wiener Name als Haupttitel, sachlicher Untertitel. Maßgeblich für Markup und Reihenfolge sind die Vorlagen `ausgaben/vorlage.html` (Mo–Sa) und `ausgaben/vorlage-sonntag.html`.

| # | Rubrik | Untertitel | Inhalt |
|---|---|---|---|
| 0 | Begrüßung | – | „Guten Morgen.“ und ein Satz, der auf das Fundstück neugierig macht, ohne es zu verraten |
| 1 | Das große Welttheater | Die Welt | Die 4, an starken Tagen 5 wichtigsten Meldungen aus Welt, Europa und Österreich, die wichtigste zuerst. Unter einer davon der Faktencheck „Geh, wirklich?“ |
| 2 | Was in Wien so rennt | Die Stadt | 2 Meldungen, eine davon ein Tipp für heute mit Uhrzeit |
| 3 | Was das Geld macht | Wirtschaft | Die wichtigste Meldung, eine zweite nur bei großem Gewicht. Keine Kennzahlenleiste, keine Börsenkurse |
| 4 | Für Aug' und Ohr | Kultur | 2 Tipps (Konzert, Kino, Theater, Ausstellung, Buch), nicht zweimal dieselbe Gattung |
| 5 | Da schau her! | Kurioses zum Schluss | Das Fundstück, danach das Wiener Wort als Ausklang |

Weitere Rubriken gibt es nicht.

**Samstag:** Für Aug' und Ohr bekommt den Untertitel „Fürs Wochenende“ und bringt 3 Tipps mit Tag, Uhrzeit, Ort.

**Aufbau sonntags:** dieselben fünf Rubriken, mit diesen Abweichungen:
- Das große Welttheater · Die Woche: die 4–5 Themen, die die Woche bestimmt haben, mit dem Stand von heute. Darunter ein Long Read („Zum Weiterlesen“) in einem Satz.
- Was in Wien so rennt: ein Tipp für heute und das Wetter der Woche in einem Satz.
- Vor „Da schau her!“ zusätzlich **Gustostückerl** · Zwei Räder & Okkasionen (1 echtes, aktuelles Angebot mit Preis und Händler für Retro- und Café-Racer-Kleidung oder Motorrad-/Vespa-Ausrüstung, etwa Held oder Biltwell; lieber keins als ein beliebiges) und **Für kleine Forscher** · Zum Ausprobieren mit Kindern (ein einfaches Experiment und ein kindgerechter Fakt).

## 3. Formatvorgabe (verbindlich)

Jedes Element hat ein festes Maß. Kein Element weicht davon ab, auch nicht, „weil es so viel zu sagen gibt“. Für mehr gibt es den Link.

| Element | Maß |
|---|---|
| Begrüßung | „Guten Morgen.“ + 1 Satz, höchstens 10 Wörter. |
| Meldung (Welt, Wien, Geld) | **2 Sätze, ein dritter nur, wenn sonst der Zusammenhang fehlt.** Satz 1: worum es geht (wer, was, wo), ohne Vorwissen verständlich. Satz 2 beantwortet die Frage, die Satz 1 aufwirft: warum, wie oder was folgt daraus. Die erste Weltmeldung darf 3 Sätze haben und sagt, was auf dem Spiel steht. |
| Faktencheck | Genau einer pro Ausgabe, direkt unter der Meldung mit der am besten prüfbaren Behauptung, höchstens 60 Wörter. Immer dieselbe Form: Urteil aus der festen Skala · wer was behauptet · was die Forschung zeigt, mit Studienlink · „Was wir nicht wissen:“ mit einem Halbsatz. |
| Kultur | Titel, Ort. Dann **1 Satz, der Freude macht**: warm, charmant, ein schönes Detail. |
| Fundstück | Schlagzeile (h3), die neugierig macht, + 3–4 kurze Sätze, höchstens 50 Wörter. Satz 1 ist das Erstaunliche selbst, danach das Wie oder Warum. |
| Wiener Wort | Bedeutung in wenigen Worten + Beispielsatz, möglichst passend zum Tag. |
| Länge gesamt | Mo–Sa rund 350, höchstens 380 Wörter. Sonntag höchstens 480. Gezählt wird der Fließtext ohne Kopf, Rubrikentitel und Fuß. Wird es länger, ganze Meldungen streichen, nie Sätze pressen. Reihenfolge: fünfte Weltmeldung, zweite Wirtschaftsmeldung, dritter Kulturtipp, Wien-Meldung ohne Termin. Faktencheck und Fundstück werden nie gestrichen. |

## 4. Sprache

**Ton.** Die Nachrichten (Welt, Wien, Geld) und der Faktencheck sind nüchtern, präzise, gehobene Nachrichtensprache wie die Kurzmeldungen von NZZ, FAZ oder Standard. Kultur, Wiener Wort und Gustostückerl sind warm und machen Freude. Das Fundstück ist lebendig und staunt mit, bleibt aber genau. Der Wiener Charme steckt in den Rubrikentiteln und im Schluss, nicht in den Meldungen. Keine Anrede außer in der Begrüßung.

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

**Weitere Regeln:** Österreichische Monatsnamen (Jänner). Zahlen sparsam, „Prozent“ ausschreiben. Keine Abkürzungen wie „Fr 11.12.“ im Fließtext. Keine Pointe zweimal: Begrüßung und Fundstück wiederholen keine Formulierung.

## 5. Themenwahl

**Erst die Nachrichtenlage, dann die Vielfalt.**

1. **Leitmedien sichten.** Vor dem Schreiben die Top-Meldungen von mindestens sechs Leitmedien erfassen: Der Standard (RSS: https://www.derstandard.at/rss), ORF (https://orf.at), Die Presse, Falter, Spiegel, SZ oder FAZ, NZZ, New York Times, Economist, Guardian oder BBC, Le Monde oder El País. Ist eine Seite gesperrt, per WebSearch („[Medium] heute“) oder RSS.
2. **Pflichtthemen.** Was bei drei oder mehr Leitmedien oben steht, ist Pflicht. Die vier größten kommen ins Welttheater, nach Gewicht geordnet. Große Entscheidungen in Wien, Berlin, Brüssel oder bei der EZB gehen vor Randmeldungen aus fernen Ländern.
3. **Dann Vielfalt.** Drängen sich keine Pflichtthemen auf, kommt eine Weltmeldung bewusst aus Afrika, Lateinamerika oder Asien. Wissenschaft lebt im Faktencheck und im Fundstück.
4. **Kein Thema zweimal pro Ausgabe.** Der Faktencheck ergänzt seine Meldung und wiederholt sie nicht.
5. **Krieg und Sicherheit** in höchstens zwei Meldungen.
6. **Blick zurück.** Die letzten drei Ausgaben lesen. Ein Thema kommt nur wieder, wenn es wirklich Neues gibt.
7. **Wirtschaft:** Nur, was die Leser im Alltag oder in Österreich spüren. Notenbanken nur am Entscheidungstag. Sonst Unternehmen, Österreich, Arbeitsmarkt, Wohnen, Preise, Handel, Technik.
8. **Wien:** Wetter höchstens als ein Satz. Dazu Grätzl, Öffis, Stadtentwicklung, Gastronomie, Kurioses, nicht nur Rathauspolitik.
9. **Kultur:** Dinge, an denen man sich freut. Lieber ein schönes kleines Konzert als ein beliebiger Großtermin.

**Faktencheck („Geh, wirklich?“)**
1. **Behauptung finden.** Vorrang hat eine prüfbare Aussage, die heute in den Nachrichten steht: von Politikern, Konzernen, Verbänden oder als viel geteilte Falschmeldung. Gibt es keine, wird ein nachweislich verbreitetes Argument zu einer Meldung der Ausgabe geprüft. Behauptungen werden nie selbst erfunden.
2. **Prüfbar heißt:** Die Forschung oder amtliche Daten können sie beantworten. Meinungen, Prognosen und Absichten werden nicht geprüft.
3. **Urteil aus dieser Skala, nichts anderes:** Stimmt · Stimmt zum Teil · Umstritten · Stimmt nicht · Nicht belegt. Das Urteil gilt genau der Behauptung, die im Satz danach steht, und folgt aus den verlinkten Belegen.
4. **Belege:** zwei voneinander unabhängige, vorrangig begutachtete Studien. Bei Falschmeldungen die Primärquelle und ein Faktencheck-Team (APA, AFP, dpa, Correctiv, Mimikama). Widersprechen sich die Studien, lautet das Urteil „Umstritten“. Fehlen passende Studien, lautet es „Nicht belegt“. Nie eine Studie anhängen, die nicht genau zur Behauptung passt.
5. **Fair bleiben:** Geprüft wird die Aussage, nicht die Person. Anführungszeichen nur bei wörtlichen Zitaten. Über die Woche verschiedene politische Lager und Themen prüfen. Grenzen der Studien und der Übertragbarkeit stehen unter „Was wir nicht wissen:“.

**Fundstück („Da schau her!“)**
1. **Probe:** Würde man es heute jemandem weitererzählen? Wenn nicht, weitersuchen. Mindestens drei Kandidaten vergleichen, den überraschendsten nehmen.
2. **Kein Nachrichtenthema,** kein allgemein bekannter Partyfakt.
3. **Jeden Tag ein anderes Gebiet:** Montag Natur und Tiere · Dienstag Geschichte · Mittwoch Kunst, Musik und Design · Donnerstag Sprache und Denken · Freitag Technik und Alltag · Samstag ein unbekannter Ort in Wien, den man am Wochenende besuchen kann · Sonntag eine große Frage („Warum träumen wir?“).
4. **Nichts wiederholen:** Vorher alle Einträge im Feld „fund“ in `data/ausgaben.json` lesen.
5. **Belegt wie jede Meldung.** Zu schön, um wahr zu sein? Dann eine zweite Quelle suchen oder weglassen.

## 6. Quellen

- **Mindestens sechs verschiedene Medien pro Ausgabe**, höchstens zwei Links pro Medium. Euronews und ähnliche Sammelseiten höchstens einmal.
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
- In `.tools`: Faktencheck `<a href="../#forschung" target="_top" aria-label="Faktencheck"><svg><use href="#i-check"/></svg></a>` nur beim Welttheater. Quellen `<a href="../#quellen" target="_top" aria-label="Quellen"><svg><use href="#i-src"/></svg></a>` bei Welttheater, Wien, Geld und Da schau her!.
- Jede Meldung endet mit `<a class="more" href="URL" target="_blank" rel="noopener" aria-label="Zum Artikel">↗</a>`. Bei fremdsprachigen Artikeln: `↗ <span class="lang">EN</span>` (ES, FR …).
- Faktencheck, am Ende des `<li>` seiner Meldung: `<div class="check"><span class="frage">Geh, wirklich?</span><b class="urteil">Umstritten</b> Text <b>Was wir nicht wissen:</b> Text</div>`. Studienlinks mit aria-label „Zur Studie“.
- Schluss: `<h3>Schlagzeile</h3><p>Fundstück</p><p class="wort"><b>Das Wiener Wort: das Packerl.</b> Text</p>`.
- Keine eigenen Farben, keine Kursive, keine zusätzlichen Kästen.
- Fuß: „Einen schönen [Wochentag]. Bis morgen um sieben.“ Freitag und Samstag „Bis morgen um acht.“, Sonntag „Bis Montag um sieben.“

## 8. Daten

Neue Einträge an den Anfang der Arrays. JSON mit Python laden und speichern (ensure_ascii=False, indent=1).

- `data/ausgaben.json`: `{"d":"JJJJ-MM-TT","nr":"X","t":"kurze Schlagzeile zur ersten Weltmeldung","s":"Stichworte · getrennt","fund":"Fundstück in Stichworten","f":"ausgaben/JJJJ-MM-TT.html"}`
- `data/quellen.json`, je Quelle: `{"d","nr","rub":"Rubrikname","m":"Meldung in Stichworten","med":"Medium","tit":"Titel","u":"URL","typ":"Primär|Agentur|Presse|Sekundär","spr":"de|en|es|fr"}`
- `data/forschung.json`, 2 Einträge pro Ausgabe (sonntags 3). Der erste gehört zum Faktencheck, der zweite zu einer anderen Meldung: `{"d","nr","rub","thema","frage":"Frage, die die Nachricht aufwirft","kurz":"Antwort der Forschung in einem Satz","befund":"3–5 Sätze Forschungsstand","bezug":"1 Satz: was das für die heutige Nachricht heißt","lit":[{"a","j","t","z","u"}]}`
  - Der Eintrag zum Faktencheck hat `"rub":"Geh, wirklich?"` und zusätzlich `"behauptung":"die geprüfte Behauptung als kurzer Aussagesatz"` und `"urteil":"wie in der Ausgabe"`. Er liefert die Langfassung mit Methode und Grenzen.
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
7. Schlusskontrolle: Jede Meldung 2, höchstens 3 Sätze? Kultur je 1 warmer Satz? Folgt das Urteil im Faktencheck aus den verlinkten Studien? Hält das Fundstück die Weitererzähl-Probe? Kein Thema doppelt? Mindestens 6 Medien? Genau ein Faktencheck, mit „Was wir nicht wissen:“? Wortzahl im Rahmen?
8. Daten ergänzen, committen („Frühpost Nr. X“), nach main pushen.
9. Kurze Benachrichtigung: „Die Frühpost ist da: [Titel]“ mit https://drwkisling.github.io/fruehpost/
