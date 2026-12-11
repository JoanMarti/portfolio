---
title: Strata Terminal
headline: "Ein Trading-Terminal, das teure Fehler stoppt"
summary: "Ein Konzept für ein professionelles Krypto-Trading-Terminal für die Schweiz: ein dichter Echtzeit-Arbeitsplatz, in dem jede Order in Worten sagt, was passieren wird, und die teuren Fehler prüft, bevor sie den Markt erreichen."
client: Strata (eigenes Konzept)
sector: "Krypto-Trading, Kapitalmärkte"
year: "2026"
role: "Product Designer und Prototyp-Entwicklung"
team: "Eigenes Konzept, gestaltet und gebaut mit Claude Code"
duration: "Dezember 2026"
tools: [Figma, HTML, CSS, JavaScript, Claude Code]
cover: terminal
shot:
  src: /projects/strata/strata-overview.webp
  alt: "Das Strata-Terminal auf dem Desktop: Kurschart mit einer offenen Order als Linie, Orderbuch mit Tiefenbalken und das Orderticket mit einem Satz, der beschreibt, was die Order tun wird."
  note: "Konzept-Prototyp mit simulierten Marktdaten. Strata ist eine fiktive Börse."
fold: [3, 6, 7, 8, 9]
featured: true
order: 5.5
kind: side-project
discipline: [product, visual]
tldr:
  - "Professionelle Trading-Oberflächen sind auf Tempo gebaut, und die teuren Fehler gleich mit: eine Null zu viel im Betrag, ein Limitpreis, der den Spread kreuzt und sofort ausgeführt wird, eine Richtung, die nur in Rot und Grün steht."
  - "Ich habe ein Terminal-Konzept für BTC/CHF gestaltet, in dem die Sicherheit im Orderticket liegt statt in einem Dialog: klare Sprache, abgestufte Prüfungen mit Korrektur per Klick und ein Komponentensystem für dichte Echtzeitdaten."
  - "Ein funktionierender Prototyp mit sieben Prüfungen vor dem Handel, zwei Dichten und einer Palette für Farbfehlsichtige, dazu ein Testplan mit den Messgrössen, die es belegen sollen. Mit Tradern ist es noch nicht getestet."
metrics:
  - value: "7"
    label: "Prüfungen vor dem Handel im Ticket"
    method: "Im Prototyp gezählt: Guthaben, Abstand zum Markt, Kreuzen des Spreads, Konflikte mit Post only, Markttiefe, Ordergrösse und Reserve"
  - value: "0"
    label: "Bestätigungsdialoge bis zur Order"
    method: "Warnungen erscheinen beim Tippen im Ticket; nur ein Preis 10% oder mehr vom Markt braucht ein zusätzliches Häkchen"
  - value: "2 × 2"
    label: "Dichten und Farbpaletten"
    method: "Kompakte und komfortable Zeilen; Grün und Rot oder Blau und Orange, immer mit Pfeilen und Vorzeichen"
links:
  - label: "Prototyp öffnen"
    href: https://campecha.com/prototypes/strata/
---

## Auf einen Blick

<dl class="glance">
<div><dt>Produkt</dt><dd>Ein Konzept für ein professionelles Spot-Trading-Terminal einer fiktiven Schweizer Börse, BTC/CHF, mit programmiertem Prototyp auf simulierten Daten. Noch nicht mit Tradern getestet.</dd></div>
<div><dt>Für wen</dt><dd>Aktive Trader, die mehrere Orders am Tag platzieren und das Vokabular kennen: Limit, Spread, Maker und Taker.</dd></div>
<div><dt>Meine Rolle</dt><dd>Problemdefinition, Recherche, Interaktions- und visuelles Design, das Komponentensystem und ein funktionierender Prototyp.</dd></div>
</dl>

## Das Problem

Auf einem Trading-Bildschirm ist der schnellste Weg auch der gefährlichste. Ein Fat-Finger-Fehler ist eine Order, die viel grösser als gewollt, für das falsche Instrument oder zum falschen Preis platziert wird, und er kann ein Unternehmen in Sekunden Millionen kosten. Börsen und Broker schützen im Backend bereits davor: Cboe zum Beispiel weist Limit-Orders zurück, die zu aggressiv durch den besten Geld- und Briefkurs gehen, mit Prozent- und Betragsgrenzen, die der Kunde festlegt.

Die Oberfläche bringt diesen Schutz selten zur Person, die tippt. Drei Muster wiederholen sich in professionellen Terminals:

