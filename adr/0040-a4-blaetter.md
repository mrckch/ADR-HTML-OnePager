# ADR-0040: A4-Blätter – Seitenwechsel schon beim Bauen (optional)

- **Status:** Accepted
- **Datum:** 2026-12-08
- **Betrifft:** Druck, PDF-Export, A4-Vorschau, Bauen von Seiten
- **Baut auf:** [ADR-0023](0023-a4-druck-und-preview.md), [ADR-0021](0021-pdf-export-inline.md)

## Kontext

Manche Seiten werden vor allem ausgedruckt oder als PDF weitergegeben (Arbeitsblatt, Lösungszettel, Station,
Infoblatt). Bisher hat dabei jeweils der Browser oder der PDF-Export entschieden, wo eine Seite endet:

- `.page-break-hint` (ADR-0023) setzt einen Seitenwechsel, aber nach Gefühl. Ob der Inhalt davor auf eine Seite
  passt, prüft niemand. Ist er zu lang, rutscht der Rest auf ein halbleeres Blatt.
- Der PDF-Export (ADR-0021, Nachtrag vom 28.05.2026) beachtet die Marker nicht mehr und verteilt die Blöcke selbst.
  Das ist gut für lange Lernseiten, aber man weiß vorher nicht, wie die Seiten aussehen.
- Die A4-Vorschau sah nicht genau aus wie der Druck: Eingabefelder (44-px-Tippflächen, ADR-0036), Kopfzeile und
  Abstände waren dort größer. Gemessen am Arbeitsblatt-Beispiel lag die Vorschau auf Seite 1 rund 6 cm daneben.
- Druckte man mit Strg+P aus der Vorschau heraus, galten deren Rand und grauer Hintergrund mit. Die Folge war eine
  Seite mehr.

Gewünscht ist, schon beim Bauen an A4 zu denken: Die Seite besteht aus Blättern, jedes Blatt ist genau eine
DIN-A4-Seite, und die Trennstriche sind schon am Bildschirm zu sehen. Das soll **nur auf Wunsch** gelten, denn für
Seiten, die am iPad bearbeitet werden, ist es oft weder nötig noch erwünscht.

## Entscheidung

### 1. Schalter und Aufbau

```html
<body data-a4="blaetter">
  …
  <div class="content">
    <section class="a4-blatt"> … Seite 1 … </section>
    <section class="a4-blatt"> … Seite 2 … </section>
  </div>
```

- Ohne `data-a4="blaetter"` wirkt nichts davon. Bestehende Seiten bleiben, wie sie sind.
- Der Seitenkopf (`.page-header`) gehört zu Blatt 1. Ein Footer außerhalb von `.content` (Infoseite) zählt zum
  letzten Blatt.
- `.page-break-hint` wird im Blatt-Modus nicht verwendet, denn die Blätter trennen sich selbst.

### 2. Was der Modus tut

| Wo | Verhalten |
|---|---|
| Bildschirm | gestrichelter Strich mit „Seite n“ zwischen den Blättern; Schreibfelder ohne Ziehgriff (`resize: none`) |
| Druck (Strg+P) | `break-before: page` vor jedem weiteren Blatt, kein Strich |
| A4-Vorschau | Strich über die ganze Blattbreite mit „↓ Seite n ↓“; ein zu volles Blatt bekommt einen roten Rahmen, eine rote Linie „Seitenende“ an der Stelle, wo die Seite endet, und den Hinweis „Seite 2 ist 2,2 cm zu voll“ (nur Bildschirm, nie im Druck) |
| PDF-Export (Snippet) | jedes Blatt eine PDF-Seite mit 18 mm Rand wie im Druck (statt 2,5 cm). Nur ein zu volles Blatt wird blockweise auf mehrere Seiten verteilt |

Geometrie überall wie im Druck (ADR-0023): `@page` A4 mit 18 mm Rand, also 174 × 261 mm nutzbar. Die Konstante
`A4_NUTZHOEHE_MM` im Skript muss zum `@page`-Rand passen.

### 3. Vorschau = Druck, ohne zweiten CSS-Block

Im Blatt-Modus übernimmt `a4DruckSpiegeln()` beim Laden jede Regel aus dem `@media print` als dieselbe Regel unter
`body.a4-preview` (eigenes `<style id="a4-druck-spiegel">` vor dem Haupt-Stylesheet). Damit zeigt die Vorschau
genau das Druckbild, und die Messung stimmt mit dem echten Druck überein (Beispielseite: 0,2 mm Abweichung).
Ausgenommen sind Regeln für Topbar, Dialoge und Toast (sie müssen bedienbar bleiben) sowie Regeln, die selbst
`a4-preview` nennen. Eigene `body.a4-preview`-Regeln (Blattrand, Trennstriche) stehen später und gewinnen bei
gleicher Spezifität. Wer neue Druckregeln schreibt, muss in der Vorschau also nichts nachziehen.

