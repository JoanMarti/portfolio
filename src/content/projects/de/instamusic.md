---
title: Instamusic
headline: Musik nach Stimmung
summary: Eine stimmungsbasierte Musik-App, die die Schleife «weil du X gehört hast» durchbricht, gebaut als Ebene über bestehenden Streamingdiensten.
client: Musiclist (Startup aus Barcelona)
sector: Musik für Endkunden
year: "2019"
role: Product Design Lead (verantwortete auch das Produktmanagement)
team: Gründer, Entwicklung und Design
duration: Drei Monate bis zum MVP
tools: [Figma, Hotjar, Google Analytics, Typeform, Guerrilla-Tests]
cover: mood
shot:
  src: /projects/instamusic/screens/home.webp
  alt: "Der Startscreen von Instamusic."
featured: false
order: 7
tldr:
  - Empfehlungssysteme stützen sich auf den Hörverlauf und liefern deshalb immer mehr vom Gleichen. Junge Hörerinnen und Hörer zwischen 15 und 25 wollten etwas Neues, das zum Moment passt.
  - Ich definierte das MVP, führte die Discovery durch und gestaltete und testete zwei Einstiege auf Basis von Spotify und Apple Music. Der eine nutzte ein optionales Selfie als spielerisches Stimmungssignal, der andere eine schnelle manuelle Auswahl der Stimmung.
  - Wir lieferten das MVP in drei Monaten und validierten es mit über 50 Personen in Barcelona. Der Selfie-Einstieg wirkte schneller, unterhaltsamer und «weniger wie immer derselbe Algorithmus».
metrics:
  - value: "3 Monate"
    label: von der Idee zum ausgelieferten MVP
  - value: "50+"
    label: Teilnehmende an Feldtests
    method: Guerrilla-Tests zu verschiedenen Tageszeiten in Barcelona
---

## Das Problem

2019 war Streaming Alltag und Empfehlungen waren ausgereift, aber alle funktionierten gleich: weil du X gehört hast. Jüngere Hörer, geprägt von TikTok und Instagram, entdeckten Musik nach Stimmung und Moment. Sie wollten Neues, ohne Filter einstellen zu müssen.

> Junge Hörer wollen schnell und mühelos Musik entdecken, die zu ihrer aktuellen Stimmung passt, ohne in derselben Algorithmus-Schleife festzustecken.

## Was ich tat

Als Product Design Lead verantwortete ich Produktdefinition und UX: Discovery-Plan, Rekrutierung für Interviews und Feldtests, Produkthypothesen, Umfang des MVP, Erfolgskennzahlen, Workshops und die Geschichte für Investoren.

**Discovery.** Hotjar und Google Analytics, um besonders gefragte Einstiege zu finden, eine verzweigte Umfrage mit Typeform, um Motivationen zu segmentieren, und Tiefeninterviews zum Frust über Wiederholungen und dazu, wie Menschen nach Neuem suchen. Die Erkenntnis: Es fehlte nicht an Empfehlungen, sondern an **Neuheit** und an **Bezug zum Moment**.

![Joan moderiert eine Fokusgruppe, Teilnehmende ordnen ausgedruckte Nutzerprofile mit Haftnotizen an der Wand](/projects/instamusic/focus-group.webp "Moderation einer Fokusgruppe: Die Teilnehmenden ordneten ausgedruckte Hörerprofile nach Stimmung und Moment, ihre Notizen an der Wand prägten die ersten Hypothesen.")

**Ideenfindung.** How-might-we-Fragen, Crazy 8s und eine Bewertung nach Wirkung und Aufwand führten zur zentralen Idee: ein optionales Selfie als spielerischer Stimmungscheck, der in Sekunden eine Auswahl an Empfehlungen liefert.

## Wichtige Entscheidungen

**Zwei Einstiege gegeneinander testen.** Variante A nutzte das Selfie, Variante B schnelle Stimmungs-Chips und Schieberegler. Wir testeten Tempo, Verständlichkeit, Spass im Vergleich zu Unbehagen, Erwartungen an die Einwilligung und die Bereitschaft, ein Streamingkonto zu verbinden.

Flow A, mit dem wir weitergingen, in vier Schritten:

