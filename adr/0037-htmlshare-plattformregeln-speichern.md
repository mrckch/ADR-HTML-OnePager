# ADR-0037: Plattformregeln von HTML-Share – Speichern über den Server, kein Export mit Namen

- **Status:** Accepted
- **Datum:** 2026-12-02
- **Betrifft:** Speichern, Export, Namensfeld, Vorrang zwischen HTML-Share und diesen ADRs
- **Ändert:** [ADR-0002](0002-state-persistenz-localstorage.md), [ADR-0020](0020-html-export-eingebetteter-state.md) (für Seiten auf HTML-Share)

## Kontext

Die meisten Seiten laufen auf **HTML-Share** (Seiten unter `pages.lernix.site`). HTML-Share bringt eigene
Regeln für KI-gebaute Seiten mit (Anleitung „lernseite-bauen“, abrufbar über den MCP-Endpunkt, Werkzeug
`get_regeln`) und prüft jede hochgeladene Version auf Datenschutz. Bei unseren Seiten meldete die Prüfung
durchweg `storage: localStorage` (Stufe „warn“).

Grund: **Alle Seiten aller Lehrkräfte laufen unter derselben Adresse.** `localStorage`, `sessionStorage`,
IndexedDB und Cookies teilen sie sich; ein Skript in einer fremden Seite kann lesen, was unsere Seite dort
ablegt – Antworten, Punkte und ein eingetragener Name. Dazu: Ein Name darf die Seite nie zusammen mit einem
Export verlassen.

## Entscheidung

1. **Vorrang nach Thema** (Entscheidung der Lehrkraft, 02.12.2026): HTML-Share bestimmt die Plattform –
   Speichern von Eingaben, Pfade, Nachladen, Einbettung, Datenschutz. Diese ADRs bestimmen Aufbau, Didaktik,
   Design und die iPad-Regeln (ADR-0036). Bei einem echten Widerspruch wird die Lehrkraft gefragt und die
   Entscheidung hier als ADR festgehalten.
2. **Auf HTML-Share nie `localStorage`.** Die Vorlagen erkennen den Ort
   (`/(^|\.)pages\.lernix\.site$/.test(location.hostname)`) und speichern dort nur über
   `HTMLShare.load/save` (Freigabe „Eingaben speichern“, Stufe „weitermachen“ oder „einsammeln“). Ist die
   Funktion aus, gilt der Stand nur bis zum Neuladen. Außerhalb (Datei, IServ, andere Server) bleibt
   `localStorage` wie in ADR-0002.
   - Grundgerüst: `speicherLesen/-Schreiben/-Loeschen` statt `localStorage`; nach dem Laden vom Server das
     Ereignis `speicher-geladen` (Bausteine wie das Lernportfolio zeichnen dann neu).
   - Höchstens 64 KB je Seite: Zeichnungen (Canvas) gehen auf HTML-Share nur mit, solange es passt.
   - Lernspiele: `speicher` mit `speicherLaden(fertig)`; Fachwörter-Training: nur `HTMLShare`.
3. **Kein Export auf HTML-Share.** Die Knöpfe „Laden“, „JSON“ und „HTML“ (ADR-0020) werden dort ausgeblendet;
   A4-Vorschau und Drucken bleiben (Entscheidung der Lehrkraft, 02.12.2026).
4. **Kein Namensfeld auf HTML-Share.** Das Feld `meta-name` wird dort entfernt und nie an `HTMLShare.save`
   gegeben (HTML-Share speichert jedes Feld mit `id` selbst mit). Klasse und Datum bleiben.
5. **Vor jedem Bau die Regeln live holen** (im Schulassistenten: `htmlshare_leitfaden`), nach jedem Hochladen
   den Datenschutz-Bericht der Version lesen (`/pages/{id}/versions/{v}/privacy`) und Befunde beheben, bevor
   die Seite an die Klasse geht.

6. **Hinweis für die Kinder.** Ist „Eingaben speichern“ an (`window.HTMLShare` da, nicht `readOnly`), setzen
   Grundgerüst und Lernspiele oben einen Hinweis ein: „Schreib dir den Code auf, den die Seite dir beim ersten
   Speichern zeigt. Sind deine Antworten mal weg, tipp unten rechts auf das Feld und gib den Code ein.“ Nicht im
   Druck.

**Am Gerät geprüft (02.12.2026, Test-Seite):** Beim ersten Eingeben zeigt HTML-Share unten rechts ein Fenster mit
dem Code (Form `XXXX-XXXX`) und „Persönlichen Link kopieren“; danach bleibt dort das Feld „Gespeichert“. HTML-Share
merkt sich den Code selbst im `localStorage` des Geräts (`hs:code:<freigabe>`), Safari löscht ihn nach 7 Tagen
ohne Besuch. Dann zeigt die Seite leere Felder und „Noch nichts gespeichert“; Antippen → „Du hast schon einen
Code?“ → Code eingeben → „Übernehmen“ holt den Stand zurück.

## Konsequenzen

- Kinder, die die Seite neu laden, finden ihre Antworten nur wieder, wenn „Eingaben speichern“ an ist. Der
  Schulassistent schaltet beim Hochladen „weitermachen“ ein, wenn die Seite Eingaben hat.
- Lehrkraft-Material (Lösungen zu Tests, Notenschlüssel) gehört nie in eine Seite: Alles im Quelltext ist
  lesbar. `?solutions=1` bleibt Selbstkontrolle, kein Schutz.
- Ältere Seiten speichern noch in `localStorage`; sie werden beim nächsten Anfassen umgestellt.

## Alternativen

- **localStorage behalten** (Warnung in Kauf nehmen): verworfen, fremde Seiten könnten Antworten lesen.
- **Gar nicht speichern:** verworfen, bei langen Übungen zu ärgerlich.
