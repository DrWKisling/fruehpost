# Wiener Frühpost – Redaktionsanleitung

Einzige verbindliche Anleitung für jede Ausgabe. Was hier nicht steht, gilt nicht. Bei Zweifel entscheidet die Formatvorgabe (Abschnitt 3).

## 1. Konzept

Die Wiener Frühpost ist ein kurzer, eleganter Morgen-Newsletter „Über Wien & Welt“, herausgegeben von Dr. Wilfried Kisling. Leser sind gebildete Erwachsene in Wien und anderswo.

**Die Frühpost ist die Zeitung mit dem langen Gedächtnis.** Leitsatz: „Andere sagen Ihnen, was heute neu ist. Die Wiener Frühpost sagt Ihnen, was davon wirklich neu ist.“ Sie zeigt zu den Nachrichten von heute, was davon schon einmal da war und was man daraus weiß. Der Leitsatz lenkt die Auswahl, er steht nicht in der Ausgabe.

**Abgrenzung:** Kurze Morgenbriefings gibt es viele, Geschichtsformate mit langen Essays oder wöchentlichen Folgen auch. Die Frühpost verbindet beides: täglich und kurz, mit Geschichte und Forschung dahinter, auf Deutsch, aus Wien. Probe für die ganze Ausgabe: Könnte sie genauso in jedem anderen Briefing stehen, fehlt ihr das Eigene.

Jeden Tag gibt es zu viele Informationen und zu viele falsche. Die Frühpost filtert, prüft und macht neugierig. Ihr Grundsatz ist **Purismus**: einfach, ruhig, interessant. Im Zweifel fällt etwas weg.

1. **Filtern:** nur, was wichtig ist und eine Vorgeschichte oder Forschung hat (die zwei Fragen in Abschnitt 5), zuerst aus der Welt, dann aus Wien. Was fehlt, fehlt mit Absicht.
2. **Wissenschaft & Fakten:** Das ist das Markenzeichen und das eigene Produkt der Frühpost. Jede wichtige Meldung wird mit Forschung verknüpft, immer in derselben Form: Zeichen und „Was wir wissen · Ökonomie“, darunter ein Aufhänger. In dieser Anleitung heißt das „Forschungszeile“. Unter den Meldungen steht immer „Was wir wissen“ mit dem Fachgebiet, für alle Fächer dasselbe Wort, als Gegenstück zu „Was wir nicht wissen“ in der App, damit jeder sofort weiß, worum es geht. Der Bereich in der App heißt „Wissenschaft & Fakten“. Oben steht die Nachricht, dahinter das, was die Wissenschaft dazu weiß. Ein Tipp öffnet Studien, Daten und Grafik in der App.
3. **Neugierig machen:** Kultur, die Lust aufs Hingehen macht, und zum Schluss etwas Kurioses, nach dem niemand gesucht hätte.

Die Nachrichten lesen sich wie ein Ticker: ein Satz, eine Information. Kultur und Kurioses dürfen gemütlicher sein. Wer mehr will, tippt auf den Quellennamen am Ende.

Die Ausgabe liest sich wie aus einem Guss: gleicher Rhythmus, gleiche Länge, gleiche Sorgfalt in jeder Rubrik.

## 2. Aufbau und Reihenfolge

Jede Rubrik trägt nur ihren Wiener Namen. Maßgeblich für Markup und Reihenfolge sind die Vorlagen `ausgaben/vorlage.html` (Mo–Sa) und `ausgaben/vorlage-sonntag.html`.

| # | Rubrik | Inhalt |
|---|---|---|
| 1 | Das große Welttheater | News-Ticker: 4 Meldungen aus Welt, Europa und Österreich, ausgewählt nach den zwei Fragen in Abschnitt 5, die wichtigste zuerst. Hinter mindestens drei Meldungen steht eine Forschungszeile, zusammen aus mindestens zwei Fachgebieten. |
| 2 | Was in Wien so rennt | News-Ticker: 3 Meldungen, eine davon ein Tipp für heute mit Uhrzeit. Eine Forschungszeile nur, wenn sie sich anbietet. |
| 3 | Für Aug' und Ohr | 3 Tipps (Konzert, Kino, Theater, Ausstellung, Buch) aus mindestens zwei Gattungen, mindestens einer für heute. Samstags für das Wochenende, mit Tag, Uhrzeit, Ort. Hinter einem Tipp eine Forschungszeile Kultur, wenn es dazu gute Forschung gibt. |
| 4 | Da schau her! | 2 kurze Stücke: das Fundstück, danach das Wiener Wort als Ausklang |

**Die Rubriken sind ausgewogen: 4 · 3 · 3 · 2.** Diese Zahlen gelten jeden Tag, auch sonntags. Keine Rubrik besteht aus nur einem Beitrag. Den Einstieg macht immer „Heute vor 100 Jahren“, direkt unter dem Kopf. Fehlt etwas, wird weitergesucht, nie aufgefüllt mit Unbelegtem.

Weitere Rubriken, Untertitel, Kurzüberblicke und Kennzahlen gibt es nicht.

**Aufbau sonntags:** dieselben Rubriken in derselben Reihenfolge, mit diesen Abweichungen:
- Das große Welttheater: 4 Themen der Woche, ausgewählt nach den zwei Fragen in Abschnitt 5, mit dem Stand von heute. Darunter ein Long Read („Zum Weiterlesen“) in einem Satz.
- Was in Wien so rennt: ein Tipp für heute und das Wetter der Woche in einem Satz.
- Vor „Da schau her!“ zusätzlich **Gustostückerl** (1 echtes, aktuelles Angebot mit Preis und Händler für Retro- und Café-Racer-Kleidung oder Motorrad-/Vespa-Ausrüstung, etwa Held oder Biltwell; lieber keins als ein beliebiges) und **Für kleine Forscher** (ein einfaches Experiment für Kinder).

