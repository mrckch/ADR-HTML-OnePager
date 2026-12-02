# ADR-0038: Design-System v4 „Schule“ – Schulblau, hell, flach, eckig

- **Status:** Accepted
- **Datum:** 2026-12-02
- **Betrifft:** Farben, Formen, Schrift, Knöpfe aller Vorlagen und Seiten
- **Löst ab:** [ADR-0022](0022-design-system-v2.md) (v2 „Editorial“) und [ADR-0031](0031-design-system-v3-signal.md)
  (v3 „Signal“) für das Aussehen; deren Aufbau-Regeln (eine Datei, Druck, Komponenten) gelten weiter.
- **Ergänzt:** [ADR-0036](0036-apple-leitlinien-ipad-iphone.md) (Maße für iPad/iPhone bleiben)

## Kontext

Die Lehrkraft wollte mehrfach weg vom bisherigen Aussehen: Navy/Gold auf Creme (v2) und Blau/Orange (v3) wirken
dunkel, verspielt und „wie der Standard von Claude“. Gewünscht: heller, flacher, cleaner, eckiger und in der Farbe
der eigenen Schule.

## Entscheidung

Ein einziges Design-System **v4 „Schule“** für alle Seiten (Arbeitsblatt, Infoseite, Fachwörter, Handyquiz,
Lernspiele, Präsentation, Übersicht).

| Rolle | Hell | Dunkel |
|---|---|---|
| Schulblau (Akzent, Hauptknopf, Linien, Nummern) | `#2460AE` (Logo und Webseite der St.-Ursula-Realschule, 6,3:1 auf Weiß) | `#7AA7E6`, Flächen `#2F6BBE` |
| Schulblau dunkel | `#02408C` | `#A9C6F0` |
| Überschriften, Text | `#1F2933` | `#E8EAED` |
| Nebentext | `#4B5563` | `#B8BEC6` |
| Seite / Fläche / Kasten | `#F5F6F8` / `#FFFFFF` / `#F8F9FA` | `#17191C` / `#1F2226` / `#262A2F` |
| Linien | `#DCE0E5` | `#3D434B` |
| richtig / falsch | `#1E7A4C` / `#B42318` | `#5DBA85` / `#F0928A` |

- **Hell:** Leiste oben und Kopf der Seite hell (Weiß bzw. Hellgrau), Kopf mit 3 px Schulblau als Abschluss.
  Lernspiele und Präsentation behalten einen Kopf in Schulblau (statt Navy), weil die Fläche dort Bühne ist.
- **Flach:** keine Schatten (nur Dialoge), keine Verläufe, 1-px-Linien.
- **Eckig:** Radien 2 / 3 / 4 px; keine Pillen (Nummern, Kicker, Balken eckig).
- **Eine Schrift:** Systemschrift ohne Serifen, Überschriften halbfett (650).
- **Kein Gold, kein Orange.** Die Token-Namen `--gold`, `--navy`, `--orange` bleiben, damit Profile, Bausteine
  und Beispiele weiter passen; sie zeigen auf Schulblau bzw. das neue Dunkelgrau.
- **Knöpfe nach Apple** (HIG „Buttons“, Entscheidung der Lehrkraft): ein gefüllter Hauptknopf je Bereich
  (Schulblau), alle anderen gleich groß mit grauem Rahmen; Unterschied über den Stil, nicht über die Größe.
  **Rot nur für Löschen/Zurücksetzen und „falsch“** – „Lösung anzeigen“ und „Trotzdem anzeigen“ sind neutral,
  der Lösungskasten hat einen grünen Rand.

## Umsetzung

- `templates/onepager-boilerplate.html` (Boilerplate v3.0) ist direkt in v4 geschrieben.
- Alle anderen Vorlagen und alle fertigen Seiten bekommen über `tools/design_v4.py` einen Block am Ende des
  `<style>` (Familie v1/v2/v3 wird erkannt; `--erneuern` ersetzt ihn). Frei gestaltete Seiten ohne bekannte
  Farbnamen bleiben unverändert.
- Messen wie immer mit `tools/ipad_pruefen.py` (Kontrast hell, dunkel, „Kontrast erhöhen“).

## Konsequenzen

- Seiten sehen einheitlich aus und passen zur Schule; der Druck bleibt schwarz-weiß wie bisher.
- Neue Seiten nur aus den v4-Vorlagen; keine Gold-/Orange-Töne, keine dunklen Kopfflächen, keine Pillen.
- Apples eigenes Design (iOS/iPadOS 26, „Liquid Glass“) ist runder; das gilt für System-Bedienelemente, nicht
  für den Inhalt einer Seite – v4 bleibt bewusst eckig.

## Alternativen

- **v2/v3 behalten:** verworfen, Wunsch der Lehrkraft.
- **Nur Farben tauschen:** verworfen, gewünscht war auch flacher und eckiger.
