# ADR — HTML-Onepager für den Unterricht

> Bauplan und Werkzeugkasten für **interaktive HTML-Arbeitsblätter**, die per Link an Schüler:innen verteilt werden. Mit oder ohne KI nutzbar, von Lehrer:in für Lehrer:in.

[![Lizenz: CC BY 4.0](https://img.shields.io/badge/Lizenz-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/deed.de)

---

## Was ist das?

Eine **Sammlung dokumentierter Entscheidungen + ein einsatzbereites HTML-Template**, mit dem du ohne Programmierkenntnisse hochwertige digitale Arbeitsblätter bauen kannst. Schüler:innen öffnen sie als Link im Browser, ihre Eingaben werden automatisch gespeichert, alles funktioniert offline und auf jedem Gerät.

Im Repo findest du:

- 🧭 **Einsatz-Profile** für 25 typische schulische Szenarien (Lösungszettel, Arbeitsheft, Erarbeitungsseite, Lesetext, Vokabeln, …) — sie sagen dir, *welcher Aufbau zu welchem Lernziel passt*
- 📋 **Architecture Decision Records (ADRs)** — Entscheidungen über Persistenz, Druck, Barrierefreiheit, iPad-Tauglichkeit … die universell für jeden Onepager gelten
- 🎨 **Ein Boilerplate-Template** (`templates/onepager-boilerplate.html`), das alle Entscheidungen direkt umsetzt — kopieren, Inhalte einfügen, fertig
- 🤖 **KI-Workflow** (`AI_GUIDE.md`) — wenn du mit Claude, GPT oder einer anderen KI arbeitest, führt sie dich automatisch durch die richtigen Fragen

## Für wen ist das?

- **Lehrer:innen**, die digitale Arbeitsblätter bauen wollen, ohne sich in Frameworks oder Build-Pipelines zu vertiefen
- **KI-Nutzer:innen**, die einer KI ein klares Korsett geben wollen, damit das Ergebnis nicht jedes Mal anders aussieht
- **Tüftler:innen**, die die ADRs als Diskussionsgrundlage für eigene Standards nehmen wollen

---

## 5-Minuten-Schnellstart

### Mit KI (Claude, GPT, …)

1. Forke das Repo oder klone es lokal
2. Sag der KI: **„Bau mir einen HTML-Onepager nach diesem Repo."** (Falls du Claude Code/Cursor benutzt: einfach im Repo-Verzeichnis starten.)
3. Die KI fragt dich nach dem **Einsatzgebiet** und stellt Rückfragen zu Inhalt und Lernzielen
4. Du bekommst eine fertige `.html`-Datei → auf einen beliebigen Webhoster legen → Link an Schüler:innen verteilen

Hinter den Kulissen folgt die KI [`AI_GUIDE.md`](AI_GUIDE.md): erst Profil wählen, dann Boilerplate anpassen, dann Inhalte einfüllen.

### Ohne KI (manuell)

1. **Profil wählen** aus [`profiles/`](profiles/) — z. B. „Lösungszettel" wenn du Schulbuch-Aufgaben begleitest, „Arbeitsheft" wenn die Schüler:innen am iPad mit Stift schreiben
2. **Boilerplate kopieren**: [`templates/onepager-boilerplate.html`](templates/onepager-boilerplate.html) in eine neue Datei
3. **Drei Stellen anpassen**:
   - `ONEPAGER_SLUG = 'bruchrechnen-kl6-01'` (eindeutiger Name, keine Leerzeichen)
   - `<title>` und `<h1>` mit deinem Onepager-Titel
   - UE-Label („Mathe · Klasse 6 · Einheit 3 von 9")
4. **Aufgaben einfügen** nach dem Pattern aus deinem Profil (Beispiele direkt im Profil-Dokument)
5. **Veröffentlichen**: [`CHECKLIST.md`](CHECKLIST.md) durchgehen, Datei auf Webhoster legen, Link verteilen

> 💡 **Reine Info-Seite ohne Aufgaben** (z. B. Elterninfo, Aushang)? Dann nimm das schlanke Template [`templates/infoseite-boilerplate.html`](templates/infoseite-boilerplate.html) — es hat kein „Ergebnisse sichern", keine Eingaben, keine Persistenz, aber das gleiche Design und Druck-Layout. Profil: [`profiles/infoseite.md`](profiles/infoseite.md).

> 📽️ **Foliensatz für den Beamer**? Dann nimm [`templates/praesentation-boilerplate.html`](templates/praesentation-boilerplate.html) — 16:9- oder 4:3-Folien, Blättern mit Pfeiltasten und Presenter-Clicker, schrittweises Aufdecken, Stift über der Folie, Handout-Druck. Profil: [`profiles/praesentation.md`](profiles/praesentation.md). Auch sie nutzt das Design-System **v4 „Schule“** (ADR-0038).

> 🎲 **Lernspiel zum Üben**? Nimm eine der fünf Vorlagen in [`templates/lernspiel/`](templates/lernspiel/) — Escape-Room, Zielscheibe, Level-Abenteuer, Memory, 60-Sekunden-Challenge. Nur den Abschnitt `ANPASSEN` ändern. Welche Form zu welchem Inhalt passt: [`lernspiele/katalog.md`](lernspiele/katalog.md). Regeln: ADR-0033, Profil [`profiles/lernspiel.md`](profiles/lernspiel.md).

---

## Was die Onepager können

| Feature | Default | Profil-abhängig |
|---|---|---|
| 💾 **Auto-Save** in localStorage | ✅ | |
| 📂 **JSON-Export/Import** für Geräte-Wechsel | ✅ | |
| 📎 **HTML-Export** (selbsttragend, mit allen Antworten eingebettet) | ✅ | |
| 🔄 **Reset** mit Bestätigungsdialog | ✅ | |
| 📱 **iOS-Safe-Area** (kein abgeschnittenes Menü unter Notch) | ✅ | |
| 🌓 **Dark Mode** (folgt System) | ✅ | |
| ♿ **Barrierearm** (Tastatur, Screenreader, prefers-reduced-motion) | ✅ | |
| 🖨 **A4-Druck-Vorschau** + sauberer Druck mit Seitenumbrüchen | ✅ | |
| 🔍 **Gestufter Lösungs-Reveal** (Tipp → Lösung mit Bestätigung) | ✅ | Lösungszettel: schärfer (Cipher) |
| ✓ **Selbst-Korrektur** numerischer Antworten und mit Keywords | ✅ | |
| 📊 **Fortschrittsbalken** für lange Onepager | ✅ | |
| 🎯 **Quiz** mit gehashten Antworten (kein Spoiler im Source) | ✅ | |
| ✏️ **Canvas-Stift-Eingabe** (Apple Pencil + Maus + Touch) | ✅ | Arbeitsheft: zentral |
| 📄 **PDF-Export** (für GoodNotes, mit korrekten A4-Umbrüchen) | Snippet | |

---

## Die 24 Einsatz-Profile

| Profil | Wofür |
|---|---|
| [Lösungszettel](profiles/loesungszettel.md) | Schüler arbeiten am Buch, Onepager liefert Hilfen und prüft Lösung. Anti-Spoiler via XOR-Cipher: Lösungserklärung erscheint nur bei richtiger Eingabe. |
| [Digitales Arbeitsheft](profiles/digitales-arbeitsheft.md) | iPad mit Apple Pencil, großzügige Canvas-Schreibflächen pro Aufgabe. Lineatur, Karo oder leer. Save besonders prominent. |
| [Erarbeitungsseite](profiles/erarbeitungsseite.md) | Strukturierter Lernpfad: Vorwissen → Erarbeitung → Übung → Vertiefung → Quiz. Sektionen werden nacheinander freigeschaltet. |
| [Reflexionstagebuch](profiles/reflexionstagebuch.md) | Metakognition: offene Reflexionen, Smiley-Skalen, keine Korrektur. Privatsphäre-Hinweis. |
| [Stationenlernen-Station](profiles/stationenlernen.md) | Eine kompakte Station eines Lernzirkels. Passt auf eine A4-Seite, max. 15 Min Bearbeitungszeit. |
| [Lese-/Verständnistext](profiles/lesetext.md) | Sachtext oder Quelle als Hauptelement, mit Zeilennummern und gemischten Antwortformaten (Zitat, Analyse, Stellungnahme). |
| [Differenzierungs-Onepager](profiles/differenzierung.md) | Drei Niveaus (★/★★/★★★) als Tabs. Gleicher Inhalt, drei Anforderungsgrade. Schüler:in wählt selbst. |
| [Kompetenzraster](profiles/kompetenzraster.md) | „Ich kann …"-Aussagen mit 4er-Skala (Smileys). Pre/Post-Vergleich über eine Einheit hinweg. |
| [Vokabel-/Wortschatz](profiles/vokabeln.md) | Karteikarten mit Flip-Mechanik, „kann ich"-Marker, Filter, Shuffle. Smartphone-tauglich. |
| [Hausaufgaben-Auftrag](profiles/hausaufgaben.md) | Strukturierte HA mit Datum-Feldern und Abgabe-Hinweis. HTML-Export für Lehrer-Übergabe. |
| [Klausurvorbereitung](profiles/klausurvorbereitung.md) | Repetitorium mit Themen-Tags und Schwierigkeitsgrad-Markern. Fortschritt pro Thema, nicht global. |
| [Recherche-Auftrag](profiles/recherche.md) | 5-Schritt-Recherche: Forschungsfrage → Quellen → Notizen → Synthese → Fazit. Quellenkritik-Hilfen. |
| [Lektüre-/Buchtagebuch](profiles/lektuere.md) | Begleiter zu einem ganzen Buch über Wochen. Kapitelweise Einträge mit Zitaten und Reflexionen. |
| [Methoden-/Strategien](profiles/methoden.md) | Lernmethode erklären + anwenden + reflektieren (z. B. SQ3R, Mindmap, Pomodoro). Inkl. Methoden-Karte zum Drucken. |
| [Concept Map / Mindmap](profiles/concept-map.md) | Vorgegebene Begriffe per drag-and-drop platzieren, mit dem Stift verbinden. Wissens-Vernetzung. |
| [Flipped Classroom](profiles/flipped-classroom.md) | Video + Aufgaben dazu. Vorbereitung zu Hause, Diskussion in der Stunde. Video als Karte mit Link (ADR-0039) oder eigene mp4-Datei. |
| [Lerntheke](profiles/lerntheke.md) | Aufgaben-Pool mit Pflicht/Wahl/Vertiefung-Markern. Schüler:in wählt Reihenfolge selbst, Filter-Toolbar. |
| [Code-Übungen (Informatik)](profiles/code-uebung.md) | Code-Lesen mit Syntax-Highlighting, Code-Eingabe, Live-Preview für HTML/CSS, externe Sandboxen für Python/JS. |
| [Statistik / Datenanalyse](profiles/statistik.md) | Eingebettete Datentabelle, Inline-SVG-Säulendiagramm, numerische Selbst-Korrektur mit Toleranz. |
| [Lernportfolio](profiles/lernportfolio.md) | Langzeit-Sammelmappe über Wochen/Monate. Listen-basiertes Schema (ADR-0025): beliebig viele Einträge mit Typ (Reflexion/Lernprodukt/Quelle), Tags und Filter. |
| [Worked Examples](profiles/worked-examples.md) | Lösungsbeispiel-Methode (Sweller): Beispiel → faded Aufgabe → analoge Aufgabe. Forschungsbasiert (Cognitive Load Theory). Besonders für Anfänger:innen wirksam. |
| [Info-Seite](profiles/infoseite.md) | **Statische** Informationsseite für Eltern/Schüler/Lehrer — ohne Aufgaben, ohne Eingaben, ohne Speichern. Nutzt das schlanke Template `infoseite-boilerplate.html` (ADR-0030). |
| [Beamer-Präsentation](profiles/praesentation.md) | **Lehrerzentrierter Foliensatz** für die Projektion: 16:9/4:3, Tastatur- und Clicker-Navigation, schrittweises Aufdecken, Blackout, Stift-Overlay, Timer-Folien, Handout-Druck. Nutzt `praesentation-boilerplate.html` und Design v4 „Schule“ (ADR-0038, ADR-0032). |
| [Fachwörter-Training](profiles/fachwoerter.md) | **Fachwörter eines Themas im Vokabelstil**: Karten, Test „Auswählen“ und „Schreiben“, Verlauf der Versuche. Eigene Blaupause `fachwoerter-boilerplate.html`, je Seite ändert sich nur ein Datenblock; `tools/fachwoerter_bauen.py` prüft die falschen Antworten. |
| [Handyquiz](profiles/handyquiz.md) | **Kurzer Selbsttest am Handy**: eine/mehrere richtige Antworten, wahr/falsch, bei jedem Start neu gemischt. Jeder Distraktor zeigt auf eine Fehlvorstellung, am Ende stehen Punkte und mögliche Denkfehler. Nichts gespeichert. Blaupause `handyquiz-boilerplate.html`, `tools/handyquiz_bauen.py` (ADR-0035). |
| [Lernspiel](profiles/lernspiel.md) | **Kurzes Spiel zum Üben** am Handy oder iPad: Escape-Room, Zielscheibe, Level-Abenteuer, Memory, 60-Sekunden-Challenge. Fünf Vorlagen in `templates/lernspiel/`, Spielregeln in ADR-0033 (Punkte je Runde, keine Ranglisten), Design v4 „Schule“. |

Jedes Profil ist eine eigene Markdown-Datei mit konkreten Beispielen, empfohlenen Modulen und Anti-Patterns.

> 🖥️ **Alles auf einer Seite**: [`UEBERSICHT.html`](UEBERSICHT.html) — die interaktive Übersicht aller Profile, Module und Bausteine (Filter + Suche, offline nutzbar, druckbar). Lokal öffnen oder als Link weitergeben.
>
> 📊 **Detaillierter Vergleich aller Profile**: [`profiles/UEBERSICHT.md`](profiles/UEBERSICHT.md) — mit Tabellen für Kontext (Klassenstufe/Fach/Zeit/Gerät), Mechaniken (welche Module), Entscheidungshilfe („Welches Profil nehme ich?"), Anti-Kombinationen und sinnvollen Profil-Mischungen.

---

## Was du im Repo findest

```
adr/                  Architecture Decision Records (universell)
profiles/             Einsatz-Profile (style-guide-artig)
templates/
  onepager-boilerplate.html    fertiges Template (interaktiv, mit Persistenz)
  mindmap-boilerplate.html     freie Mindmap (Äste umhängen, Aufgabenstellung je Thema)
  infoseite-boilerplate.html   schlankes Template für statische Info-Seiten
  praesentation-boilerplate.html  Beamer-Foliensatz (Design v4 „Schule“)
  fachwoerter-boilerplate.html Fachwörter-Training (Blaupause mit Datenblock)
  handyquiz-boilerplate.html   Handyquiz (Blaupause mit Datenblock, ADR-0035)
  lernspiel/                   fünf Lernspiel-Vorlagen (Design v4 „Schule“, ADR-0033)
  snippets/                    optionale Erweiterungs-Snippets
examples/             Echte Beispiel-Onepager pro Profil
lernspiele/           Katalog der Spielformen, Steckbriefe, Werkzeuge (füllen, testen), fertige Spiele
tools/
  lehrer-aggregator.html       JSON-Exporte mehrerer Schüler zusammenführen
  fachwoerter_bauen.py         Fachwörter-Training: Daten prüfen, Seite bauen
  fachwoerter_test.py          Fachwörter-Training im Browser durchspielen
  handyquiz_bauen.py           Handyquiz: Daten prüfen (Distraktor → Fehlvorstellung), Seite bauen
  handyquiz_test.py            Handyquiz im Browser durchspielen
  design_v4.py                 Fertige Seiten auf Design v4 „Schule“ umstellen (ADR-0038)
  ipad_nachruesten.py          Fertige Seiten auf ADR-0036 nachrüsten (Block im <style>, Foliensätze ausgenommen)
  ipad_pruefen.py              Jede Seite auf iPad/iPhone messen: Tippflächen, Schrift, Felder, Kontrast, Breite (ADR-0036)
  a4_pruefen.py                A4-Blätter messen und echt drucken: passt jedes Blatt auf eine Seite? (ADR-0040)
AI_GUIDE.md           Workflow für KI-Assistenten
CHECKLIST.md          Vor-Veröffentlichung-Checkliste
CONTRIBUTING.md       Wenn du beitragen willst
LICENSE               CC BY 4.0
```

## Beispiel-Onepager und Tools

Voll funktionsfähige Demos zum Anschauen und Kopieren:

| Demo | Profil | Was es zeigt |
|---|---|---|
| [loesungszettel-bruchrechnen-kl7](examples/loesungszettel-bruchrechnen-kl7.html) | Lösungszettel | XOR-Cipher: Lösung erscheint nur bei richtiger Antwort |
| [a4-blaetter-prozentrechnung-kl7](examples/a4-blaetter-prozentrechnung-kl7.html) | Arbeitsblatt (A4-Blätter) | Drei Blätter = drei Seiten in Druck und PDF; Vorschau zeigt zu volle Blätter (ADR-0040) |
| [erarbeitungsseite-photosynthese-kl8](examples/erarbeitungsseite-photosynthese-kl8.html) | Erarbeitungsseite | 5-Phasen-Lernpfad mit Gating und Quiz |
| [arbeitsheft-geometrie-kl7](examples/arbeitsheft-geometrie-kl7.html) | Digitales Arbeitsheft | Canvas-Stift-Eingabe für Konstruktionen |
| [worked-example-flaechenberechnung-kl6](examples/worked-example-flaechenberechnung-kl6.html) | Worked Examples | Drei-Stufen-Sequenz nach Sweller (Beispiel → Faded → Analog) |
| [fachwoerter-stammzellen-kl9](examples/fachwoerter-stammzellen-kl9.html) | Fachwörter-Training | Karten, zwei Tests, Verlauf; Daten in der `.json` daneben |
| [handyquiz-mitose-kl10](examples/handyquiz-mitose-kl10.html) | Handyquiz | 11 Fragen, 7 Fehlvorstellungen, Denkfehler am Ende; Daten in der `.json` daneben |
| [vokabeln-englisch-unit3](examples/vokabeln-englisch-unit3.html) | Vokabeln | Karteikarten-Flip, Marker, Filter, Shuffle |
| [differenzierung-prozentrechnung-kl7](examples/differenzierung-prozentrechnung-kl7.html) | Differenzierung | Drei Niveaus (★/★★/★★★) als Tabs |
| [lerntheke-bruchrechnen-kl7](examples/lerntheke-bruchrechnen-kl7.html) | Lerntheke | Aufgaben-Pool mit Pflicht/Wahl/Vertiefung + Filter |
| [reflexionstagebuch-woche](examples/reflexionstagebuch-woche.html) | Reflexionstagebuch | Textareas + Smiley-Skalen, keine Korrektur |
| [statistik-noten-kl7](examples/statistik-noten-kl7.html) | Statistik | Datentabelle mit Inline-SVG-Säulendiagramm |
| [kompetenzraster-prismen-kl8](examples/kompetenzraster-prismen-kl8.html) | Kompetenzraster | „Ich kann…"-Tabelle mit Pre/Post-Vergleich |
| [code-uebung-python-kl9](examples/code-uebung-python-kl9.html) | Code-Übungen | Python: Code lesen, vorhersagen, schreiben |
| [lesetext-bienen-kl7](examples/lesetext-bienen-kl7.html) | Lese-/Verständnistext | Sachtext mit Zeilennummern + gemischte Antwortformate |
| [hausaufgaben-mathe-kl6](examples/hausaufgaben-mathe-kl6.html) | Hausaufgaben-Auftrag | Multiplikation mit Zehnerzahlen, mit Datum-Abgabe |
| [klausurvorbereitung-mathe-kl8](examples/klausurvorbereitung-mathe-kl8.html) | Klausurvorbereitung | Themen-Filter + Schwierigkeitsgrad-Marker |
| [recherche-klimawandel-kl9](examples/recherche-klimawandel-kl9.html) | Recherche-Auftrag | 5-Phasen-Recherche mit Quellen-Karten und URL-Preview |
| [methoden-sq3r-kl8](examples/methoden-sq3r-kl8.html) | Methoden-Onepager | SQ3R-Lesemethode mit druckbarer Methoden-Karte |
| [stationenlernen-bruchrechnen-station3](examples/stationenlernen-bruchrechnen-station3.html) | Stationenlernen | Kompakte Station eines Bruchrechnungs-Zirkels |
| [lektuere-besuch-alte-dame](examples/lektuere-besuch-alte-dame.html) | Lektüre-Tagebuch | Dürrenmatt — Kapitel-Sektionen mit Figurenanalyse |
| [concept-map-photosynthese-kl8](examples/concept-map-photosynthese-kl8.html) | Concept Map | Drag-and-drop-Knoten mit Stift-Verbindungen |
| [flipped-classroom-bruchrechnen-kl6](examples/flipped-classroom-bruchrechnen-kl6.html) | Flipped Classroom | Video-basierte Stunden-Vorbereitung |
| [lernportfolio-halbjahr](examples/lernportfolio-halbjahr.html) | Lernportfolio | Listen-basierte Halbjahres-Sammelmappe (Schema v2): beliebig viele Einträge, Tag-Filter, CRUD |
| [infoseite-klassenfahrt](examples/infoseite-klassenfahrt.html) | Info-Seite | Statische Elterninfo zur Klassenfahrt: Sprungmarken, Eckdaten-Tabelle, Boxen, Stand-Datum, Footer — keine Eingaben, kein Speichern |
| [masseinheiten-umrechnungen-kl8](examples/masseinheiten-umrechnungen-kl8.html) | Selbstkorrigierender Drill | Maßeinheiten Kl. 8: datengetriebene Aufgabenkarten, Prüfen-Knopf mit Cooldown, Fehlversuch-Badge, Fortschrittsbalken, Jubel-Overlay — Lösungen werden zur Laufzeit gerechnet, nicht abgetippt |
| [beamer-prismen-oberflaeche-kl8](examples/beamer-prismen-oberflaeche-kl8.html) | Beamer-Präsentation | Oberfläche von Prismen Kl. 8: 14 Folien mit Titel-, Agenda-, Kapitel-, Impuls- und Timer-Folie, schrittweise aufgedeckter Herleitung, SVG-Netzskizze, Referenten-Notizen und Handout-Druck |
| [hantavirus-bio-kl8](examples/hantavirus-bio-kl8.html) | Erarbeitungsseite + Lesetext + Recherche | Viren und Hantavirus Kl. 8 (KLP NRW): 5-Phasen-Lernpfad mit Gating, SVG-Grafiken (Virus-Aufbau, Vermehrung, Antigen-Antikörper), Sachtext mit Zeilennummern, 4 Recherche-Aufträge mit Quellen-Karten, 6er-MC-Quiz |

Plus das **Lehrer-Auswertungs-Tool**:

- [tools/lehrer-aggregator.html](tools/lehrer-aggregator.html) — Standalone-HTML, mehrere JSON/HTML-Exporte einsammeln und aggregiert auswerten (Häufigkeiten, freie Antworten, Canvas-Galerie). Privacy: alles client-side, kein Server.

Drei Schichten Trennen Verantwortung:

```
Core-ADRs        ← gelten immer, für jeden Onepager
   ↓
Einsatz-Profile  ← gewichten die ADRs für eine konkrete Domäne
   ↓
Konkreter Onepager ← deine fertige .html-Datei
```

Details: [ADR-0024 Schichten-Modell](adr/0024-schichten-modell-profile.md).

---

## Mitwirken

Vorschläge, Korrekturen, neue Profile, neue Patterns — alles willkommen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md).

Du musst kein:e Softwareentwickler:in sein. Lehrer:innen, die ihre eigenen didaktischen Patterns beisteuern wollen, sind besonders willkommen.

---

## Tiefere Doku

### Alle Architecture Decision Records

| Nr. | Titel | Status |
|---|---|---|
| [0001](adr/0001-single-file-html-architektur.md) | Single-File-HTML-Architektur | Accepted |
| [0002](adr/0002-state-persistenz-localstorage.md) | State-Persistenz im localStorage | Accepted |
| [0003](adr/0003-json-export-import.md) | JSON-Export und -Import für Schülerergebnisse | Accepted |
| [0004](adr/0004-reset-funktion-mit-bestaetigung.md) | Reset-Funktion mit Bestätigungsdialog | Accepted |
| [0005](adr/0005-sticky-menue-ios-safe-area.md) | Sticky Top-Menü mit iOS Safe-Area-Beachtung | Accepted |
| [0006](adr/0006-responsives-layout.md) | Responsives Mobile-First-Layout | Accepted |
| [0007](adr/0007-druck-pdf-optimierung.md) | Druck- und PDF-Optimierung (A4) | Accepted |
| [0008](adr/0008-design-system.md) | Konsistentes Design-System | Superseded by [0022](adr/0022-design-system-v2.md) |
| [0009](adr/0009-barrierefreiheit-lesbarkeit.md) | Barrierefreiheit und Lesbarkeit | Accepted |
| [0010](adr/0010-loesungs-huerde.md) | Lösungs-Hürde (gestufter Reveal: Tipp + Lösung) | Accepted |
| [0011](adr/0011-selbst-korrektur.md) | Selbst-Korrektur statt nur Lösungsvergleich | Accepted |
| [0012](adr/0012-gamification.md) | Gamification (sanft, nicht-kompetitiv) | Accepted |
| [0013](adr/0013-quiz-hardening.md) | Quiz-Hardening (Antworten nicht im Klartext) | Accepted |
| [0015](adr/0015-inhalts-boxen.md) | Inhalts-Boxen (Merke, Tipp, Achtung …) | Accepted |
| [0017](adr/0017-save-status-toast.md) | Save-Status-Indikator und Toast-Feedback | Accepted |
| [0018](adr/0018-aufgaben-karten.md) | Aufgaben-Karten — visuelle Struktur | Accepted |
| [0019](adr/0019-canvas-stift-modul.md) | Canvas-Stift-Modul (Pointer-Events, Apple Pencil) | Accepted |
| [0020](adr/0020-html-export-eingebetteter-state.md) | HTML-Export mit eingebettetem State | Accepted |
| [0021](adr/0021-pdf-export-inline.md) | PDF-Export mit inline html2canvas + jsPDF | Accepted |
| [0022](adr/0022-design-system-v2.md) | Aktualisiertes Design-System (Editorial) | Superseded by [0038](adr/0038-design-system-v4-schule.md) (Aussehen) |
| [0023](adr/0023-a4-druck-und-preview.md) | A4-Druck-Layout und A4-Preview-Modus | Accepted |
| [0024](adr/0024-schichten-modell-profile.md) | Schichten-Modell: Core-ADRs + Einsatz-Profile (Meta) | Accepted |
| [0026](adr/0026-tabellen-eingaben.md) | Tabellen-Eingaben (editierbare Tabellen) | Accepted |
| [0027](adr/0027-datum-zeit-eingaben.md) | Datum/Zeit-Eingaben | Accepted |
| [0025](adr/0025-lernportfolio-persistenz.md) | Lernportfolio-Persistenz (Listen-basiertes Schema v2) | Accepted |
| [0028](adr/0028-worked-examples.md) | Worked-Examples-Pattern (Lösungsbeispiele nach Sweller) | Accepted |
| [0029](adr/0029-audio-aufnahmen.md) | Audio-Aufnahmen via MediaRecorder API | Accepted |
| [0030](adr/0030-statische-infoseiten.md) | Statische Info-Seiten-Variante (Persistenz optional) | Accepted |
| [0031](adr/0031-design-system-v3-signal.md) | Design-System v3 „Signal" (Bildschirm und Projektion) | Superseded by [0038](adr/0038-design-system-v4-schule.md) (Aussehen) |
| [0032](adr/0032-praesentations-variante.md) | Präsentations-Variante (Beamer-Foliensatz) | Accepted |
| [0033](adr/0033-lernspiele.md) | Lernspiele (Spiel-Variante mit begrenzten Spielmechaniken) | Proposed |
| [0034](adr/0034-tor-nur-an-geprueften-antworten.md) | Ein Tor öffnet nur an geprüften, richtigen Antworten | Accepted |
| [0035](adr/0035-handyquiz-fehlvorstellungen.md) | Handyquiz: Distraktoren zeigen auf Fehlvorstellungen | Proposed |
| [0036](adr/0036-apple-leitlinien-ipad-iphone.md) | Apple-Leitlinien: iPad zuerst, iPhone danach (Schrift, Tippflächen, Scribble, Pencil, Kontrast, Prüfskript) | Accepted |
| [0037](adr/0037-htmlshare-plattformregeln-speichern.md) | HTML-Share: Speichern über den Server, kein Export und kein Namensfeld dort, Vorrang nach Thema | Accepted |
| [0038](adr/0038-design-system-v4-schule.md) | Design-System v4 „Schule“: Schulblau #2460AE, hell, flach, eckig; ein Hauptknopf, Rot nur für Löschen | Accepted |
| [0039](adr/0039-video-karte-statt-einbettung.md) | Videos von YouTube und Vimeo als Video-Karte, nie direkt eingebettet; auf HTML-Share nur Link | Accepted |
| [0040](adr/0040-a4-blaetter.md) | A4-Blätter (optional): `data-a4="blaetter"`, je `section.a4-blatt` eine Seite in Druck und PDF, Vorschau = Druck, Prüfskript | Accepted |

| Status | Bedeutung |
|---|---|
| **Accepted** | Aktiv gültig, wird angewendet |
| **Proposed** | Vorgeschlagen, noch nicht endgültig |
| **Superseded by ADR-XXXX** | Durch neuere Entscheidung ersetzt |

### URL-Parameter, die jeder Onepager versteht

| Parameter | Wirkung |
|---|---|
| `?layout=a4` | A4-Druck-Vorschau auf dem Bildschirm (was du siehst, ist was aus dem Drucker kommt) |
| `?solutions=1` | Lehrer-Modus: alle Tipps und Lösungen sofort sichtbar (für Lehrer-Lösungsblatt-Druck) |

Lassen sich kombinieren: `?layout=a4&solutions=1` → druckfertiges Lehrer-Lösungsblatt.

### Neue ADR oder neues Profil anlegen

- **ADR**: [`adr/template.md`](adr/template.md) kopieren → nächste freie Nummer → in die Übersicht oben ergänzen
- **Profil**: [`profiles/_template.md`](profiles/_template.md) kopieren → Slug vergeben → in `AI_GUIDE.md` und README-Tabelle ergänzen

---

## Lizenz

Creative Commons Namensnennung 4.0 International ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de)).

Du darfst die Inhalte teilen, anpassen und auch kommerziell nutzen — solange du die ursprüngliche Quelle nennst. Siehe [LICENSE](LICENSE) für den vollständigen Text.