## 3. Formatvorgabe (verbindlich)

Jedes Element hat ein festes Maß. Kein Element weicht davon ab, auch nicht, „weil es so viel zu sagen gibt“. Für mehr gibt es den Link.

| Element | Maß |
|---|---|
| Heute vor 100 Jahren | Steht statt einer Begrüßung oben: **ein einziger Satz, höchstens 18 Wörter**, nüchtern erzählt, mit einer echten Meldung vom selben Kalendertag vor 100 Jahren. Am liebsten Wiener Alltag und Kurioses, keine Todesfälle zum Schmunzeln. Darunter klein die Quelle mit Link: Zeitung und Datum. Regeln in Abschnitt 5. |
| Meldung (Welt, Wien) | **Ein einziger Satz, höchstens 16 Wörter.** Wer, was und das eine Detail, das man zum Verstehen braucht. Alles Weitere steht hinter dem Link oder in der Forschungszeile. Am Ende steht klein der Name der Quelle, er ist der Link. Der Name zählt nicht als Wort. |
| Forschungszeile | Direkt unter der Meldung, höchstens eine je Meldung, kleiner und leiser gesetzt als die Nachricht. Zeile 1: Zeichen, dann „Was wir wissen“, ein Mittelpunkt und das Fachgebiet („Was wir wissen · Geschichte“), auch wenn nur eingeordnet wird. Zeile 2: Aufhänger mit höchstens 6 Wörtern, der neugierig macht („Als Irans Öl stillstand“). Wird eine Behauptung geprüft, beginnt Zeile 2 mit dem Urteil, danach folgt die geprüfte Frage („**Umstritten:** Holt die Debatte Wähler zurück?“). |
| Hintergrundzeile | Direkt unter der Meldung, dem Kulturtipp oder dem Fundstück, immer nach dem Artikellink und vor einer Forschungszeile. Gleicher Stil wie die Forschungszeile, mit Zeichen und Farbe des Fachs. Zeile 1: „Hintergrund“, bei Menschen „Zur Person“, dann ein Mittelpunkt und das Fachgebiet („Hintergrund · Geschichte“, „Zur Person · Kultur“). Zeile 2: Aufhänger mit höchstens 6 Wörtern, der die Person oder das Thema nennt, dahinter klein die Quelle. Bei jedem Todesfall Pflicht, sonst nur, wo sie etwas bringt. Regeln in Abschnitt 5. |
| Kultur | Titel, Ort. Dann **1 Satz, der Freude macht**: gemütlich, warm, ein schönes Detail. Hier darf sich die Sprache Zeit lassen. |
| Fundstück | Schlagzeile (h3), die neugierig macht, + 3 kurze Sätze, höchstens 40 Wörter. Satz 1 ist das Erstaunliche selbst, danach das Wie oder Warum. |
| Wiener Wort | Bedeutung in wenigen Worten + Beispielsatz, möglichst passend zum Tag. |
| Länge gesamt | Mo–Sa rund 250, höchstens 280 Wörter. Sonntag höchstens 340. Gezählt wird der Fließtext ohne Kopf, Rubrikentitel, Quellennamen, Hintergrundzeilen und Fuß. Wird es länger, eine Meldung durch eine kürzere ersetzen. Die Anzahl je Rubrik, Forschungszeilen und Fundstück bleiben, nie Sätze pressen. |

## 4. Sprache

**Ton.** Die Nachrichten (Welt, Wien) und die Forschungszeilen sind nüchtern, präzise, gehobene Nachrichtensprache wie die Kurzmeldungen von NZZ, FAZ oder Standard. Kultur, Wiener Wort und Gustostückerl sind warm und machen Freude. Das Fundstück ist lebendig und staunt mit, bleibt aber genau. Der Wiener Charme steckt in den Rubrikentiteln und im Schluss, nicht in den Meldungen. Keine Anrede, auch kein „Guten Morgen“.

**Sieben Regeln für jeden Satz:**
1. **Kurz.** Höchstens 18 Wörter. Ein Satz, ein Gedanke.
2. **Vollständig.** Kurz heißt nicht abgehackt. Zwei kurze, eng verbundene Hauptsätze dürfen mit Komma stehen, wenn der Satz so natürlicher klingt („Die Jahreskarte kostet 483,10 Euro, der Einzelfahrschein 3,10 Euro.“). Sonst trennt ein Punkt. Nie einen Satz umständlich umbauen, nur um ein Komma zu vermeiden.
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
- „Die Nationalbank erwartet heuer 3,1 Prozent Inflation.“
- „Am Heiligen Abend fährt die U-Bahn die ganze Nacht durch.“
- „EZB-Aufseherin Tuominen rät zu Bargeld für den Notfall, weil Cyberangriffe zunehmen.“
- Kultur: „In dulci jubilo“, Musikverein. „Das Cuore Piano Trio spielt am kürzesten Tag des Jahres, die schönste Art, die Dunkelheit zu überstehen.“

**Weitere Regeln:** Österreichische Monatsnamen (Jänner). Zahlen sparsam, „Prozent“ ausschreiben. Keine Abkürzungen wie „Fr 11.12.“ im Fließtext. Keine Pointe zweimal. **Uhrzeiten** überall gleich: „19 Uhr“, „22.30 Uhr“, nie „19:00“, auch in der Zeitspalte bei „Für Aug' und Ohr“ („Heute 19 Uhr“).

## 5. Themenwahl

**Die Leitmedien zeigen, was los ist. Was hineinkommt, entscheidet die Frühpost.**

**Zwei Fragen an jede Meldung in Welt und Wien:**
- **Ist sie wichtig, oder verändert sie den Alltag der Leser?**
- **Gibt es eine Vorgeschichte oder Forschung, nach der man sie anders sieht?**