- **Mechanik, die unsichtbar bleibt.** Ein Kauflimit über dem aktuellen Kurs, ohne Post only, kreuzt den Spread und wird sofort wie eine Market-Order ausgeführt, zur Taker-Gebühr. Die Regel steht in Hilfeseiten; das Ticket sagt es nicht beim Tippen.
- **Sicherheit, die nachträglich angeschraubt ist.** Nützliche Schutzfunktionen gibt es, etwa einen zweiten Klick für einige Sekunden sperren oder den Betrag nach einer Order zurücksetzen, aber sie stecken oft in Einstellungen, die standardmässig aus sind.
- **Richtung nur über Farbe.** Rot und Grün tragen Kauf und Verkauf, auf und ab, Gewinn und Verlust. Bei Menschen nordeuropäischer Herkunft hat etwa jeder zwölfte Mann eine Rot-Grün-Farbsehschwäche, und sie lesen denselben Bildschirm.

## Designprinzipien

1. **Tempo bleibt der Standard.** Kein Dialog zwischen Trader und normaler Order. Schutz erscheint nur, wenn die Order ungewöhnlich ist.
2. **In Worten sagen, was passiert.** Jede Order wird vor dem Platzieren als Satz wiederholt: «0,15 BTC zu höchstens 60’125 CHF kaufen. Sie wartet im Buch, bis sie ausgeführt wird.»
3. **Das Risiko abstufen.** Information, Warnung und Stopp sehen anders aus und verlangen unterschiedlich viel. Nur ein Stopp sperrt den Button.
4. **Korrigieren, nicht nur markieren.** Jede Warnung bietet die Korrektur daneben an: Post only setzen, das Maximum nutzen, den Preis verschieben.
5. **Nie nur Farbe.** Jede Richtung hat einen Pfeil und ein Vorzeichen, und die Palette lässt sich auf Blau und Orange umstellen.

## Entscheidungen und Abwägungen

**1. Prüfungen im Ticket statt eines Bestätigungsdialogs.**
*Preis:* Das Ticket wird höher, wenn etwas nicht stimmt, und das Layout bewegt sich. *Gewinn:* Der Trader sieht das Problem noch beim Tippen, dort, wo er es beheben kann, und eine normale Order braucht keinen zusätzlichen Klick.

**2. Ein harter Stopp erst ab 10% vom Markt.**
*Preis:* Eine Order zwischen 3% und 10% Abstand geht mit nur einer Warnung durch. *Gewinn:* Warnungen bleiben selten genug, um gelesen zu werden. Zwischen 3% und 10% erklärt das Ticket die Kosten in Franken; ab 10% setzt der Trader ein Häkchen bei «Ich verstehe», bevor der Button frei wird.

**3. Ein Klick ins Orderbuch füllt den Preis, er platziert nie eine Order.**
*Preis:* Ein Schritt mehr als die Ein-Klick-Leitern, die manche Desks bevorzugen. *Gewinn:* Das Buch bleibt sicher zum Erkunden. Die eigenen Orders sind im Buch markiert und im Chart eingezeichnet, damit sie zwischen anderen Kursstufen nie verloren gehen.

**4. Ein Komponentensystem mit zwei Dichten.**
*Preis:* Jede Komponente wird zweimal gestaltet und getestet, mit 22 und 28 Pixel hohen Zeilen. *Gewinn:* Dasselbe Terminal funktioniert für einen Trader mit vier Bildschirmen und für jemanden am Laptop, der grössere Ziele braucht, ohne ein separates Produkt.

## Das Orderticket

<div class="compare">
  <figure>
    <img src="/projects/strata/strata-risk.webp" alt="Das Orderticket mit einem Kauflimit 12% über dem besten Briefkurs: eine rote Stopp-Prüfung, eine gelbe Warnung, dass die Order den Spread kreuzt, und ein Bestätigungsfeld vor dem Button." loading="lazy" decoding="async" />
    <figcaption class="compare-note">Ein Preis 12% über dem Markt. Das Ticket sagt, was es in Franken kosten würde, und verlangt eine ausdrückliche Bestätigung.</figcaption>
  </figure>
  <figure>
    <img src="/projects/strata/strata-cross.webp" alt="Das Orderticket mit einem Kauflimit knapp über dem besten Briefkurs: eine gelbe Warnung, dass es sofort zur Taker-Gebühr ausgeführt wird, mit einem Button für Post only." loading="lazy" decoding="async" />
    <figcaption class="compare-note">Ein Limitpreis, der den Spread kreuzt. Ein Klick macht daraus Post only, und die Order wartet im Buch zur Maker-Gebühr.</figcaption>
  </figure>
