# ADR-0039: Videos von YouTube und Vimeo als Video-Karte, nie direkt eingebettet

- **Status:** Accepted
- **Datum:** 2026-12-03
- **Betrifft:** Videos, Drittanbieter, Datenschutz, Profil Flipped Classroom, Checkliste
- **Ändert:** Ausnahme zu [ADR-0001](0001-single-file-html-ohne-build.md), die bisher nur als Kommentar im Video-Snippet stand
- **Folgt:** [ADR-0037](0037-htmlshare-plattformregeln-speichern.md) (HTML-Share bestimmt Nachladen, Einbettung, Datenschutz)

## Kontext

Das Profil Flipped Classroom und das Snippet `video-embed-snippet.html` betteten YouTube direkt ein
(`<iframe src="https://www.youtube-nocookie.com/embed/…">`). Dafür gab es keine ADR, und die Checkliste
(Abschnitt 6b) verbot zugleich „eingebettete Videos“ – eine Seite mit Video fiel durch die eigene Prüfung.

Datenschutz (Einschätzung, keine Rechtsauskunft):

- Ein eingebettetes Video lädt **beim Öffnen der Seite** von Google. IP-Adresse und Gerätedaten jedes Kindes
  gehen an Google, bevor es etwas angeklickt hat.
- `youtube-nocookie.com` verhindert nur Cookies vor dem Abspielen. Die Verbindung besteht trotzdem; ab dem Start
  gilt die normale Verarbeitung durch YouTube (Übermittlung in die USA, Profilbildung, Videovorschläge).
- Die Schule hat mit YouTube keinen Vertrag. Eine Pflichtaufgabe, die nur über YouTube lösbar ist, bräuchte bei
  Minderjährigen eine Einwilligung der Eltern, die bei einer Pflichtaufgabe kaum freiwillig ist.
- Schulgeräte und Schulfilter können YouTube sperren; das eingebettete Fenster bleibt dann leer.

HTML-Share sagt in seinen Regeln (Leitfaden, Abschnitt 6): **„YouTube & Co. nur als Link, nicht als eingebettetes
Video.“** Die Plattform hat bei Einbettung und Datenschutz Vorrang (ADR-0037). Geprüft am 03.12.2026: Steht die
Adresse eines Abspielers auch nur im Skript, meldet der Datenschutz-Bericht „warn“ (Kategorie „video“); eine reine
Link-Karte ergibt „ok“. Technisch ließe HTML-Share das Fenster zu (`default-src … https:`).

## Entscheidung

1. **Nie direkt einbetten.** Kein `<iframe>` auf YouTube, `youtube-nocookie.com` oder Vimeo im HTML einer Seite.
   Kein Vorschaubild von `i.ytimg.com` oder `vimeocdn.com`; ein Vorschaubild liegt als `data:`-Bild in der Datei
   oder fehlt.
2. **Reihenfolge der Wahl:**
   1. Bildungsmediathek NRW (Lizenz der Schule) oder eine eigene mp4-Datei (`<video>`, auf HTML-Share als ZIP),
   2. YouTube oder Vimeo als **Video-Karte**,
   3. nie: direkt eingebettetes Video.
3. **Video-Karte** (`templates/snippets/video-embed-snippet.html`): Titel, Quelle, Dauer, ein Hinweissatz („Das
   Video liegt bei YouTube (Google). Erst wenn du es öffnest, gehen Daten von deinem Gerät an YouTube.“) und der
   Link, der in einem neuen Tab öffnet. Sie funktioniert ohne Skript.
4. **Je nach Ort:**

   | Ort | Verhalten |
   |---|---|
   | HTML-Share (`pages.lernix.site`) | nur Link; das Skript der Karte wird **nicht** eingebaut |
   | als Datei geöffnet (`file://`) | nur Link (YouTube spielt ohne Herkunftsangabe nicht ab) |
   | anderer Webserver | Link und Knopf „Hier abspielen“: erst der Klick lädt das Video (Zwei-Klick-Lösung) |
   | Ausdruck | Titel und Adresse |

5. **Zwei-Klick-Lösung** (nur außerhalb von HTML-Share): Das Skript baut das Fenster erst beim Klick, mit
   `youtube-nocookie.com` bzw. Vimeo `dnt=1`, `sandbox`, und `referrerpolicy="strict-origin-when-cross-origin"`
   (ohne Herkunft zeigt YouTube „Fehler 153“). Der Link bleibt daneben stehen.
6. **Kein Video als einziger Weg.** Die Aufgaben der Seite müssen auch ohne das Video lösbar oder das Video muss
   ersetzbar sein (Buchseite, Text, Mediathek); wer das Video nicht öffnen darf oder kann, hat keinen Nachteil.

## Alternativen

- **Direkt einbetten mit `nocookie`** (bisher): verworfen, Daten gehen ohne Zutun des Kindes an Google; gegen die
  Regel von HTML-Share.
- **Zwei-Klick-Lösung auch auf HTML-Share:** verworfen, solange die Regel von HTML-Share „nur als Link“ lautet.
  Wer das ändern will, ändert zuerst die Regel dort (Entscheidung der Lehrkraft), dann diese ADR.
- **Video herunterladen und als mp4 beilegen:** nur bei eigenen Videos oder ausdrücklich freier Lizenz; sonst
  Urheberrecht.
- **Videos ganz verbieten:** verworfen, Erklärvideos sind im Flipped Classroom das Hauptelement.

## Konsequenzen

**Positiv:**
- Beim Öffnen der Seite fließen keine Daten an Dritte; der Datenschutz-Bericht von HTML-Share bleibt „ok“.
- Checkliste, Profil und Snippet sagen dasselbe.
- Die Karte funktioniert auch hinter einem Schulfilter als sichtbarer Hinweis mit Adresse.

**Negativ / Trade-offs:**
- Auf HTML-Share verlässt das Kind die Seite, um das Video zu sehen (neuer Tab); Notizen daneben sind unbequemer.
- Der Klick auf den Link führt zu YouTube mit allem, was dort geschieht; die Karte sagt das, verhindert es nicht.

**Folgewirkungen für künftige Onepager:**
- Video gewünscht → zuerst Mediathek oder eigene Datei prüfen, sonst Video-Karte.
- Für HTML-Share die Karte ohne Skript einbauen; Checkliste 6b prüfen.

## Verwandte ADRs

- [ADR-0001](0001-single-file-html-ohne-build.md) (eine Datei, nichts nachladen)
- [ADR-0036](0036-apple-leitlinien-ipad-iphone.md) (Tippflächen)
- [ADR-0037](0037-htmlshare-plattformregeln-speichern.md) (Vorrang von HTML-Share)