<ol class="flow-steps" style="--start:0"><li><img src="/projects/instamusic/screens/home.webp" alt="Startseite mit grossem Kamera-Button und dem Titel Entdecke Musik mit deinen Fotos" loading="lazy" /><p><strong>Eine klare Aktion.</strong> Die Startseite ist eine einzige Einladung: Foto machen und Musik entdecken.</p></li><li><img src="/projects/instamusic/screens/camera.webp" alt="Kameraansicht mit einem Selfie" loading="lazy" /><p><strong>Ein spielerischer Stimmungscheck.</strong> Das Selfie erfasst mit einem Tipp, wie man sich gerade fühlt.</p></li><li><img src="/projects/instamusic/screens/photo.webp" alt="Fotovorschau mit Weiter-Button" loading="lazy" /><p><strong>Bestätigen, bevor etwas passiert.</strong> Die Person sieht das Foto und entscheidet, ob sie weitermacht.</p></li><li><img src="/projects/instamusic/screens/tags-selected.webp" alt="Erkannte Tags zu Stimmung, Genre und Kontext, teils ausgewählt, mit Button Playlist erstellen" loading="lazy" /><p><strong>Die Kontrolle bleibt beim Nutzer.</strong> Die App schlägt Tags zu Stimmung, Genre und Kontext vor; der Nutzer behält nur die passenden.</p></li></ol>

**Eine Ebene, kein Katalog.** Statt Musik zu lizenzieren, verbanden Nutzer Spotify oder Apple Music und hörten die Titel dort. So konzentrierte sich das MVP auf das Neue, also auf das Entdecken und die Bindung.

Die Musik bleibt dort, wo Nutzer ohnehin hören: Spotify verbinden, Playlist erhalten und mit einem Tipp exportieren.

<ol class="flow-steps" style="--start:4"><li><img src="/projects/instamusic/screens/connect.webp" alt="Willkommensscreen mit Mit Spotify verbinden und freiem Zugang" loading="lazy" /><p><strong>Verbinden oder frei erkunden.</strong> Spotify ist der Hauptweg, mit einer freien Option für alle, die kein Konto verbinden wollen.</p></li><li><img src="/projects/instamusic/screens/playlist.webp" alt="Erstellte Playlist mit ihren Tags und dem Button Nach Spotify exportieren" loading="lazy" /><p><strong>Eine Playlist für den Moment.</strong> Die Tags, aus denen sie entstand, bleiben über der Liste sichtbar.</p></li><li><img src="/projects/instamusic/screens/exported.webp" alt="Bestätigung, dass die Playlist exportiert wurde, mit Spotify öffnen" loading="lazy" /><p><strong>Zurück in den eigenen Player.</strong> Die Playlist wird exportiert und öffnet sich in Spotify.</p></li></ol>

**Verantwortungsvolle KI von Anfang an.** Weil das Konzept Emotionen aus einem Gesicht liest, waren Schutzmassnahmen Teil des Designs und kein juristischer Nachtrag:
- Das Selfie ist freiwillig, die manuelle Auswahl ist immer verfügbar.
- Klare Texte erklären, wofür die Kamera genutzt wird.
- Standardmässig werden keine Bilder gespeichert, die Verarbeitung auf dem Gerät hat Vorrang.
- Überspringen, Widerrufen und Löschen sind einfach.
- Die Stimmung gilt als weiches Signal, nie als Diagnose.


In der Oberfläche sehen diese Schutzmassnahmen so aus:

<ol class="flow-steps" style="--start:7"><li><img src="/projects/instamusic/screens/tags.webp" alt="Erkannte Tags als nicht ausgewählte Vorschläge" loading="lazy" /><p><strong>Vorschläge, keine Urteile.</strong> Erkannte Tags sind anfangs nicht ausgewählt; über den Nutzer wird nichts angenommen.</p></li><li><img src="/projects/instamusic/screens/tags-info.webp" alt="Dialog, der erklärt, was Tags sind und wofür sie dienen" loading="lazy" /><p><strong>Das Warum erklären.</strong> Eine kurze Erklärung, was Tags sind und wie sie die Suche verbessern.</p></li><li><img src="/projects/instamusic/screens/preferences.webp" alt="Einstellungen mit Sprache, Datenschutz und Hilfe" loading="lazy" /><p><strong>Datenschutz in einem Tipp.</strong> Datenschutz und Hilfe sind in den Einstellungen immer erreichbar.</p></li></ol>

## Ergebnisse

Feldtests mit über 50 Teilnehmenden zu verschiedenen Tageszeiten. Variante A wurde durchweg als unterhaltsamer, neuer und schneller in der Entscheidung wahrgenommen. Das MVP wurde danach an abgeschlossenen Entdeckungen, Speichern und Teilen sowie kurzfristigen Wiederbesuchen gemessen, als Grundlage für Gespräche mit Investoren.

## Was ich als Nächstes tun würde

Stimmung mit Kontext (Tageszeit und Aktivität) und ausdrücklichen Vorlieben kombinieren, eine Einstellung für mehr Neues oder mehr Vertrautes ergänzen, den Einwilligungsschritt per A/B-Test prüfen und die langfristige Bindung nach Kohorten messen.