</div>

Das Ticket behält die übliche Reihenfolge: Seite, Typ, Preis, Betrag, Optionen. Unter den Feldern kommen drei Dinge dazu.

- **Ein Satz.** Die Order in klaren Worten, mit Total und geschätzter Gebühr. Maker- und Taker-Gebühr wechseln je nach Situation, also sagt der Satz, welche gilt.
- **Prüfungen.** Guthaben, Abstand zum besten Kurs, Kreuzen des Spreads, Konflikte mit Post only, Markttiefe bei Market-Orders, ungewöhnliche Grösse und eine optionale Reserve. Jede Prüfung ist eine Zeile, mit Korrektur, wenn es eine gibt.
- **Nach dem Klick.** Der Button sperrt sich für 1,5 Sekunden und der Betrag wird zurückgesetzt, damit dieselbe Order nicht versehentlich zweimal geht. Eine Meldung bestätigt die Order, mit der Option, sie zu stornieren.

## Orderbuch und Chart

Das Orderbuch zeigt die Tiefe als Balken hinter jeder Stufe, gruppiert Preise von 1 bis 50 Franken und nennt den Spread in Franken und Prozent. Ein Klick auf eine Stufe füllt den Limitpreis und setzt den Fokus auf den Betrag, die nächste Entscheidung. Offene Orders erscheinen als Punkt im Buch und als beschriftete gestrichelte Linie im Chart.

## Ein System für dichte Daten

![Das Terminal in komfortabler Dichte mit der blau-orangen Palette und einer offenen Kauforder im Chart.](/projects/strata/strata-safe.webp "Dasselbe Terminal in komfortabler Dichte und in der Palette für Farbfehlsichtige. Die Richtung bleibt über Pfeile und Vorzeichen lesbar.")

- **Tabellenziffern** in jedem Preis und Betrag, damit Spalten bündig sind und Änderungen das Layout nicht verschieben.
- **Richtungs-Tokens** für auf und ab, mit Hintergründen für die Tiefenbalken. Ein Palettenwechsel ändert vier Tokens, nicht jede Komponente.
- **Zeilen-Tokens** mit 22 und 28 Pixeln steuern Buch, Tabellen und Abstände gemeinsam.
- **Status-Tokens** für Information, Warnung und Stopp, getrennt von der Richtung, damit eine Warnung nie mit einem Verkauf verwechselt wird.

## Auf dem Smartphone

<div class="compare">
  <figure>
    <img src="/projects/strata/strata-mobile.webp" alt="Das Terminal auf dem Smartphone: Tabs für Chart, Handel und Orders, mit dem Orderticket zuerst." loading="lazy" decoding="async" />
    <figcaption class="compare-note">Auf dem Smartphone kommt das Ticket zuerst, dann das Buch. Der Chart bekommt einen eigenen Tab, weil er auf kleinem Bildschirm Kontext ist, nicht die Aufgabe.</figcaption>
  </figure>
</div>

## Wie ich es testen würde

Das Konzept ist noch nicht mit Tradern getestet. Diesen Plan würde ich durchführen, bevor ich von einem Ergebnis spreche:

- **Moderierte Sessions** mit sechs bis acht aktiven Krypto-Tradern, die eine Reihe von Orders platzieren, darunter eine eingebaute Null zu viel und ein Limitpreis über dem Spread.
- **Messgrössen:** Fehler, die den Markt erreichen, Zeit für eine normale Order im Vergleich zu einem Referenz-Terminal, und wie oft jede Warnung übergangen wird.
- **Im Betrieb:** Orders, die innerhalb von zehn Sekunden storniert werden, als Signal für Fehler, und die Übergehungsrate pro Prüfung, um Prüfungen zu entfernen, die nur Lärm erzeugen.

## Was ich gelernt habe

Das Schwierigste waren nicht die Warnungen, sondern ihre Menge. Ein Terminal, das vor allem warnt, bringt Trader bei, es zu ignorieren; die meiste Arbeit ging in die Entscheidung, was still bleibt. Die Order als Satz zu schreiben, wurde ausserdem zum Designwerkzeug: Wenn der Satz holprig war, war es meist auch die Logik dahinter.
