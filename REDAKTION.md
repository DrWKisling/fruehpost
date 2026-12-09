# Wiener Frühpost – Redaktionsanleitung

Diese Datei ist die einzige verbindliche Anleitung für jede Ausgabe. Sie ersetzt alle älteren Regeln.

## Idee

Ein kurzer, eleganter Morgen-Newsletter „Über Wien & Welt“, herausgegeben von Dr. Wilfried Kisling. Er weckt Interesse und gibt die Hauptinformation; wer mehr will, tippt auf ↗. Er erzählt nicht nach.

- Leserinnen und Leser: neugierige, gebildete Menschen in Wien und anderswo, nicht nur Fachleute.
- Ton: wie ein belesener Freund im Kaffeehaus. Klar, ruhig, mit Wiener Charme. Keine persönlichen Anreden außer „Guten Morgen.“
- Sprache: Deutsch mit österreichischen Monatsnamen (Jänner). In „Über'n Tellerrand“ je ein Satz Englisch und Spanisch.

## Rhythmus

- Montag bis Freitag um 7:00 Uhr Wiener Zeit, Samstag und Sonntag um 8:00 Uhr. Die Frühpost erscheint jeden Tag.
- Nummern fortlaufend. Gibt es für das heutige Datum schon einen Eintrag in data/ausgaben.json, wird keine zweite Ausgabe erstellt.

## Sprache (genauso wichtig wie die Länge)

- Niveau einer guten Qualitätszeitung (Der Standard, NZZ, FAZ): flüssig und gut lesbar, aber mit Gewicht und präzisem Wortschatz. Weder Telegrammstil noch Kindersprache.
- Ganze Sätze, die man laut vorlesen könnte. Keine Füllwörter („also“, „ja“, „ganz“), keine Erklärsätze für Selbstverständliches.
- Die Einordnung darf pointiert sein: ein kluger Gedanke, kein Allgemeinplatz.
- Keine Strichpunkte, keine Ketten aus Doppelpunkten, keine Abkürzungen wie „Fr 11.12.“ oder „%“ im Fließtext (besser „am Freitag“, „Prozent“).
- Wer, was, wo zuerst. Ein Gedanke pro Satz. Lieber zwei kurze Sätze als ein gestauchter.
- Zahlen sparsam: nur die eine Zahl, die zählt.
- Fachbegriffe kurz erklären („die US-Notenbank“ statt nur „Fed“).

## Länge (wichtigste Regel)

- Pro Meldung ein, höchstens zwei kurze Sätze plus ↗-Link.
- Höchstens 3 Meldungen pro Rubrik; Kultur höchstens 3–4 Termine.
- „Einordnung“ höchstens zweimal pro Ausgabe, je ein bis zwei Sätze.
- Werktags etwa 500 Wörter, sonntags etwa 700.

## Aufbau werktags (Reihenfolge fest)

0. Kopf, „Guten Morgen.“ und **Der kleine Braune**: das Wichtigste in genau drei Sätzen.
1. **Was in Wien so rennt** · Stadt – 2–3 Stadtmeldungen, eine davon ein Tipp für heute (mit Uhrzeit).
2. **Für den Kaffeehaustisch** · Was passiert ist – 3 Meldungen aus Österreich, Europa und der Welt. Breite, kurz: *was* passiert ist.
3. **Das große Welttheater** · Die Geschichte dahinter – genau **eine** geopolitische Geschichte des Tages mit eigener Schlagzeile (h3), 3–4 Sätze: *warum* es passiert und was es bedeutet; optional eine Einordnung. Nie dieselbe Meldung wie in Rubrik 2.
4. **Was fürs Gemüt** · Zum Durchatmen – drei Elemente:
   - eine kleine Geschichte („Heute vor … Jahren“ oder Kurioses aus Geschichte, Kunst, Wissenschaft) mit ↗ zum Weiterlesen (z. B. Wikipedia),
   - **Das Tagesrätsel** (Logik, Mathe oder Geschichte, für alle lösbar) mit Auflösung zum Aufklappen,
   - **Das Wiener Wort** mit kurzer Erklärung und Beispielsatz.
5. **Was das Geld macht** · Wirtschaft – Kennzahlenleiste mit 4 Werten (US-Rendite 10 J., USD/JPY oder EUR/USD, S&P 500 oder DAX/ATX, EZB-Einlagensatz), dann 2–3 Meldungen.
6. **Für Aug' und Ohr** · Kunst & Kultur – 3–4 Termine in Wien (Uhrzeit, Ort), Film, Ausstellung oder Buch.
7. **Über'n Tellerrand** · in English, en español – je eine Meldung, der Satz in der Originalsprache.
8. **Aus dem Hörsaal** · Wissenschaft – 2 spannende neue Entdeckungen aus der internationalen Forschung (Nature, Science, große Universitäten), dazu 1 öffentliche Wissenschaftsveranstaltung in Wien (ÖAW, Universitäten, Wiener Vorlesungen). Allgemein verständlich, nicht fachlich eng.

## Aufbau samstags

Wie werktags, mit einem Unterschied: **Für Aug' und Ohr** heißt im Untertitel „Fürs Wochenende“ und bringt 3–4 Tipps für Samstag und Sonntag in Wien (Konzert, Ausstellung, Markt, Ausflug), jeweils mit Tag, Uhrzeit und Ort.

