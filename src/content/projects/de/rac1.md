---
title: RAC1
headline: "Eine Radio-Website, die erklärt, was gerade läuft"
summary: "Redesign-Konzept für den meistgehörten Radiosender Kataloniens: Live-Radio, das man versteht, eine Startseite, die leichter zu lesen ist, und eine eigene Version für alle, die zuhören."
client: "RAC1 (eigenes Konzept, ohne Auftrag)"
sector: "Radio und Medien"
year: "2026"
role: "Product Designer: Research, Strategie, UX und UI"
team: "Eigenes Konzept, mit Claude für Analyse und Prototyp"
duration: "Dezember 2026"
tools: [UX-Audit, Benchmark, HTML-Prototyp, Claude]
cover: onair
shot:
  src: /projects/rac1/result.webp
  alt: "Neu gestaltete Startseite von RAC1 auf dem Desktop: die laufende Sendung mit einer Audiowelle durch das Tagesprogramm, die Liste der heutigen Sendungen mit Dauer und die ersten Beiträge zu den Themen auf Sendung."
  note: "Unabhängiges Konzept. RAC1 und Grupo Godó haben es weder beauftragt noch geprüft. Beispielschlagzeilen."
fold: [3, 4, 8]
featured: false
order: 4.8
kind: side-project
discipline: [product, visual]
tldr:
  - "RAC1 ist der führende Radiosender in Katalonien, aber die Website konzentriert sich auf das Hören der Sendungen und passende Informationen, obwohl sie dynamischer, klarer und persönlicher sein könnte."
  - "Ich habe die Startseite vermessen, elf Radiosender verglichen und die Website nach dem ausgerichtet, was das Publikum sucht: die laufende Sendung hören, leichter zu den Nachrichten kommen und nach der Anmeldung Informationen erhalten, die zu den eigenen Bedürfnissen passen. Der Vorschlag umfasst nur die responsive Website. Was funktioniert, würde ich später für die nativen Apps auf iOS und Android prüfen."
  - "Ein klickbarer Prototyp mit vier Seiten in zwei Grössen, sieben Momenten in der Morgensendung, sichtbarer Herkunft bei jedem Beitrag, einer Seite, die sich an jede Person anpasst, und einem Plan für die Einführung in Phasen. Mit Hörerinnen und Hörern ist er noch nicht getestet."
metrics:
  - value: "0 → 7"
    label: "benannte Momente in der Live-Sendung"
    method: "Heute hat der Balken des Players keine Marken. Im Prototyp ist El món a RAC1 in sieben Abschnitte mit Uhrzeit und Titel geteilt"
  - value: "0 → 100%"
    label: "der Beiträge von La Vanguardia zeigen ihre Herkunft auf der Startseite"
    method: "Audit vom 29. Dezember 2026: 16 von 55 Beiträgen stammten von der Zeitung, keiner sagte es auf der Startseite. Im Prototyp sagen es alle"
  - value: "38 → 6"
    label: "Links im Hauptmenü"
    method: "Gezählt auf rac1.cat und im Prototyp"
  - value: "4,0 → 5,2"
    label: "Kontrast von Text auf Rot"
    method: "Berechnet mit der WCAG-Formel. Stufe AA verlangt 4,5 für kleinen Text"
links:
  - label: "Prototyp öffnen"
    href: https://campecha.com/prototypes/rac1/
  - label: "Aktuelle Website von RAC1"
    href: https://www.rac1.cat/
---

## Auf einen Blick

<dl class="glance">
<div><dt>Produkt</dt><dd>Die responsive Website von RAC1: Startseite, Live-Seite, Artikel und persönliche Seite. Die nativen Apps gehören nicht zu diesem Vorschlag.</dd></div>
<div><dt>Für wen</dt><dd>Menschen, die spät in eine Sendung einsteigen, die lesen, während das Radio läuft, oder die über einen Link kommen.</dd></div>
<div><dt>Was bleibt</dt><dd>Ein Player, der schon funktioniert, die Werbung, die die Website finanziert, und die Beiträge von La Vanguardia.</dd></div>
</dl>

## Das Problem

RAC1 ist der führende Radiosender in Katalonien, mit 1’086’000 Hörerinnen und Hörern pro Tag. Die Website ist vor allem für zwei Dinge gedacht: die Sendungen live hören und Informationen dazu nachschlagen.