Ohne Blatt-Modus bleibt die Vorschau wie in ADR-0023. Die Spiegelung auch dort einzuschalten wäre der nächste
Schritt, ist aber eine eigene Entscheidung, weil sie das Aussehen aller vorhandenen Vorschauen ändert.

### 4. Messen und Prüfen

- `a4Pruefen()` misst in der Vorschau jedes Blatt (Höhe, frei in mm) und markiert zu volle. Es läuft beim
  Einschalten der Vorschau, nach dem Laden von Schriften und Bildern und nach jedem Klick (Lösung aufgedeckt).
  `window.a4Pruefen()` gibt die Werte zurück.
- `tools/a4_pruefen.py seite.html` misst jedes Blatt und druckt die Seite zusätzlich echt in Chromium (A4,
  CSS-Seitengröße). Die PDF muss genau so viele Seiten haben, wie es Blätter gibt. Bei weniger als 10 mm frei kommt
  ein Hinweis. `--loesungen` druckt zusätzlich mit `?solutions=1`, `--pdf ORDNER` legt die Drucke ab.
  Exit-Code 1 bei Fehlern.

### 5. Wann einschalten

Nur auf Wunsch. Fragen lohnt sich bei Seiten, die gedruckt oder als PDF verteilt werden: Arbeitsblatt, Lösungszettel,
Station (Stationenlernen, ohnehin höchstens ein Blatt), Hausaufgaben, Infoblatt (Infoseite). Nie bei Präsentation,
Handyquiz, Fachwörter-Training und Lernspielen. Ohne Antwort bleibt der Modus aus.

Beim Bauen gilt: lieber 1 cm frei lassen als knapp füllen, denn lange Antworten und aufgedeckte Lösungen machen ein
Blatt im Druck länger.

## Alternativen

- **Nur `.page-break-hint` bewusst setzen:** Verworfen, denn ohne Messen bleibt es Gefühl. Die Marker sind weiterhin
  der Weg für Seiten ohne Blatt-Modus.
- **Jedes Blatt als eigenes 297-mm-Kärtchen auf dem Bildschirm** (fester Kasten wie in Word): Verworfen, denn am
  iPad stört der feste Kasten, und Inhalt, der überläuft, verschwindet unsichtbar. Der Strich und die Warnung
  reichen.
- **Inhalt automatisch auf Blätter verteilen (JS):** Verworfen, wie schon in ADR-0023. Wer baut, entscheidet über die
  Seiten, das Werkzeug misst nur.
- **Zweiten Vorschau-CSS-Block pflegen (wie ADR-0023):** Verworfen. Er lief nachweislich auseinander, die
  Spiegelung hält beides gleich.

## Konsequenzen

**Positiv:**
- Druck und PDF haben genau die geplanten Seiten, Seitenwechsel sind schon beim Bauen sichtbar.
- Ein zu volles Blatt fällt in der Vorschau und im Prüfskript auf, nicht erst am Drucker.
- Strg+P aus der Vorschau gibt im Blatt-Modus dasselbe Ergebnis wie ohne Vorschau.

**Negativ / Trade-offs:**
- Etwa 90 Zeilen CSS und 80 Zeilen JS mehr in Onepager- und Infoseiten-Vorlage (ohne Schalter wirkungslos).
- Die Spiegelung teilt Selektorlisten am Komma auf. Selektoren mit Komma in Klammern (`:is(a, b)`) gehören deshalb
  nicht in den Druckblock.
- Fertige Seiten, die vor ADR-0040 gebaut wurden, kennen den Modus nicht. Zum Nachrüsten aus der aktuellen Vorlage
  neu bauen.

## Verwandte ADRs

- [ADR-0023](0023-a4-druck-und-preview.md): Druck-Layout und A4-Vorschau, hier um Blätter ergänzt
- [ADR-0021](0021-pdf-export-inline.md): PDF-Export, schneidet im Blatt-Modus an den Blattgrenzen
- [ADR-0036](0036-apple-leitlinien-ipad-iphone.md): Tippflächen am Bildschirm bleiben, nur Vorschau und Druck sind A4
- Beispiel: [`examples/a4-blaetter-prozentrechnung-kl7.html`](../examples/a4-blaetter-prozentrechnung-kl7.html)
