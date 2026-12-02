# ADR-0036: Apple-Leitlinien – iPad zuerst, iPhone danach

- **Status:** Accepted
- **Datum:** 2026-12-02
- **Betrifft:** Typografie, Tippflächen, Eingaben, Stift, Kontrast, Dunkelmodus, Dialoge, Prüfen
- **Ergänzt:** [ADR-0005](0005-sticky-menue-ios-safe-area.md), [ADR-0006](0006-responsives-layout.md),
  [ADR-0009](0009-barrierefreiheit-lesbarkeit.md), [ADR-0019](0019-canvas-stift-modul.md),
  [ADR-0022](0022-design-system-v2.md), [ADR-0031](0031-design-system-v3-signal.md)

## Kontext

Die Seiten laufen vor allem auf **Schul-iPads** (iPad 10./A16, 10,9″, Safari, Hoch- und Querformat, geteilte
Ansicht, Apple Pencil, Bildschirmtastatur, teils Tastatur-Hülle) und an zweiter Stelle auf **iPhones**. Die
bisherigen ADRs waren „mobil-tauglich“, aber nicht an Apples eigenen Vorgaben gemessen. Ein Abgleich mit den
[Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines) (HIG, Stand
Dezember 2026) und eine Messung des Grundgerüsts mit [`tools/ipad_pruefen.py`](../tools/ipad_pruefen.py) ergab
**40 Fehler allein im iPad-Hochformat**, u. a.:

- Grundschrift 15 px, Kleinstufen 13 und 11 px – Apple setzt **17 pt** als Grundschrift (Body), 11 pt als
  absolutes Minimum. In Safari entspricht 1 CSS-px etwa 1 pt.
- Eingabefelder mit 15 px – unter 16 px **zoomt Safari auf dem iPhone beim Antippen ins Feld**, die Seite
  springt.
- Tippflächen 36 px („Lösung zeigen“, Stift-Werkzeuge), 40 px (Menü), 28 px (Farbpunkte), 20–22 px (Kästchen,
  Auswahlknöpfe) – Apple verlangt **44 × 44 pt** und etwa 12 pt Abstand.
- Die Textgröße, die ein Kind am iPad eingestellt hat (Dynamic Type), wirkte nicht – alle Größen waren fest.
- Im Dunkelmodus war die Aufgabennummer kaum lesbar (1,8 : 1), mehrere Texte lagen knapp unter 4,5 : 1.
- `type="number"` verliert auf deutschen iPads das Komma („2,5“ wird leer), Antworten gehen verloren.
- `confirm()`/`alert()` mit „OK“, keine Rückgängig-Knöpfe auf der Zeichenfläche (die Drei-Finger-Geste kommt
  dort nicht an), der Handballen malt mit.

Apples Texte liegen nicht in diesem (öffentlichen) Repo; hier stehen nur die daraus abgeleiteten Regeln.

## Entscheidung

Alle Seiten folgen den HIG, soweit sie im Web umsetzbar sind. Maßstab ist das **iPad**; das iPhone muss ebenso
funktionieren, darf aber knapper wirken. Die Regeln sind im Grundgerüst umgesetzt
([`onepager-boilerplate.html`](../templates/onepager-boilerplate.html) v2.2) und in allen anderen Vorlagen über
den Block „ADR-0036“ am Ende des `<style>`.

### 1. Schrift: 17 als Grundschrift, Textgröße des Geräts

- Skala nach den iOS-Textstilen, **relativ** (`rem`): Body 17 → `1rem`, Subhead 15 → `.882rem`, Footnote 13 →
  `.765rem` (kleinste Stufe), Title 3 20 → `1.176rem`, Title 2 22 → `1.294rem`, Title 1 28 bis Large Title 34 →
  `clamp(1.647rem, 1.2rem + 2vw, 2rem)`. Nichts unter 11 px, Fließtext nie unter 16 px.