## Aufbau sonntags

Wie werktags, mit diesen Unterschieden:
- Rubrik 1 mit dem Wetter der kommenden Woche in einem Satz.
- Rubrik 2 als Wochenrückblick (Untertitel „Die Woche“).
- Rubrik 3 mit einem Long Read (großer Essay oder Reportage, Link).
- Nach dem Gemüt zusätzlich **Für kleine Forscher** · Zum Ausprobieren mit Kindern: ein einfaches Experiment oder Spiel und ein kindgerechter Fakt, mit Link.
- Vor dem Hörsaal zusätzlich **Gustostückerl** · Zwei Räder & Okkasionen: 1–2 echte, aktuelle Angebote (Preis, Händler, Link) für Kleidung oder Motorrad-/Vespa-Ausrüstung im klassischen Retro- und Café-Racer-Stil, etwa Held oder Biltwell. Lieber keins als ein beliebiges.

## Gestaltung

- Vorlagen: ausgaben/vorlage.html (werktags) und ausgaben/vorlage-sonntag.html (sonntags). Aufbau, Klassen und Reihenfolge exakt übernehmen; nur Inhalte, Nummer und Datum ändern. Stylesheet (fruehpost.css), Logo und Symbole (sprite.svg, fruehpost.js) werden eingebunden, nie kopiert oder verändert.
- Rubriken abwechselnd `<section class="sec">` und `<section class="sec band">`, beginnend ohne band.
- Rubrikenkopf: `<div class="kick"><div class="ttl"><span class="sh">Name</span><span class="sb tw">Untertitel</span></div><div class="tools">…</div></div>`.
- Symbole in `.tools`: Faktencheck `<a href="../#forschung" target="_top" aria-label="Faktencheck"><svg><use href="#i-check"/></svg></a>` nur, wenn es zu dieser Rubrik einen Faktencheck-Eintrag gibt; Quellen `<a href="../#quellen" target="_top" aria-label="Quellen"><svg><use href="#i-src"/></svg></a>` bei allen Nachrichtenrubriken.
- Jede Meldung endet mit `<a class="more" href="URL" target="_blank" rel="noopener" aria-label="Zum Artikel">↗</a>`.
- Einordnung: `<p class="why"><span class="lbl">Einordnung</span>Text</p>`.
- Kupferrot nur über das Stylesheet (Rubrikentitel, kleiner Brauner, Logo). Keine eigenen Farben, keine Kursive, keine zusätzlichen Kästen.
- Fuß: „Einen schönen [Wochentag]. Bis morgen um sieben.“ (freitags und samstags „Bis morgen um acht.“, sonntags „Bis Montag um sieben.“).

## Quellen

- Rangfolge: Primärquellen (Institutionen, Veranstalter, Zeitschriften) – Agenturen (Reuters, AP, AFP, APA, dpa) – Qualitätspresse (FT, Economist, NZZ, Standard, Presse, ORF, FAZ, SZ, El País) – Sekundärquellen nur als Hinweisgeber.
- Jede Zahl und jede Meldung durch eine abgerufene, aktuelle Quelle gedeckt. Nichts aus dem Gedächtnis.
- Alles in eigenen Worten. Zitate unter 15 Wörtern, höchstens eines pro Quelle.

## Daten (neue Einträge an den Anfang der Arrays; JSON mit Python laden und speichern, ensure_ascii=False, indent=1)

- data/ausgaben.json: `{"d":"JJJJ-MM-TT","nr":"X","t":"Titel der Welttheater-Geschichte","s":"Stichworte, mit · getrennt","f":"ausgaben/JJJJ-MM-TT.html"}`
- data/quellen.json, je verwendeter Quelle: `{"d","nr","rub":"Rubrikname","m":"Meldung in Stichworten","med":"Medium","tit":"Titel","u":"URL","typ":"Primär|Agentur|Presse|Sekundär","spr":"de|en|es"}`
- data/forschung.json, 2–4 Faktenchecks zu den großen Themen: `{"d","nr","rub":"Rubrikname","thema":"Themenfeld (bestehende wiederverwenden)","frage":"die Frage, die die Nachricht aufwirft","befund":"2–3 klare Sätze, was die Forschung herausgefunden hat","lit":[{"a":"Autoren","j":Jahr,"t":"Titel","z":"Zeitschrift/Verlag","u":"DOI- oder Verlagslink, sonst Google-Scholar-Suchlink"}]}`. Nur Literatur, deren Existenz per Suche bestätigt ist.

## Ablauf

1. Prüfen, ob es für heute schon eine Ausgabe gibt; wenn ja, beenden.
2. Letzte Ausgabe lesen (Wiederholungen vermeiden; angekündigte Termine nachverfolgen).
3. Für jede Rubrik aktuell recherchieren.
4. Ausgabe als ausgaben/JJJJ-MM-TT.html nach der passenden Vorlage schreiben.
5. Daten ergänzen, committen („Frühpost Nr. X“) und nach main pushen.
6. Kurze Benachrichtigung: „Die Frühpost ist da: [Titel]“ mit https://drwkisling.github.io/fruehpost/