Bei der genauen Analyse habe ich gesehen, dass sie viel mehr sein kann: eine zugänglichere und relevantere Plattform, auf der man sich anmeldet, Teil von RAC1 wird und mit den eigenen Sendungen und Themen eine eigene Version der Website schafft.

Es gibt Spielraum und eine Grundlage. Bei Podcasts liegt RAC1 [auf Platz drei](https://www.cac.cat/sites/default/files/2026-09/BIAC34_CA.pdf). Die App hat schon einen persönlichen Bereich, [«El meu RAC1»](https://apps.apple.com/us/app/id413261937), für Downloads und gespeicherte Podcasts. Und bei 3Cat, der Gruppe von Catalunya Ràdio, kann man sich schon [registrieren](https://www.3cat.cat/avis-legal/privacitat/registre/), um ein personalisiertes Angebot zu erhalten.

### Die Aufgabe

> Aus einer Website zum Radiohören ein eigenes RAC1 für jede Person machen.

- **Dynamischer.** Der Inhalt ändert sich mit dem, was läuft, mit der Tageszeit und mit dem, was jede Person verfolgt.
- **Klarer.** Eine Struktur mit Ebenen, die zeigt, was wichtig ist, wer es erzählt und ob man es liest oder hört.
- **Persönlicher.** Die Anmeldung lohnt sich, weil man fortsetzen, speichern und auswählen kann.

### Die Startseite, von der ich ausgehe

Zuerst habe ich die Website mit den Augen einer Person betrachtet, die spät einsteigt. Der Player ist gut: Er läuft beim Seitenwechsel weiter, geht eine Stunde zurück und kehrt mit einem Knopf zum Live-Signal zurück. Die Hürden liegen in allem, was ihn umgibt.

<figure class="annotated" aria-label="Aktuelle Startseite von RAC1 mit fünf markierten Problemen"><div class="ann-img"><div class="ann-box"><img src="/projects/rac1/before.webp" alt="Schematische Nachbildung der aktuellen Startseite von RAC1: rote Kopfzeile mit Player, schwarzes Menü, eine Anzeige von 970 mal 250 und ein Raster von Beiträgen mit gleich grossen Schlagzeilen." loading="lazy" /><span class="ann-n" style="left:52%;top:14.5%">1</span><span class="ann-n" style="left:62%;top:9.2%">2</span><span class="ann-n" style="left:86%;top:38%">3</span><span class="ann-n" style="left:33.5%;top:69.5%">4</span><span class="ann-n" style="left:64.5%;top:94%">5</span></div></div><ol class="ann-list"><li><strong>Ein Balken ohne Marken</strong> Man kann eine Stunde zurückgehen, aber nichts zeigt, wo das Interview beginnt. Man sucht blind.</li><li><strong>Text unter dem Mindestkontrast</strong> Die nächste Sendung steht in Schwarz auf Rot, mit 13 Pixeln. Das ergibt 4,0 zu 1, WCAG AA verlangt 4,5.</li><li><strong>Werbung vor den Nachrichten</strong> 250 Pixel Werbung trennen das Live-Programm von der ersten Schlagzeile.</li><li><strong>Alles wiegt gleich viel</strong> 44 von 55 Schlagzeilen sind 21 Pixel gross. Die Nachricht des Tages und eine Randnotiz sehen gleich aus.</li><li><strong>La Vanguardia fehlt</strong> 16 Beiträge stammen von der Zeitung. Auf der Startseite steht das nirgends, und bei 11 davon folgt der Hinweis erst am Ende des Textes.</li></ol></figure>

*Massstäbliche Nachbildung nach eigenen Messungen, ohne die echten Fotos und Schlagzeilen.*

## Was ich vor dem Entwurf gemessen habe

Ich habe keinen Zugang zu den Analytics von RAC1, also begann ich mit dem, was sich von aussen messen lässt. Am 29. Dezember 2026 ging ich die ganze Startseite durch, ordnete die 55 Beiträge ein und notierte Grösse, Herkunft und ob es Audio gab.

<figure class="chart"><p class="chart-title">Die aktuelle Startseite, von Anfang bis Ende</p><div class="chart-scroll" tabindex="0"><svg class="chart-svg" viewBox="0 0 1000 232" role="img" aria-label="Massstäbliche Karte der aktuellen Startseite, von oben nach unten von links nach rechts gelesen: 16 Punkte markieren Beiträge von La Vanguardia, fast alle in der zweiten Hälfte, und 8 Beiträge mit Audio oder Video." style="min-width:680px"><rect x="0.0" y="30" width="16.9" height="54" rx="2" fill="#DA0813"/><rect x="18.4" y="30" width="7.9" height="54" rx="2" fill="#5a6570"/><rect x="27.8" y="30" width="20.6" height="54" rx="2" fill="#8f9aa5"/><rect x="51.2" y="30" width="274.7" height="54" rx="2" fill="#3a4652"/><rect x="334.0" y="30" width="70.4" height="54" rx="2" fill="#2b353f"/><rect x="407.6" y="30" width="34.4" height="54" rx="2" fill="#2b353f"/><rect x="443.5" y="30" width="65.3" height="54" rx="2" fill="#3a4652"/><rect x="510.3" y="30" width="65.3" height="54" rx="2" fill="#3a4652"/><rect x="577.2" y="30" width="36.2" height="54" rx="2" fill="#3a4652"/><rect x="614.9" y="30" width="94.5" height="54" rx="2" fill="#3a4652"/><rect x="710.9" y="30" width="94.5" height="54" rx="2" fill="#3a4652"/><rect x="806.9" y="30" width="94.5" height="54" rx="2" fill="#3a4652"/><rect x="902.9" y="30" width="36.2" height="54" rx="2" fill="#3a4652"/><rect x="940.6" y="30" width="34.4" height="54" rx="2" fill="#3a4652"/><text x="0" y="20" class="ax" text-anchor="start">Live</text><path d="M38 90v8" stroke="#8f9aa5"/><text x="28" y="110" class="ax" text-anchor="start">Anzeige, 250 px</text><path d="M51.2 26v-5H327.4v5" fill="none" stroke="#8f9aa5"/><text x="189.30150309460655" y="16" class="ax" text-anchor="middle">Hauptblock: 20 Beiträge, eine Grösse</text><path d="M614.9 26v-5H902.9v5" fill="none" stroke="#8f9aa5"/><text x="758.8859416445624" y="16" class="ax" text-anchor="middle">Lifestyle</text><line x1="0" x2="1000" y1="160" y2="160" class="grid"/><line x1="0" x2="1000" y1="222" y2="222" class="grid"/><text x="0" y="138" class="val">Beiträge von La Vanguardia: 16 von 55</text><circle cx="203.1" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="559.8" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="627.8" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="664.3" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="664.3" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="693.5" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="695.7" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="760.3" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="760.3" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="789.5" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="789.5" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="818.2" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="856.3" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="858.5" cy="142" r="4.200" fill="#7fb0ee"/><circle cx="887.7" cy="152" r="4.200" fill="#7fb0ee"/><circle cx="887.7" cy="142" r="4.200" fill="#7fb0ee"/><text x="0" y="192" class="val">Beiträge mit Audio oder Video: 8 von 55</text><circle cx="51.2" cy="214" r="4.200" fill="var(--accent)"/><circle cx="66.4" cy="214" r="4.200" fill="var(--accent)"/><circle cx="530.6" cy="214" r="4.200" fill="var(--accent)"/><circle cx="858.5" cy="214" r="4.200" fill="var(--accent)"/><circle cx="885.5" cy="214" r="4.200" fill="var(--accent)"/><circle cx="912.7" cy="214" r="4.200" fill="var(--accent)"/><circle cx="912.7" cy="204" r="4.200" fill="var(--accent)"/><circle cx="950.4" cy="214" r="4.200" fill="var(--accent)"/></svg></div><figcaption>Jeder Punkt ist ein Beitrag, auf der Höhe, auf der er erscheint. Eigene Messung auf rac1.cat bei 1024 × 768 px, 29. Dezember 2026.</figcaption></figure>

- Die Startseite ist auf dem Desktop **14,7 Bildschirme** lang, auf dem Handy **29,6**.
- In den drei Lifestyle-Rubriken stammen **14 von 18** Beiträgen von La Vanguardia.
- Nur **8 von 55** Beiträgen tragen ein Symbol für Audio oder Video, und das bei einem Radiosender.
- Auf dem Handy **verschwindet** das Live-Programm, sobald man nach unten scrollt.

### Elf Radiosender und eine Lücke

Ich habe verglichen, wie elf Sender mit dem Live-Programm umgehen. Sieben Websites habe ich besucht, vier weitere über veröffentlichte Quellen dokumentiert. Vier Muster habe ich mitgenommen, und keine der besuchten Websites vereint sie alle.

| Muster | Wer macht es | Was ich mitnehme |
| --- | --- | --- |
| Live-Radio immer sichtbar | COPE, LBC, NPR | Eine feste Leiste, überall an derselben Stelle |
| Momente im Live-Programm | Audacy | Kapitel mit Titel statt eines Balkens ohne Marken |
| Audio neben der Schlagzeile | NPR, WNYC | Hören, ohne die Startseite zu verlassen |
| Herkunft und Format sichtbar | WNYC mit Gothamist | Wer erzählt, und ob man liest oder hört |

WNYC und Gothamist sind die nächste Referenz: ein Radiosender und eine digitale Zeitung derselben Gruppe, die sich eine Startseite teilen, jeweils unter eigenem Namen.

## Für wen, und was sich zeigen muss

Noch ohne Interviews arbeitete ich mit Proto-Personas. Das sind begründete Annahmen, die man prüfen muss, keine Profile aus der Forschung.

<div class="patterns" role="group" aria-label="Drei Proto-Personas"><div><p class="pt-h">Marta, 43</p><ul><li>Beginnt im Auto und hört im Büro mit Kopfhörern weiter.</li><li>Will das Interview dort fortsetzen, wo sie aufgehört hat.</li><li>Zurückgehen, ohne zu wissen, was kommt, hält sie ab.</li></ul></div><div><p class="pt-h">Ramon, 61</p><ul><li>Liest auf dem Tablet, während das Radio läuft.</li><li>Will wissen, was wichtig ist und wer es geschrieben hat.</li><li>Gleiche Schlagzeilen und eine sehr lange Seite bremsen ihn.</li></ul></div><div><p class="pt-h">Laia, 24</p><ul><li>Kommt über Google oder soziale Medien, liest einen Beitrag und geht.</li><li>Will es schnell verstehen, lesend oder hörend.</li><li>Merkt nicht, dass hinter dem Beitrag ein Radiosender steht.</li></ul></div></div>

### Der Moment, der entscheidet

<ol class="jd"><li><strong>8.15</strong><span>Marta hört im Auto, dass um neun ein Interview kommt.</span></li><li><strong>8.40</strong><span>Sie kommt zur Arbeit und öffnet die Website.</span></li><li><strong>9.40</strong><span>Sie will das Interview hören, sucht blind und gibt auf.</span></li><li class="opt"><strong>10.00</strong><span>Sie liest zum Thema und weiss nicht, ob es von RAC1 oder der Zeitung ist.</span></li><li class="opt"><strong>10.30</strong><span>Sie will ihrer Schwester einen Ausschnitt schicken.</span></li><li class="opt"><strong>Morgen</strong><span>Sie kommt wieder, und die Website weiss nichts mehr.</span></li></ol>

Um 9.40 Uhr gibt es das Interview, und auch die Funktion zum Zurückgehen. Trotzdem findet Marta es nicht. Diesen Fehler muss das Redesign zuerst lösen.

### Fünf Hypothesen

- **Das Live-Programm hat benannte Momente.** Messgrösse: Zeit und Erfolg bei der Suche nach einem Interview.
- **Der Player verschwindet nie.** Messgrösse: Seitenaufrufe in Sitzungen mit laufendem Audio.
- **Die Herkunft ist vor dem Öffnen sichtbar.** Messgrösse: richtige Antworten im Fünf-Sekunden-Test zur Autorschaft.
- **Die Startseite hat drei Ebenen.** Messgrössen: erster Klick und Scrolltiefe.
- **Alle wählen ihre Themen und Sendungen.** Messgrössen: wiederkehrende Besuche und vollständige Profile.

## Zwei Richtungen, eine Entscheidung

Bevor ich ins Detail ging, verglich ich zwei Ansätze mit denselben Bausteinen.

<div class="compare compare--wide">
  <figure>
    <span class="tag">Richtung A: Live zuerst</span>
    <img src="/projects/rac1/wireframe-a.webp" alt="Wireframe der Richtung A: Die laufende Sendung füllt den Kopfbereich mit der Liste ihrer Momente, darunter Beiträge zum Thema auf Sendung." loading="lazy" />
    <figcaption class="compare-note">Die Startseite beginnt mit dem, was jetzt läuft.</figcaption>
  </figure>
  <figure>
    <span class="tag">Richtung B: eine Startseite zum Hören</span>
    <img src="/projects/rac1/wireframe-b.webp" alt="Wireframe der Richtung B: eine rote Leiste mit dem Live-Programm und eine Nachrichtenseite, auf der jedes Thema ein Audio von RAC1 und einen Text von La Vanguardia hat." loading="lazy" />
    <figcaption class="compare-note">Die Startseite beginnt mit Nachrichten, und jede lässt sich hören.</figcaption>
  </figure>
</div>

| Variante | A: Live zuerst | B: eine Startseite zum Hören |
| --- | --- | --- |
| Ansatz | Das Live-Publikum bleibt länger | Wer zum Lesen kommt, beginnt zu hören |
| Wer am meisten gewinnt | Marta | Laia und Ramon |
| Arbeit der Redaktion | Momente benennen | Audio und Text pro Thema verbinden |
| Risiko | Nachrichten beginnen weiter unten | Live-Radio verliert die Hauptrolle |

Ich habe mich für A entschieden. Live-Radio kann nur RAC1 bieten, und die Momente lösen den schlimmsten Punkt auf Martas Weg. Aus B habe ich zwei Ideen übernommen: Audio direkt unter der Schlagzeile und ein Text von La Vanguardia in jedem Beitrag.

### Meine Meinung geändert

In der ersten Version listete die Startseite die Momente der laufenden Sendung auf. Beim Überprüfen ersetzte ich sie durch die Sendungen des Tages mit ihrer Dauer. Auf der Startseite entscheidet man, **was** man hört. **Wo** man einsteigt, entscheidet man auf der Live-Seite.

<div class="compare compare--wide">
  <figure>
    <span class="tag">Wireframe nach der Überprüfung</span>
    <img src="/projects/rac1/iteration-wireframe.webp" alt="Überarbeitetes Wireframe der Startseite: die laufende Sendung mit einer Liste der acht Programmblöcke und ihrer Gesamtdauer." loading="lazy" />
    <figcaption class="compare-note">Die heutigen Sendungen ersetzen die Momente.</figcaption>
  </figure>
  <figure>
    <span class="tag tag--new">Finales Design</span>
    <img src="/projects/rac1/iteration-final.webp" alt="Finales Design desselben Bereichs: der Name der Sendung in grosser Schrift, die Liste der Sendungen und eine Audiowelle durch das Tagesprogramm." loading="lazy" />
    <figcaption class="compare-note">Aus dem Balken wird eine Welle durch das Programm.</figcaption>
  </figure>
</div>

## Das Redesign

<figure class="devices"><div class="dev-d"><p class="dev-l">Desktop</p><img src="/projects/rac1/home-desktop.webp" alt="Neue Startseite auf dem Desktop: Live-Sendung, Karussell mit den Themen auf Sendung, Hauptbeitrag, zwei weitere, Minute für Minute und mehr Nachrichten, mit Werbespalten auf beiden Seiten." loading="lazy" /></div><div class="dev-m"><p class="dev-l">Mobile</p><img src="/projects/rac1/home-mobile.webp" alt="Dieselbe Startseite auf dem Handy, mit Live-Sendung, Programmliste, Karussell und Nachrichten in einer Spalte." loading="lazy" /></div><figcaption>Dieselbe Reihenfolge in beiden Grössen: was läuft, worüber gesprochen wird und was passiert ist. Auf dem Handy bleibt der Player unten fixiert.</figcaption></figure>

Sie können es im [funktionierenden Prototyp](https://campecha.com/prototypes/rac1/) selbst ausprobieren: die vier Seiten in beiden Grössen, mit Player, Momenten, Karussells und Profil. Er zeigt auch, welche Sendung gerade läuft, nach dem echten Programm.

### Die Startseite: zuerst, was läuft, dann, was passiert

- **Eine Welle statt eines Balkens.** Sie zieht sich durch das Tagesprogramm. Der weisse Teil ist schon gelaufen, und jeder Abschnitt führt zu seiner Sendung.
- **Von der Sendung zum Text.** Ein Karussell mit zwölf Karten sammelt, worüber auf Sendung gesprochen wird, mit Audioausschnitt oder Text zu jedem Thema.
- **Drei Ebenen.** Ein Hauptbeitrag, zwei weitere und achtzehn kleine Schlagzeilen, je sechs auf einmal. Die Grösse zeigt wieder, was wichtig ist.
- **Minut a minut mit eigener Identität.** Diesen Inhalt hat nur ein Radiosender. Deshalb trägt er auf allen Seiten die rote Kopfzeile und das Antennensymbol.

### Die Live-Seite: Momente, Transkript und Stimmen

<figure class="annotated" aria-label="Die Live-Seite mit fünf markierten Entscheidungen"><div class="ann-img"><div class="ann-box"><img src="/projects/rac1/live.webp" alt="Live-Seite mit einer Diskussion über Mietpreise: Audiosteuerung, eine Welle mit sieben Momenten samt Uhrzeit und Titel sowie das geöffnete Transkript mit dem hervorgehobenen aktuellen Satz." loading="lazy" /><span class="ann-n" style="left:56.7%;top:51.5%">1</span><span class="ann-n" style="left:31.8%;top:37.6%">2</span><span class="ann-n" style="left:31.8%;top:46.2%">3</span><span class="ann-n" style="left:64.5%;top:46.2%">4</span><span class="ann-n" style="left:94%;top:94.5%">5</span></div></div><ol class="ann-list"><li><strong>Benannte Momente</strong> Die Sendung ist in Abschnitte mit Uhrzeit und Titel geteilt. Marta erreicht das Interview des Tages mit einem Klick.</li><li><strong>Zurück und weiter</strong> Sie springen von Moment zu Moment. Die 15 Sekunden bleiben für die Feinabstimmung.</li><li><strong>Man weiss immer, wo man ist</strong> Der Knopf sagt, ob man live ist oder zurückkehren kann, und der feste Player wiederholt es.</li><li><strong>Transkript gut sichtbar</strong> Mit dem Untertitelsymbol, neben der Steuerung und nicht in einem Menü versteckt.</li><li><strong>Der aktuelle Satz ist markiert</strong> Der Text folgt dem Audio und nennt, wer spricht. Das hilft allen, die nicht hören oder den Ton nicht einschalten können.</li></ol></figure>

![Bereich mit den Gästen der Gesprächsrunde: sechs Personen mit Fachgebiet und Runde, rechts das Profil einer Person mit zwei Wortmeldungen von heute.](/projects/rac1/voices.webp "Wer spricht und was gesagt wurde. Jeder Gast hat ein Profil mit Sendetagen und Wortmeldungen zum Anhören. Erfundene Namen.")

### Eine Karte, die vier Fragen beantwortet

<figure class="anatomy"><div class="anatomy-screen"><img src="/projects/rac1/cards.webp" alt="Drei Karten: ein Interview von RAC1, eine Presseschau von RAC1 und eine Reportage von La Vanguardia, mit Herkunft, Thema, Schlagzeile und Aktion." loading="lazy" /><span class="pin" style="left:14.5%;top:56.2%">1</span><span class="pin" style="left:25%;top:56.2%">2</span><span class="pin" style="left:52.6%;top:13.6%">3</span><span class="pin" style="left:58.5%;top:86.9%">4</span></div><ol class="anatomy-legend"><li><strong>Wer erzählt es?</strong> Rot für RAC1, Blau für La Vanguardia, immer mit ausgeschriebenem Namen.</li><li><strong>Worum geht es?</strong> Ein Etikett pro Thema, mit eigener Farbe, überall an derselben Stelle.</li><li><strong>Will ich es speichern?</strong> Favoriten und weitere Optionen liegen auf dem Bild, durchscheinend, bis man sie nutzt.</li><li><strong>Hören oder lesen?</strong> Audio ist ein Knopf, der sich rot füllt. Ein Text nennt die Minuten und sieht nicht wie ein Knopf aus.</li></ol></figure>

### La Vanguardia, mit Namen und am richtigen Ort

![Blauer Block von La Vanguardia auf der Startseite: eine grosse Reportage und sechs Schlagzeilen mit Rubrik und Thema sowie ein Knopf zur Website der Zeitung.](/projects/rac1/vanguardia.webp "Ein eigener Block auf der Startseite. Reportagen, die heute auf drei Rubriken verteilt sind, kommen zusammen, sind gezeichnet und führen zur Zeitung.")

![Beitrag von RAC1 über Schneefall: Schlagzeile, Player mit dem Ausschnitt zur Prognose, Text und in der Mitte eine Leseempfehlung von La Vanguardia in einem blauen Kasten.](/projects/rac1/story.webp "Im Beitrag steht das Audio direkt unter der Schlagzeile, und der Text von La Vanguardia erscheint dort, wo das Interesse schon da ist. Beispieltext.")

### Eine Seite, die sich mit jeder Person ändert

Die persönliche Seite merkt sich, wo jemand aufgehört hat, welchen Themen sie oder er folgt und welche Sendungen dazugehören. Sie ändert sich auch mit der Tageszeit: Am Morgen kommt zuerst, was man hört, am Abend, was man liest.

<div class="compare compare--wide">
  <figure>
    <span class="tag">Am Morgen</span>
    <img src="/projects/rac1/profile-morning.webp" alt="Martas persönliche Seite am Morgen: Die ersten drei Karten sind Audios von RAC1." loading="lazy" />
    <figcaption class="compare-note">Zuerst Audio, zum Hören unterwegs.</figcaption>
  </figure>
  <figure>
    <span class="tag tag--new">Am Abend</span>
    <img src="/projects/rac1/profile-night.webp" alt="Dieselbe Seite am Abend: Die ersten drei Karten sind Texte von La Vanguardia." loading="lazy" />
    <figcaption class="compare-note">Zuerst Lesen, mit denselben Themen.</figcaption>
  </figure>
</div>

## Entscheidungen und was sie gekostet haben

**1. Sendungen auf der Startseite, Momente auf der Live-Seite.** Jede Seite beantwortet eine einzige Frage.

*Was ich aufgab:* Das Interview mit einem einzigen Klick ab der Startseite. *Was ich gewann:* Eine Startseite, die auch allen dient, die diese Sendung nicht hören.

**2. Die Werbespalten bleiben.** Die Anzeigen am Rand stehen weiterhin auf allen Seiten, und das grosse Format rückt unter den ersten Nachrichtenblock.

*Was ich aufgab:* 360 Pixel Breite auf grossen Bildschirmen. *Was ich gewann:* Über dem ersten Beitrag steht keine Anzeige mehr, und kein Format geht verloren.

**3. La Vanguardia in einem eigenen Block und im Beitrag.** Oben auf der Startseite wird nichts vermischt.

*Was ich aufgab:* Präsenz der Zeitung im oberen Bereich. *Was ich gewann:* Man weiss immer, wer schreibt, und RAC1 behält die eigene Stimme.

**4. Eine Farbe für die Herkunft, eine andere für das Thema.** Rot und Blau sind reserviert. Die sieben Themen nutzen helle Töne mit dunklem Text.

*Was ich aufgab:* Eine ruhigere Startseite, und die Regel braucht Pflege. *Was ich gewann:* Zwei Fragen sind beantwortet, bevor man den Beitrag öffnet.

**5. Nur zwei Pflichtfelder im Profil.** Name und E-Mail. Ein Kreis zeigt, was noch fehlt, ohne etwas zu sperren.

*Was ich aufgab:* Daten für Empfehlungen ab dem ersten Tag. *Was ich gewann:* Weniger Hürden und weniger persönliche Daten, die man schützen muss.

## Ein System hinter den Screens

Zwei typografische Stimmen ordnen die Website. **Archivo**, breit und kräftig, steht für alles, was man hört: Sendungen, Abschnitte und Steuerung. **Source Serif 4** steht für alles, was man liest. Noch vor dem ersten Wort weiss man, auf welcher Seite man ist.

| Farbe | Bedeutung | Kontrast |
| --- | --- | --- |
| Rot RAC1 `#DA0813` | Auf Sendung, mit weissem Text darauf | 5,2 zu 1 |
| Textrot `#B0060F` | Herkunft RAC1 und Audioaktionen | 7,3 zu 1 |
| Blau `#1B4F8C` | Herkunft La Vanguardia | 8,3 zu 1 |
| Sieben Thementöne | Wohnen, Wetter, Mobilität, Gesundheit, Sport, Menschen und Aktuelles | 7,2 bis 8,9 zu 1 |

![Raster aus achtzehn flachen Illustrationen nach Themen: Wohnen in Violett, Wetter in Blaugrün, Mobilität in Orange, Gesundheit in Grün und Sport in Limettengrün.](/projects/rac1/illustrations.webp "Eine Illustrationssprache pro Thema. In der Produktion stünden hier Fotos der Redaktion, die Illustration bliebe für Beiträge ohne Bild.")

![Fünf Versionen des festen Players: live, zeitversetzt, pausiert, offline und mit dem Ausschnitt eines Beitrags.](/projects/rac1/player-states.webp "Die fünf Zustände des Players. Bricht die Verbindung ab, merkt er sich die Stelle und sagt es.")

Barrierefreiheit gehört zum System: Transkript neben der Steuerung, Knöpfe mit mindestens 44 Pixeln, Herkunft und Status immer als Text und nie nur über Farbe, und keine Animation für alle, die sie ausgeschaltet haben.

## Womit ich anfangen würde

Viele Daten sind schon da. Es braucht keine neuen Inhalte. Man muss nur kennzeichnen und verbinden, was RAC1 jeden Tag produziert.

| Phase | Was kommt | Was es schon gibt | Was noch offen ist |
| --- | --- | --- | --- |
| 1. Herkunft | Etikett auf der Startseite und unter der Schlagzeile | Die Adresse jedes Beitrags unterscheidet die der Zeitung schon | Etikett und Link mit La Vanguardia vereinbaren |
| 2. Momente | Benannte Abschnitte im heutigen Player, nur in El món a RAC1 | «Minut a minut» veröffentlicht Ausschnitte mit Uhrzeit und Thema | Wer sie während der Sendung benennt |
| 3. Startseite | Drei Ebenen und Werbung an neuer Stelle | Die Beiträge haben schon Rubriken | Ein Test mit einem Teil des Traffics |
| 4. Stimmen | Transkript und Profile der Gäste | Die Ausschnitte sind schon Audiodateien | Qualität auf Katalanisch, Kontrolle und Einwilligung jeder Person |
| 5. Profil | Persönliche Seite auf der Website | Die App hat schon «El meu RAC1» | Ein gemeinsames Konto und eine klare Einwilligung |

Ich beginne mit der Herkunft, weil sie wenig kostet und das Vertrauen betrifft. Danach kommen die Momente, weil sie die wichtigste Hypothese im heutigen Player prüfen, ohne auf das ganze Redesign zu warten. Das Profil kommt am Schluss, obwohl es das Ziel ist: Damit alle ihre eigene Version bekommen, braucht zuerst jeder Inhalt Herkunft, Thema und Moment.

Die Apps kämen später. Mit den Erkenntnissen aus der Website würde ich prüfen, welche Verbesserungen auf iOS und Android sinnvoll sind, wo der Nutzungskontext ein anderer ist.

**Woran ich den Erfolg erkennen würde.** Die wichtigste Kennzahl wären Besuche, in denen etwas gehört wird. Dazu kämen die Zeit, bis man einen Abschnitt findet, und die Klicks zum Original. Zwei Grenzen würde ich beobachten: Werbeeinnahmen pro Besuch und Ladezeit. Zielwerte setze ich keine, denn ohne die Ausgangsdaten von RAC1 wären sie erfunden.

## Was ich noch nicht weiss

- **Ob sich Menschen anmelden würden.** Davon hängt die Aufgabe ab, und ich habe keine Daten dazu. Zuerst würde ich testen, ob Speichern und Fortsetzen Grund genug sind.
- **Ob Menschen nach Momenten suchen.** Vielleicht reicht es vielen, zum Live-Signal zurückzukehren. Eine einfache Aufgabe würde es zeigen: das Interview von neun Uhr auf der heutigen Website und im Prototyp finden.
- **Ob die Redaktion sie live benennen kann.** Das ist neue Arbeit zur hektischsten Zeit. Wenn es nicht tragbar ist, müsste man vom Transkript ausgehen.
- **Ob der gemessene Tag normal war.** Das Audit deckt einen einzigen Tag zwischen Weihnachten und Silvester ab.

Beim nächsten Mal würde ich mit fünf Hörerinnen und Hörern sprechen, bevor ich etwas zeichne. Die Proto-Personas halfen mir, schnell zu entscheiden. Aber die erste Startseite lag genau dort falsch, wo ein Gespräch geholfen hätte: bei der Frage, was die Leute dort suchen.

*Quellen: EGM, dritte Welle 2026, [via comunicació21](https://comunicacio21.cat/noticies/rac1-es-mante-per-sobre-del-milio-doients-i-el-mon-a-rac1-bat-el-seu-record/), und Consell de l’Audiovisual de Catalunya, BIAC 34, für die Reichweiten. Programm von rac1.cat vom 29. Dezember 2026. Alle übrigen Zahlen sind eigene Messungen von diesem Tag.*