- **Dynamic Type:** Auf iPad/iPhone folgt die Grundschrift der eingestellten Textgröße:
  ```css
  html { font-size: 106.25%; }                                         /* 17 px überall sonst */
  @supports (-webkit-touch-callout: none) { html { font: -apple-system-body; } } /* nur iOS/iPadOS */
  ```
  Die Abfrage ist nötig, weil macOS-Safari für `-apple-system-body` 13 px liefert. Weil alles in `rem` steht,
  wachsen Überschriften, Abstände in `em` und Felder mit. Layout darf bei großer Schrift **umbrechen, nicht
  abschneiden** (keine festen Höhen; Nebeneinander wird Untereinander).
- **Druck bleibt bei seinen pt-Werten** ([ADR-0023](0023-a4-druck-und-preview.md)) – die Bildschirm-Skala
  berührt das A4-Blatt nicht.
- Keine dünnen Schnitte (Light, Thin); Hierarchie über Größe und Gewicht.

### 2. Tippflächen und Abstände

- Jede Tippfläche **≥ 44 × 44** (`--tap: 44px`): Knöpfe, Menü, Felder, Werkzeuge, Farbpunkte (sichtbar 28 px,
  Tippfläche über Innenabstand 44 px). Bei Kästchen und Auswahlknöpfen ist **die ganze Zeile** die Tippfläche
  (das `<label>` füllt sie aus).
- Abstand zwischen Knöpfen mit Rahmen ≥ 12 px (`gap: var(--space-3)`).
- Jeder Knopf zeigt beim Drücken sofort eine Reaktion (`:active`); dafür ein leerer `touchstart`-Listener (iOS
  zeigt `:active` sonst nicht zuverlässig). `touch-action: manipulation` gegen Verzögerung durch Doppeltippen.
- **Hover-Effekte nur mit Maus/Trackpad:** `@media (hover: hover) { … }`. Auf dem iPad bleiben Hover-Zustände
  sonst nach dem Tippen „kleben“.

### 3. Eingabefelder: Scribble, Tastatur, Komma

- **Antworten immer in echten `<input>`/`<textarea>`** – nur dort funktioniert Scribble (mit dem Pencil
  hineinschreiben, auch in Webseiten). Nie als `div` oder Canvas nachbauen.
- Feld vorher groß genug: `textarea` mindestens etwa vier Zeilen (`min-height: 6.5em`); während des Schreibens
  springt nichts (Prüfung erst beim Verlassen des Felds, Platz für die Rückmeldung ist reserviert, keine
  Vorschlagslisten).
- Immer ein sichtbares `<label>`; der Platzhalter zeigt nur ein Beispiel („z. B. 12,5“).
- Schrift im Feld **≥ 16 px** (`--fs-input: max(1rem, 16px)`).
- **Zahlen:** `type="text" inputmode="decimal"` statt `type="number"`; die Auswertung nimmt Komma und Punkt an.
- **Feste Lösungswörter und Zahlen** (`data-expected…`, `data-fachwort`): `autocorrect="off"
  autocapitalize="off" spellcheck="false"` – sonst wird aus „Mitochondrium“ etwas anderes. Satzantworten:
  `autocapitalize="sentences"`. Das Grundgerüst setzt das automatisch, ausdrücklich gesetzte Attribute gelten vor.
- Eingabetaste: `enterkeyhint="next"`; im einzeiligen Feld springt sie zum nächsten Feld.

### 4. Zeichenfläche mit Apple Pencil

- Strich sofort beim Aufsetzen (auch ein Punkt), Zwischenpunkte über `getCoalescedEvents()` (glatte Linien).
- **Handballen:** Sobald auf einer Fläche ein Stift benutzt wurde, malt der Finger dort nicht mehr; ein zweiter
  gleichzeitiger Kontakt wird ignoriert.
- **Rückgängig ↶ und Wiederholen ↷ als Knöpfe** (bis 50 Schritte) – die Drei-Finger-Geste erreicht das Canvas
  nicht. Das Grundgerüst fügt die Knöpfe selbst in jede Werkzeugleiste ein.
- „Löschen“ fragt nicht nach, sondern lässt sich mit ↶ zurückholen (Apple: keine Warnung bei Rückgängigmachbarem).
- Druckstärke nur, wenn der Stift sie wirklich meldet – der **Pencil USB-C misst keinen Druck**; die Linie muss
  ohne Druck gut aussehen.