Eine Meldung kommt hinein, wenn beide Antworten Ja lauten. Ohne die zweite Frage kommen nur hinein: ein Großereignis (Punkt 2), der Tod einer Persönlichkeit und in Wien der Tipp für heute, das Wetter und Nützliches für den Alltag.

1. **Leitmedien sichten.** Vor dem Schreiben die Top-Meldungen von mindestens sechs Leitmedien erfassen: Der Standard (RSS: https://www.derstandard.at/rss), ORF (https://orf.at), Die Presse, Falter, Spiegel, SZ oder FAZ, NZZ, New York Times, Economist, Guardian oder BBC, Le Monde oder El País. Ist eine Seite gesperrt, per WebSearch („[Medium] heute“) oder RSS.
2. **Großereignisse sind Pflicht.** Das ist, was fast alle gesichteten Leitmedien ganz oben haben und worüber heute jeder spricht, etwa ein Kriegsausbruch, ein Regierungssturz oder eine Katastrophe. Es kommt auch ohne Forschungszeile hinein. Dass ein Thema bei einigen Medien oben steht, genügt allein nicht.
3. **Unter den übrigen Kandidaten gewinnt das längste Gedächtnis:** die Meldung, deren Vorgeschichte oder Forschung am meisten erklärt. Dafür mindestens acht Kandidaten sammeln und zu jedem kurz nach Vorgeschichte und Forschung suchen. Bei gleichem Wert gehen Entscheidungen in Wien, Berlin, Brüssel oder bei der EZB vor, danach kommt Vielfalt: gern eine Meldung aus Afrika, Lateinamerika oder Asien. Die Reihenfolge im Welttheater richtet sich nach dem Gewicht der Nachricht.
4. **Kein Thema zweimal pro Ausgabe.** 
5. **Krieg und Sicherheit** in höchstens zwei Meldungen.
6. **Blick zurück.** Die letzten drei Ausgaben lesen. Ein Thema kommt nur wieder, wenn es wirklich Neues gibt.
7. **Wirtschaft:** Nur, was die Leser im Alltag oder in Österreich spüren. Notenbanken nur am Entscheidungstag. Sonst Unternehmen, Österreich, Arbeitsmarkt, Wohnen, Preise, Handel, Technik.
8. **Wien:** Möglichst eine der Meldungen zeigt das Gedächtnis der Stadt, mit Forschungszeile oder Hintergrundzeile (teureres Wasser: die Geschichte der Hochquellenleitung). Wetter höchstens als ein Satz. Dazu Grätzl, Öffis, Stadtentwicklung, Gastronomie, Kurioses, nicht nur Rathauspolitik.
9. **Kultur:** Dinge, an denen man sich freut. Lieber ein schönes kleines Konzert als ein beliebiger Großtermin.
10. **Keine erzwungenen Parallelen.** Die Vorgeschichte muss zur Meldung passen und belegt sein. „Das gab es schon einmal“ nur, wo es stimmt. Was wirklich neu ist, darf neu sein. Passt nichts, bleibt die Parallele weg.

**Heute vor 100 Jahren**
1. **Quelle:** Innsbrucker Nachrichten im Volltext der Universitäts- und Landesbibliothek Tirol. Das Blatt druckte täglich Meldungen aus Wien. Mit WebFetch abrufen: `https://diglib.uibk.ac.at/download/pdf/ID.pdf`. Die Titel im Zeitungsarchiv ANNO sind für die Läufe gesperrt, dort nicht suchen.
2. **ID finden:** 1926 gilt ID = 3909352 + Nummer der Ausgabe (Nr. 294 vom 23. Dezember 1926 = 3909646, Nr. 295 vom 24. Dezember = 3909647, Nr. 296 vom 27. Dezember = 3909648, Nr. 300 vom 31. Dezember = 3909652). 1927 gilt ID = 3913734 + Nummer (Nr. 1 vom 3. Jänner 1927 = 3913735, Nr. 7 vom 11. Jänner = 3913741, Nr. 187 vom 16. August = 3913921). Sonntags und an manchen Feiertagen erschien keine Zeitung. Nummer schätzen, abrufen, **Datum auf der Titelseite prüfen** und wenn nötig weiterzählen.
3. **Tag ohne Zeitung:** die nächste Ausgabe nehmen und daraus nur eine Meldung, die ausdrücklich an diesem Tag geschah.
4. **Auswahl:** eine Meldung mit der Ortszeile Wien, gern heiter oder alltäglich (Wetter, Preise, Tiere, Technik, Feste). Den Kernsatz wörtlich ausgeben lassen und danach in eigenen Worten schreiben. Der Text ist maschinell erfasst: unsichere Zahlen und Namen weglassen. Beispiel für den 23. Dezember: „Die Alte Donau ist ausgefischt, im Netz waren Karpfen mit mehr als 25 Kilo.“
5. **Nichts Belegtes gefunden?** Zuerst eine heitere Meldung aus einem anderen Ort derselben Ausgabe nehmen. Geht auch das nicht, entfällt der ganze Absatz `<p class="greet">` ohne Ersatz und ohne Hinweis. Nie erfinden, nie ein ungefähres Datum.
6. In `data/quellen.json` mit `rub` „Heute vor 100 Jahren“ und `typ` „Primär“ eintragen. Zählt nicht zu den fünf Medien.

**Wissenschaft & Fakten (Forschungszeilen)**
1. **Sechs Fachgebiete, nichts anderes** (in Klammern die Klasse im Markup): Geschichte (`geschichte`) · Ökonomie (`oekonomie`) · Politik (`politik`) · Gesellschaft (`gesellschaft`) · Natur & Technik (`natur`, auch Klima, Medizin, Raumfahrt; im Markup `Natur &amp; Technik`) · Kultur (`kultur`, auch Sprache, Musik, Kunst). Das Fachgebiet richtet sich nach der Forschung, nicht nach der Meldung: Eine Forschungszeile zu Iran kann Geschichte, Ökonomie oder Politik sein. **Möglichst jeden Tag eine Forschungszeile Geschichte,** besonders gern Wirtschaftsgeschichte.
2. **Immer Forschung.** Jede Forschungszeile beruht auf mindestens einer wissenschaftlichen Arbeit. Statistiken, Berichte und Grafiken kommen dazu, ersetzen sie aber nicht. Passt keine Forschung wirklich, bleibt die Meldung ohne Forschungszeile.
3. **Zwei Formen.** *Einordnen:* Forschung zeigt die Meldung in neuem Licht, durch Vorgeschichte, Entwicklung oder Erklärung. *Prüfen:* Forschung misst eine Behauptung und fällt ein Urteil. Wo eine prüfbare Behauptung in den Nachrichten steht, wird geprüft; mindestens eine Prüfung pro Ausgabe, wenn die Nachrichtenlage sie hergibt.
4. **Probe:** Sieht man die Meldung danach anders? Eine bloße Zusatzinformation ist keine Forschungszeile.
5. **Behauptungen** stammen von Politikern, Konzernen, Verbänden, aus viel geteilten Falschmeldungen oder sind nachweislich verbreitete Argumente. Nie selbst erfinden. Die Meldung nennt die Behauptung und wer sie aufstellt. Meinungen, Prognosen und Absichten werden nicht geprüft.
6. **Urteil aus dieser Skala, nur beim Prüfen:** Stimmt · Stimmt nur halb · Stimmt nicht · Umstritten · Nicht belegt. „Stimmt nur halb“: Ein Teil stimmt, ein Teil nicht oder nur unter Bedingungen. „Umstritten“: Gute Studien widersprechen sich. „Nicht belegt“: Es fehlt passende Forschung. Das Urteil beantwortet die Frage, die danach steht, und folgt aus den Belegen, nie aus einer Vermutung.
7. **Belege beim Prüfen:** zwei voneinander unabhängige, vorrangig begutachtete Studien. Bei Falschmeldungen die Primärquelle und ein Faktencheck-Team (APA, AFP, dpa, Correctiv, Mimikama); hier genügen diese statt der Studien. Nie eine Arbeit anhängen, die nicht genau passt.
8. **Fair bleiben:** Geprüft wird die Aussage, nicht die Person. Anführungszeichen nur bei wörtlichen Zitaten. Über die Woche verschiedene politische Lager, Themen und Fachgebiete.
9. **Lieber zwei, die sitzen, als fünf halbe.** Wird die Zeit knapp, geht pünktliches Erscheinen vor, dann genügen zwei Forschungszeilen.

**Hintergrundzeilen („Hintergrund“, „Zur Person“)**
1. **Wozu:** Sie führen zu einer guten Seite außerhalb der Frühpost, die Lust auf mehr macht: ein Lebenslauf, die Geschichte eines Ortes, eines Werks oder eines Gegenstands. Sie versprechen keine Studie. Steht Forschung dahinter, ist es eine Forschungszeile. Das Fachgebiet ist eines der sechs und richtet sich nach der verlinkten Seite: ein Filmstar zu Kultur, ein Erfinder von früher zu Geschichte. „Was wir wissen“ bleibt den Forschungszeilen vorbehalten.
2. **Stirbt eine Persönlichkeit, steht immer „Zur Person“ darunter,** mit Lebenslauf oder Nachruf. Passt auch ein Thema dazu, folgt es danach. Beispiel Clint Eastwood: zuerst „Zur Person · Kultur“ mit seinem Leben, dann die Forschungszeile Kultur zum Italo-Western.
3. **Sonst jeden Tag neu entscheiden,** vor allem bei „Für Aug' und Ohr“ und „Da schau her!“. Keine Pflicht, keine feste Zahl. Probe: Würde man selbst darauf tippen? Wenn nicht, weglassen.
4. **Sparsam:** höchstens drei je Ausgabe, zusätzliche Todesfälle ausgenommen. Unter einer Meldung stehen höchstens zwei Zeilen, Forschungszeile mitgezählt.
5. **Quelle:** verlässlich, frei lesbar, möglichst deutsch und nicht dieselbe Seite wie die Meldung. Gut sind Wien Geschichte Wiki, Austria-Forum, Museen, Bibliotheken, bpb, Städte, öffentlich-rechtliche Sender. Wikipedia nur, wenn es nichts Besseres gibt. Keine Shops, keine Bezahlschranke.
6. **Jede Seite vorher öffnen und lesen.** Der Aufhänger muss dort belegt sein. Lässt sie sich nicht öffnen, eine andere nehmen.
7. In `data/quellen.json` mit der Rubrik der Meldung eintragen, `m` beginnt mit „Zur Person:“ oder „Hintergrund:“. Kein Eintrag in `data/forschung.json`. Zählt nicht zu den fünf Medien und nicht zu den zwei Links pro Medium.

**Fundstück („Da schau her!“)**
1. **Probe:** Würde man es heute jemandem weitererzählen? Wenn nicht, weitersuchen. Mindestens drei Kandidaten vergleichen, den überraschendsten nehmen.
2. **Kein Nachrichtenthema,** kein allgemein bekannter Partyfakt.
3. **Jeden Tag ein anderes Gebiet:** Montag Natur und Tiere · Dienstag Geschichte · Mittwoch Kunst, Musik und Design · Donnerstag Sprache und Denken · Freitag Technik und Alltag · Samstag ein unbekannter Ort in Wien, den man am Wochenende besuchen kann · Sonntag eine große Frage („Warum träumen wir?“).
4. **Nichts wiederholen:** Vorher alle Einträge im Feld „fund“ in `data/ausgaben.json` lesen.
5. **Belegt wie jede Meldung.** Zu schön, um wahr zu sein? Dann eine zweite Quelle suchen oder weglassen.

## 6. Quellen

- **Mindestens fünf verschiedene Medien pro Ausgabe**, höchstens zwei Links pro Medium. Euronews und ähnliche Sammelseiten höchstens einmal.
- Drei Kreise mischen:
  - Österreich: Standard, Presse, ORF, Kurier, Falter, SN, APA, wien.gv.at, MeinBezirk
  - deutschsprachig: NZZ, SZ, FAZ, Zeit, Spiegel, Handelsblatt, SRF
  - international: Economist, NYT, FT, WSJ, Washington Post, Guardian, BBC, Bloomberg, Le Monde, El País, Corriere, Al Jazeera, Nikkei Asia, SCMP, The Hindu, Folha; Agenturen Reuters, AP, AFP
- Bezahlschranken sind in Ordnung, wenn sich der Inhalt aus dem frei lesbaren Teil oder einer zweiten Quelle belegen lässt.
- Jede Zahl und jede Meldung aus einer heute abgerufenen Quelle. Nichts aus dem Gedächtnis.
- Alles in eigenen Worten. Zitate unter 15 Wörtern, höchstens eines pro Quelle.

## 7. Gestaltung (Markup)

- Vorlagen exakt übernehmen, nur Inhalte, Nummer und Datum ändern. Stylesheets (`schrift.css` für Schriften, Farben und Größen, `fruehpost.css` für den Aufbau, `zeichen.css` für die Zeichen), Logo und Skript nur einbinden, nie verändern.
- `<body class="pur">`. Rubrik: `<section class="sec"><h2>Name</h2>…</section>`. Keine Untertitel, Bänder, Kästen oder Symbole.
- Jede Meldung endet mit dem Namen der Quelle als Link: `&nbsp;<a class="more" href="URL" target="_blank" rel="noopener" aria-label="Zum Artikel">ORF&nbsp;<i class="pf"></i></a>`. Kurzer, geläufiger Name („Der Standard“, „wien.ORF.at“, „Boston Globe“), derselbe wie im Feld `med`, dort darf die Agentur in Klammern dazukommen. Keine Sprachkürzel.
- „Teilen“ rechts oben im Kopf setzt `fruehpost.js` in jeder Ausgabe selbst ein und übergibt nur die Adresse. Für den Knopf nichts ins HTML schreiben. Titel, Text und Bild der Linkvorschau stehen im `<head>`: In jeder Ausgabe `og:title` (Nummer, Datum), `og:description` (`t` und `s` aus `ausgaben.json`) und `og:url` (vollständige Adresse dieser Ausgabe) anpassen, `og:image` bleibt.
- Forschungszeile, am Ende des `<li>` nach dem Artikellink, bei Kulturtipps vor `</td>`: `<a class="fc fz geschichte" href="../#forschung/NR-stichwort" target="_top"><b>Was wir wissen · Geschichte</b><span>Als Irans Öl stillstand</span></a>`. Mit Urteil: `<span><strong>Umstritten:</strong> Holt die Debatte Wähler zurück?</span>`. Im `<b>` steht immer „Was wir wissen“, ein Mittelpunkt und das Fachgebiet, das Zeichen kommt automatisch aus dem Stylesheet. Der Teil nach dem Schrägstrich ist die `id` des Eintrags in `data/forschung.json`.
- Hintergrundzeile, nach dem Artikellink und vor einer Forschungszeile, bei Kulturtipps vor `</td>`, beim Fundstück vor `</p>`: `<a class="fc fz hg kultur" href="URL" target="_blank" rel="noopener"><b>Zur Person · Kultur</b><span>Clint Eastwood, vom Cowboy zum Regisseur <small>bpb</small></span></a>`.
- Heute vor 100 Jahren, direkt nach dem Kopf: `<p class="greet"><b>Heute vor 100 Jahren</b>Satz. <a class="src" href="URL" target="_blank" rel="noopener">Innsbrucker Nachrichten, 23. Dezember 1926&nbsp;<i class="pf"></i></a></p>`.
- Link-Pfeile immer als `<i class="pf"></i>` (gezeichnet, dunkelrot). Nie ein Pfeil- oder Symbolzeichen aus der Schrift tippen, das iPhone macht daraus blaue Emojis.
- Schluss: `<h3>Schlagzeile</h3><p>Fundstück</p><p><b>Das Wiener Wort: das Packerl.</b> Text</p>`.
- **Unaufgeregt.** Wer aufwacht, will Ruhe: helles Zeitungsgrau (#f4f3f0), viel Weißraum, fein und elegant, nichts wirkt fett. **Feste Gestaltung, nie ändern.** Sie steht in den Stylesheets und gilt für Newsletter und App gleich, damit beide wie eine Zeitung aussehen:
  - **Schriften:** Cormorant Garamond nur für den Namen im Kopf. EB Garamond in normaler Stärke, Stichwörter 500, für Titel und alles, was man liest. Instrument Sans für Beschriftungen, Quellen, Daten, Grafik und Bedienung. Keine Schreibmaschinenschrift.
  - **Größen:** Seitentitel der App 39, Rubrik und Fachgebiet 33, Titel eines Beitrags 26, Fundstück 23, Lesetext und Grafiktitel 19,5, Aufhänger der Forschungszeile 18, Beschriftungen und Abschnittslabels 13 bis 14. „Heute vor 100 Jahren“ ist klein und kompakt: Titel 21, Satz 18 in Grau, Quelle 13.
  - **Wissenschaft & Fakten einfach halten:** Der Titel des Beitrags steht in der Farbe des Fachs (26, nicht fett) und ist kleiner als der Fachname darüber, danach hat aller Text dieselbe Größe. Die Zeile „Was die Forschung sagt“ gibt es im Beitrag nicht, das sagt schon der Kopf der Seite. „Was wir wissen“ und „Was wir nicht wissen“ sind zwei gleiche Felder mit Doppellinie. „Die Meldung“ und „Die Studie“ sind kleine Labels.
  - **Alternative Schrift:** Newsreader in normaler Stärke, Werte am Ende von `schrift.css`. Nur umschalten, wenn der Herausgeber es verlangt.
  - **Lesbarkeit geht vor Leichtigkeit.** Nie dünne Schnitte, nie kleiner oder blasser als hier, auch nicht bei grauen Texten.
  - **Farben:** Weinrot (#8a1c2c) für Zeitung und Nachrichten: Rubriken, Pfeile, Bedienung. **Jedes Fachgebiet hat seine feste Farbe**, im Newsletter und in der App gleich, für Zeichen, Fachname, Linien und Grafik: Geschichte Ocker (#7d5f12) · Ökonomie Ziegelrot (#ab452a) · Politik Blau (#38568f) · Gesellschaft Petrol (#1a6c80) · Natur & Technik Tannengrün (#2f5349) · Kultur Violett (#724586). Sie kommt automatisch aus der Klasse des Fachgebiets. Sonst Tinte und Grau, keine weitere Farbe.
  - **Alles links:** Ab der ersten Rubrik beginnt alles links. Mittig stehen nur Kopf, „Heute vor 100 Jahren“ und Fuß. Zeichen stehen vor dem Text, nie rechts am Rand.
  - **Feine Linien am linken Rand** haben eine feste Bedeutung: in der Farbe des Fachs die Forschungszeile und die Hintergrundzeile, rot „Die Meldung“ in der App, doppelt in der Farbe des Fachs das Paar „Was wir wissen“ und „Was wir nicht wissen“. Es ist das Erkennungszeichen jedes Beitrags.
  - **Zeichen:** gezeichnete Wiener Motive mit gleicher Strichstärke: Stephansdom, Maria-Theresien-Taler, Parlament, Karlskirche, Kastanienblatt, Secession. Keine weiteren Linien, Kästen, Kursive, Symbole oder Emojis.
- Zeitungskopf wie in der Vorlage: Logo, Name, „Über Wien & Welt“, Dreifachlinie, Zeile mit Nummer, Wochentag und Datum und dem Link „Frühere Ausgaben“. Keine weiteren Links, dafür gibt es die Leiste unten in der App. Dort führt „Frühpost“ immer zur heutigen Ausgabe. Das Archiv zeigt keine Punkte für Ungelesenes.
- Fuß: Tasse als Schlusszeichen (kommt aus der Vorlage), dann „Einen schönen [Wochentag]. Bis morgen um sieben.“ Freitag und Samstag „Bis morgen um acht.“, Sonntag „Bis Montag um sieben.“

## 8. Daten

Neue Einträge an den Anfang der Arrays, die eines Tages in der Reihenfolge der Ausgabe. JSON mit Python laden und speichern (ensure_ascii=False, indent=1).

- `data/ausgaben.json`: `{"d":"JJJJ-MM-TT","nr":"X","t":"kurze Schlagzeile zur wichtigsten Weltmeldung","s":"höchstens 4 Stichworte · getrennt","fund":"Fundstück in Stichworten","f":"ausgaben/JJJJ-MM-TT.html"}`
- `data/quellen.json`, je Quelle: `{"d","nr","rub":"Rubrikname","m":"Meldung in Stichworten","med":"Medium","tit":"Titel","u":"URL","typ":"Primär|Agentur|Presse|Sekundär","spr":"de|en|es|fr"}`. Studien und Datenquellen aus `data/forschung.json` zeigt die Quellenseite von selbst als „Forschung“, hier nicht eintragen.
- `data/forschung.json`, genau ein Eintrag je Forschungszeile der Ausgabe: `{"d","nr","id":"NR-stichwort","rub":"Wissenschaft & Fakten · Geschichte","kat":"geschichte","thema","meldung":{"t":"der Satz aus der Ausgabe","med":"Medium","u":"URL des Artikels"},"behauptung":"die geprüfte Behauptung als kurzer Aussagesatz","urteil":"wie in der Ausgabe","frage":"Frage dahinter","daten":{…},"befund":"Zusammenfassung der Studie wie ein Abstract, 4–7 Sätze","wissen":"Was wir wissen, 1–3 Sätze","grenzen":"Was wir nicht wissen, 1–2 Sätze","lit":[{"typ":"Fachartikel","a","j","t","z","u"}]}`
  - **Die App zeigt jeden Beitrag in fester Reihenfolge:** Fachgebiet mit Zeichen · „Die Meldung · Nr. X“ (`meldung`, Pflicht) · Titel des Beitrags (`frage` oder `behauptung`, höchstens zwei Zeilen) in der Fachfarbe · Zusammenfassung (`befund`) · Grafik (`daten`), wenn es eine gute gibt · „Was wir wissen“ (`wissen`) · „Was wir nicht wissen“ (`grenzen`) · „Die Studie“ (`lit`: Titel als Link, darunter Art, Jahr, Autoren und Ort, sonst nichts). `befund`, `wissen` und `grenzen` sind in jedem Beitrag Pflicht.
  - **`befund` ist ein Abstract:** ein einziger Absatz, verständlich ohne Vorwissen, in dieser Folge: die Frage der Studie, Daten und Methode, das Ergebnis. Am Schluss dürfen ein bis zwei Sätze zur heutigen Meldung stehen, auch eine Prognose mit genannter Quelle. Bei mehreren Arbeiten steht das Ergebnis jeder Arbeit darin, denn unten wird nichts mehr wiederholt.
  - **`wissen`** beginnt mit dem wichtigsten gesicherten Ergebnis, am besten mit einer Zahl, 1–3 Sätze. **Hier steht nur, was die verlinkte Studie belegt.** Prognosen, Vermutungen („könnte“, „dürfte“) und der Bezug zur heutigen Meldung stehen am Ende von `befund`, Prognosen immer mit Quelle im Satz („JPMorgan hält laut ORF … für möglich“). Ein Urteil setzt die App davor. **`grenzen`** nennt ehrlich, was die Forschung offen lässt oder worüber sie streitet.
  - **Gehaltvoll, ohne Wiederholung.** Wissenschaft & Fakten ist der inhaltsschwere Teil der Frühpost: Der Newsletter ist kurz, hier steht das Wissen dahinter. Jeder Teil sagt etwas anderes, jede Zahl steht nur einmal im Text. Zahlen im Text und in der Grafik stammen aus derselben Tabelle und passen zusammen. Alles an der Studie selbst geprüft. Bestehende Texte nie kürzen, wenn es nur um die Gestaltung geht.
  - Alle Einträge folgen diesem Aufbau, auch die älteren. Die früheren Felder `kurz`, `bezug`, `kern` und `w` nicht mehr verwenden. `u` in `lit` führt immer zur Studie selbst, nie zu einer Suche.
  - `typ` je Arbeit, immer ausfüllen: Fachartikel · Arbeitspapier · Konferenzbeitrag · Dissertation · Diplomarbeit · Fachbuch · Bericht · Statistik. Die Art nicht in `z` wiederholen. Schriften und Größen stehen in Abschnitt 7.
  - Beim Einordnen ist `frage` der Aufhänger wie in der Ausgabe; `behauptung` und `urteil` entfallen.
  - `id`: nur Kleinbuchstaben, Ziffern und Bindestrich, etwa `14-mindestlohn`, nie doppelt. `kat` ist die Klasse des Fachgebiets.
  - **Grafik (`daten`)**, wann immer es passende echte Zahlen gibt: `{"typ":"verlauf|balken","titel":"Aussage der Grafik als Satz","unter":"was gezeigt wird, mit Einheit","einheit":"Prozent","punkte":[{"l":"2010","v":15.5,"n":"kurzer Vergleich, nur bei balken und nur wenn er hilft, etwa: 23-mal Falcon 9"}],"hinweis":"was die Grafik nicht beweist","quelle":"Name","u":"URL"}`. `n` nennt immer, womit verglichen wird („halb so viel wie Falcon 9“, nie nur „halb so viel“). `verlauf` für Zeitreihen, `balken` für den Vergleich von 2–8 Kategorien. Nur positive Werte, eine Einheit, gleiche Abstände auf der Zeitachse oder ein Hinweis darauf.
  - Jeder Wert stammt aus der verlinkten, heute abgerufenen Quelle: Studie, Statistikamt, Ministerium, OECD, Eurostat, Our World in Data. Nichts schätzen, ablesen oder ergänzen. Gibt es keine passenden Zahlen, entfällt `daten`. Eine Zierde ohne Bezug zur Behauptung ist schlechter als keine Grafik.
  - Beim Prüfen 2–3 Arbeiten, beim Einordnen mindestens eine; möglichst eine aus den letzten fünf Jahren. Widerspruch und Grenzen gehören in `grenzen`.
  - Wo es passt, eine wirtschafts- oder politikhistorische Arbeit (EHR, JEH, EREH, Explorations).
  - Beim Prüfen nur begutachtete Zeitschriften, NBER/CEPR, Notenbanken, OECD, IWF. Beim Einordnen auch wissenschaftliche Bücher und Hochschulschriften. Jede Arbeit per Suche verifiziert. Lieber zwei echte als drei mit einer erfundenen.

## 9. Ablauf

1. Gibt es für heute schon einen Eintrag in `data/ausgaben.json`? Dann beenden.
2. Nachrichtenlage erfassen (Abschnitt 5), Großereignisse festlegen, Kandidaten mit den zwei Fragen auswählen.
3. Die letzten drei Ausgaben lesen.
4. Jede Rubrik aktuell recherchieren. Mit Forschungszeilen und Fundstück beginnen, sie brauchen die meiste Sorgfalt.
5. Ausgabe nach Vorlage schreiben, Formatvorgabe (Abschnitt 3) Element für Element einhalten.
6. **Erst Länge, dann Lektorat (Pflicht).** Die Ausgabe durch kürzere Meldungen auf Länge bringen, die Anzahl je Rubrik bleibt. Danach die Fließtexte an einen Subagenten geben (Agent-Werkzeug, general-purpose) mit dem Auftrag: „Du bist Schlussredakteur der NZZ. Lies jede Meldung zuerst als Ganzes, wie ein Leser ohne Vorwissen. Ist jede Meldung sofort verständlich? Passt jedes Verb zu seinem Objekt? Folgt jede These aus dem Text davor? Wo nicht, formuliere die ganze Meldung neu. Prüfe danach gegen die Abschnitte 3 und 4 von REDAKTION.md (Text beigefügt). Fakten, Zahlen, Namen nicht verändern. Fehlt ein Zusammenhang, erfinde ihn nicht, sondern melde ‚Lücke: …‘. Gib jede Änderung als Original → Neu zurück.“ Änderungen übernehmen, Lücken aus der Quelle schließen. **Nach dem Lektorat wird nicht mehr gekürzt.** Jede Meldung, die danach noch geändert wird, geht ein zweites Mal an den Lektor.
7. Schlusskontrolle: Besteht jede Meldung in Welt und Wien die zwei Fragen aus Abschnitt 5, oder ist sie eine der Ausnahmen? Ist jede Parallele zur Geschichte belegt und nicht erzwungen? Rubriken ausgewogen (4 · 3 · 3 · 2)? Steht am Ende jeder Meldung der Quellenname? „Heute vor 100 Jahren“: Datum auf der Titelseite geprüft, Meldung wirklich in der verlinkten Ausgabe gelesen? Jede Meldung in Welt und Wien ein Satz mit höchstens 16 Wörtern? Mindestens drei Forschungszeilen aus zwei Fachgebieten, jede mit einer wissenschaftlichen Arbeit? Kultur je 1 warmer Satz? Folgt das Urteil in der Forschungszeile aus den verlinkten Studien? Steht unter jedem Todesfall „Zur Person“? Jede Hintergrundzeile geöffnet, gelesen und belegt? Hält das Fundstück die Weitererzähl-Probe? Kein Thema doppelt? Mindestens 5 Medien? Nennt die Meldung über jedem Urteil die geprüfte Behauptung? Führt jede Forschungszeile zu einem Eintrag mit derselben `id`? Wortzahl im Rahmen? Steht unter „Was wir wissen“ nur, was die Studie belegt? Alle Uhrzeiten in der Form „19 Uhr“?
8. Daten ergänzen, committen („Frühpost Nr. X“), nach main pushen.
9. Kurze Benachrichtigung: „Die Frühpost ist da: [Titel]“ mit https://drwkisling.github.io/fruehpost/

## 10. Neujahrsausgabe (nur Freitag, 1. Jänner 2027)

Gilt nur für die Ausgabe mit diesem Datum, gleich welche Nummer sie trägt. Danach ist dieser Abschnitt gegenstandslos. Sie ist die reguläre Ausgabe des Tages. Alle übrigen Regeln (Aufbau 4 · 3 · 3 · 2, Maße, Quellen, Forschung, Lektorat, Daten) gelten unverändert.

**Gestaltung, drei Abweichungen und keine weitere:**
1. Zwischen `</header>` und `<p class="greet"><b>Heute vor 100 Jahren</b>` steht der Inhalt von `ausgaben/kopf-neujahr.html` (Glücksschwein mit Kleeblatt und „Prosit Neujahr!“), unverändert übernommen. Er ist die einzige Ausnahme vom Verbot weiterer Symbole.
2. Der Fuß lautet „Ein gutes neues Jahr. Bis morgen um acht.“ statt „Einen schönen Freitag. …“.
3. `og:title` lautet „Wiener Frühpost · Neujahrsausgabe · 1. Jänner 2027“. In `data/ausgaben.json` beginnt `s` mit „Neujahrsausgabe“.

**Themen:** Große Nachrichten vom Morgen gehen immer vor. Bei gleichem Gewicht gewinnt das Neujahrsthema. Die folgenden Vorschläge am Morgen neu abrufen und prüfen, was nicht hält, ersetzen:
- **Heute vor 100 Jahren:** Am 1. Jänner 1927 erschien keine Zeitung. Aus Nr. 1 vom 3. Jänner 1927 (https://diglib.uibk.ac.at/download/pdf/3913735.pdf, Lokalteil, „Die Jahreswende brachte auch in Innsbruck …“): „In Innsbruck leeren sich die Silvesterlokale erst in der reifglitzernden Dämmerung des Neujahrsmorgens.“ Quelle: Innsbrucker Nachrichten, 3. Jänner 1927.
- **Welttheater:** Zuerst die Nachrichten der Nacht. Dazu passt: Nur 29 Prozent der Österreicher haben konkrete Vorsätze für 2027 (https://www.kosmo.at/neues-jahr-alte-gewohnheiten-warum-unsere-vorsaetze-so-oft-scheitern/), mit Forschungszeile Gesellschaft „Welche Vorsätze länger halten“ (Oscarsson u. a., PLOS ONE, 2020, https://pmc.ncbi.nlm.nih.gov/articles/PMC7725288: 58,9 Prozent Erfolg bei Zielen, etwas zu tun, 47,1 Prozent bei Zielen, etwas zu lassen, nach Selbstauskunft). Was sich mit 1. Jänner ändert, etwa steuerfreie Zuschläge nur noch für zehn Überstunden im Monat (https://www.oegb.at/themen/arbeitsmarkt/arbeitsmarktpolitik/was-sich-2027-fuer-arbeitnehmer-innen-aendert).
- **Wien:** Das erste Baby des Jahres oder die Bilanz der Silvesternacht (wien.ORF.at), falls schon gemeldet. Die U-Bahn fährt auch in der Nacht auf Samstag durch, der Eistraum am Rathausplatz hat ab 10 Uhr offen (beides https://wieninside.at/1-jaenner-in-wien/, möglichst mit einer zweiten Quelle).
- **Für Aug' und Ohr:** Neujahrskonzert, 11.15 Uhr, ORF 2 und auf der Leinwand am Stephansplatz, erstmals dirigiert von Tugan Sochijew, mit vier Werken, die dort noch nie erklangen (https://wien.orf.at/stories/3385430/, Stephansplatz: https://www.ots.at/presseaussendung/OTS_20261222_OTS0088/35-wiener-silvesterpfad-acht-plaetze-zwoelf-stunden-programm-und-walzer-zum-jahreswechsel). Dazu Hintergrund Geschichte: Das erste Konzert fand am 31. Dezember 1939 statt, der Erlös ging an das Kriegswinterhilfswerk (https://www.wienerphilharmoniker.at/en/newyearsconcert/tradition-and-history). Kunsthistorisches Museum, 10 bis 18 Uhr (https://www.khm.at/besuch). Beethovens Neunte, Konzerthaus, 19 Uhr (https://www.wien.info/de/aktuell/veranstaltungen/wiener-symphoniker-honeck-2-1128738). Das Neujahrskonzert nur hier, nicht auch unter Wien.
- **Fundstück (Freitag, Technik und Alltag):** Beim Öffnen einer Sektflasche schießt das Gas mit Überschall heraus und bildet Stoßwellen wie ein Raketentriebwerk (https://www.sciencenews.org/article/co2-champagne-bottles-shock-waves-mach-disk). Überschallschnell ist nur das Gas, nicht der Korken.
- **Wiener Wort:** das Reparaturseidl.