- Strichfarben bleiben im Dunkelmodus gleich (die Zeichnung wird exportiert und gedruckt).
- Zeichenflächen nicht bis an den Bildschirmrand: Wischen vom linken Rand ist in Safari „Zurück“.

### 5. Farbe, Kontrast, Dunkelmodus

- Text ≥ 4,5 : 1, große Schrift (≥ 24 px oder fett ≥ 18,66 px) ≥ 3 : 1 – **in hell und dunkel**; im Dunkelmodus
  7 : 1 anstreben (Prüfskript meldet das als Hinweis).
- **„Kontrast erhöhen“** am iPad bekommt eine kräftigere Fassung: `@media (prefers-contrast: more)` für hell
  und dunkel.
- Ebenen über der Seite (Dialoge) sind im Dunkelmodus **heller** als die Seite (`--bg-elevated`).
- Text auf Gold ist immer dunkel (`#1a2340`), auch im Dunkelmodus.
- Richtig/falsch **nie nur über Farbe**: ✓/✗ und Wort („✓ Stimmt!“, „✗ Noch nicht“).
- Der Systemwahl hell/dunkel folgen; ein eigener Schalter nur dort, wo er schon begründet ist (Projektion,
  [ADR-0032](0032-praesentations-variante.md)).
- Token-Änderungen in v2: `--blue` `#4A90D9` → `#2A6CB8`, `--red` `#C0645A` → `#A8473D` (beide vorher unter
  4,5 : 1 als Textfarbe), Dunkel `--navy` → `#8fa3d9`, `--fg-muted` → `#b4bac2`. In v3: weiße Schrift auf
  Orange nur auf `#C2470C` (auf `#FF5E14` nur 3 : 1).

### 6. Layout, Fenster, Systemränder

- Nach **verfügbarer Breite** gestalten, nicht nach Gerät: Die Seite muss in der geteilten Ansicht ab **320 px**
  funktionieren, ohne waagerechtes Scrollen. Keine Abfragen auf `orientation` oder Gerätemaße.
- Safe Area wie [ADR-0005](0005-sticky-menue-ios-safe-area.md); unten angeheftete Elemente (Toast) halten
  zusätzlich `env(safe-area-inset-bottom)` frei. Dialoge höchstens so hoch wie der sichtbare Bereich
  (`100dvh`), sonst scrollen sie in sich.
- Keine zwei Scrollbereiche in derselben Richtung ineinander.
- **Beim Wegwechseln sichern:** Auf iPad/iPhone feuert `beforeunload` oft nicht – zusätzlich `pagehide` und
  `visibilitychange`. Timer in Lernspielen und Audioaufnahmen pausieren, wenn die Seite verdeckt wird; Timer sind
  abschaltbar.

### 7. Dialoge und Sprache

- **Kein `alert()`/`confirm()`/`prompt()`** – deren Knöpfe heißen „OK“. Stattdessen `askConfirm({ title, text,
  ok, danger })` aus dem Grundgerüst: Titel als Frage, Knöpfe mit Verben („Laden“, „Löschen“), „Abbrechen“
  links, Aktion rechts, zerstörende Aktion rot, `Esc` und Tippen daneben brechen ab.
- Warnen nur vor **nicht umkehrbarem** Verlust (Zurücksetzen, Laden über eigene Eingaben); alles
  Rückgängigmachbare ohne Rückfrage.
- Gerätegerecht schreiben: „tippe“ statt „klicke“; Knöpfe beginnen mit einem Verb; Fehlermeldungen sagen, wie es
  richtig geht („Wähle eine Antwort.“ statt „Ungültige Eingabe“).

### 8. Prüfen

- Vor jeder Veröffentlichung: `python3 tools/ipad_pruefen.py seite.html` – iPad hoch/quer, geteilte Ansicht
  (320 px), iPhone; hell, dunkel, Kontrast erhöhen. Meldet Skriptfehler, waagerechtes Scrollen, Tippflächen
  unter 44, Schrift unter 11 px, Grundschrift unter 16, Felder unter 16 px und Kontraste. Exit-Code 1 bei Fehlern.
- Ausnahme: Der Beamer-Foliensatz ([ADR-0032](0032-praesentations-variante.md)) skaliert die Folie aufs Fenster; seine Schriftmeldungen auf dem iPhone sind erwartbar. - Was nur am Gerät geht (Dynamic Type, Scribble, Pencil, Auto-Zoom), steht als Abschnitt „iPad-Test“ in
  [CHECKLIST.md](../CHECKLIST.md).

## Nicht umsetzbar im Web

Haptik, Pencil-Hover/Doppeltippen/Squeeze (beim iPad A16 ohnehin nicht vorhanden), eigene Leisten über der
Tastatur, Abfrage von „Fettere Schrift“ und „Transparenz reduzieren“, Systemfarben als API (Werte stehen als
CSS-Variablen je Modus).

## Alternativen

- **Bei 15 px bleiben:** „wirkt gesetzter“ (ADR-0022), aber auf Lese-Abstand am Tisch zu klein und Ursache des
  iPhone-Zooms. Verworfen; der Druck behält seine Größen.
- **Feste 17 px ohne Dynamic Type:** einfacher, aber Kinder mit eingestellter großer Schrift hätten nichts davon.
  Verworfen.
- **Eigener „Schrift größer“-Knopf:** doppelt zur Geräteeinstellung; verworfen wie in ADR-0009.
- **Bestehende Seiten migrieren:** nicht Teil dieser Entscheidung. Neue Seiten entstehen aus den neuen Vorlagen;
  eine alte Seite wird beim nächsten Anfassen mit `ipad_pruefen.py` gemessen und nachgezogen.

## Konsequenzen

**Positiv:** Lesbar auf Lese-Abstand, Textgröße des Kindes wirkt, kein Springen beim Tippen, Antworten mit
Komma gehen nicht verloren, Pencil-Arbeit fehlertolerant (Rückgängig, Handballen), Kontrast auch im Dunkeln und
mit „Kontrast erhöhen“, messbar statt nach Augenmaß.

**Negativ / Trade-offs:** Etwas weniger Inhalt auf einen Blick (17 statt 15 px); im Querformat des iPads sieht
man rund zwei Zeilen weniger. Die Mindestmaße im Block der Nebenvorlagen stehen bewusst mit `!important`. Das
Prüfskript misst mit Chromium, nicht Safari – es ersetzt den Test am Gerät nicht.

**Nachrüsten:** `tools/ipad_nachruesten.py` setzt in fertige Seiten einen Block (Grundschrift, Dynamic Type,
Tippflächen, Felder, alte v2-Farben nur bei altem Wert, Druck unverändert), Foliensätze ausgenommen; `--erneuern`
ersetzt einen alten Block. Am 02.12.2026 auf alle Beispiele angewandt: vorher 35–419 Meldungen je Seite, danach
0–20, keine Skriptfehler; die Reste sind seitenspezifische Farben.

**Erledigt am 02.12.2026:** Statt `confirm()` fragen Fachwörter-Training (Markierungen löschen), Audio-Aufnahme
und Lernportfolio (Eintrag löschen) jetzt **am Knopf selbst**: erstes Tippen zeigt „… Nochmal tippen“, das zweite
führt aus, nach 4 s fällt der Knopf zurück. Meldungen der Audio-Aufnahme als Toast oder Hinweis am Element.
`UEBERSICHT.html` misst sauber (Tippflächen, Suchfeld 16 px, Orange als Textfarbe `#C2470C` im hellen Modus).

## Verwandte ADRs

- [ADR-0005](0005-sticky-menue-ios-safe-area.md) — Safe Area, Topbar
- [ADR-0006](0006-responsives-layout.md) — Breite statt Gerät, Breakpoints
- [ADR-0009](0009-barrierefreiheit-lesbarkeit.md) — Kontrast, Fokus, Dialoge
- [ADR-0019](0019-canvas-stift-modul.md) — Zeichenfläche
- [ADR-0022](0022-design-system-v2.md) / [ADR-0031](0031-design-system-v3-signal.md) — Tokens
- [ADR-0023](0023-a4-druck-und-preview.md) — Druckgrößen bleiben
