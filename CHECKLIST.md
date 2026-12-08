# Pre-Publish-Checkliste für HTML-Onepager

Vor dem Hochladen jeden Onepager einmal durchgehen. Abgeleitet aus den
„Folgewirkungen"-Abschnitten der [ADRs](adr/) und den [profiles/](profiles/).

## 0. Profil-Konformität (ADR-0024)

- [ ] Einsatzgebiet ist klar — passendes Profil aus [profiles/](profiles/) gewählt
- [ ] Profil-spezifische didaktische Entscheidungen umgesetzt (z. B. Lösungs-Cipher beim Lösungszettel, Canvas beim Arbeitsheft, Gating bei der Erarbeitungsseite)
- [ ] Sperrt die Seite Sektionen: Jedes Tor hängt an mindestens einer prüfbaren, richtig zu lösenden Tor-Frage zum Kern der Sektion; kein Tor öffnet durch Freitext oder bloßes Ausfüllen; in der Konsole keine Warnung „ADR-0034" ([ADR-0034](adr/0034-tor-nur-an-geprueften-antworten.md))
- [ ] Empfohlene Module aus dem Profil aktiviert, nicht empfohlene deaktiviert/weggelassen
- [ ] Aufgaben-Pattern folgt dem Profil-Beispiel
- [ ] Keine Anti-Patterns aus dem Profil verwendet

- [ ] **Genau ein Design-System pro Datei** (ADR-0031): Arbeitsblatt und Info-Seite in v2 (Navy/Gold/Serif), Beamer-Foliensatz in v3 „Signal" (Blau/Orange/Display) — niemals gemischt

> **Lernspiel (ADR-0033)?** Es entfallen die Abschnitte zu State, Export, Aufgaben-Karten, Quiz und Druck. Stattdessen prüfen: aus einer Vorlage in `templates/lernspiel/` (nur `ANPASSEN` geändert), `lernspiele/basis/test.py` meldet `ok`, keine Rangliste und keine Namenseingabe, Punkte nur je Runde, Zeitlimit nur in der Challenge, kein Abzug und kein „Game over“, Tipp nach Fehler, Bestwert nur lokal, keine Figuren oder Welten aus kommerziellen Spielen, bei 390 px Breite kein waagerechtes Scrollen.

> **Info-Seite (ADR-0030)?** Wenn es eine reine, statische Info-Seite ist (Template `infoseite-boilerplate.html`, Profil [`infoseite.md`](profiles/infoseite.md)), **entfallen die Abschnitte 2 (State-Persistenz) und alle Aufgaben-/Quiz-/Canvas-Checks** — es gibt keine Eingaben. Relevant bleiben: Grundgerüst (1), Top-Menü/iOS (3), Responsiv (4), Druck/A4 (siehe unten), Barrierefreiheit. Zusätzlich prüfen: **Stand-Datum aktuell**, Sprungmarken funktionieren, Kontakt/Footer ausgefüllt.

## 1. Grundgerüst (ADR-0001, ADR-0008)

- [ ] Datei ist eine einzige, eigenständige `.html`-Datei (keine externen JS/CSS/Schriftarten)
- [ ] Bilder sind als SVG inline oder als optimiertes Base64-Image eingebettet
- [ ] Design-Tokens (`--bg`, `--fg`, `--space-*` etc.) sind vorhanden und werden konsistent verwendet
- [ ] Keine willkürlichen Farb-/Abstandswerte im CSS — alles über Tokens

## 2. State-Persistenz (ADR-0002, ADR-0003, ADR-0004)

- [ ] `ONEPAGER_SLUG` ist auf einen **eindeutigen** Wert für diesen Onepager gesetzt
- [ ] `SCHEMA_VERSION` ist definiert; bei Änderung der Datenstruktur erhöht
- [ ] Auto-Save funktioniert bei jeder Eingabe (kurzer Test mit Reload)
- [ ] Export erzeugt eine valide JSON-Datei mit korrektem Dateinamen
- [ ] Import lädt die Daten und füllt die UI; abweichender Slug/Version werden abgelehnt
- [ ] Reset-Dialog erscheint mit Bestätigungsfrage, **nicht** `window.confirm`
- [ ] Nach Reset ist `localStorage` leer und UI auf Default-Werten

## 3. Top-Menü und iOS (ADR-0005)

- [ ] `<meta name="viewport" … viewport-fit=cover>` ist gesetzt
- [ ] `env(safe-area-inset-*)` als Body-Padding vorhanden
- [ ] Topbar bleibt beim Scrollen oben sichtbar (`position: sticky`)
- [ ] Auf iPhone getestet: Menü nicht unter Notch/Statusleiste verdeckt
- [ ] Buttons sind mindestens 44×44 px groß (misst `tools/ipad_pruefen.py`)
- [ ] Auf schmalen Screens: Button-Labels brechen nicht unschön um

## 4. Responsives Layout (ADR-0006)

- [ ] Test auf Smartphone-Breite (≤ 400 px): kein horizontaler Scrollbalken
- [ ] Test auf Tablet (~ 768 px): Layout wirkt aufgeräumt, nicht zu schmal
- [ ] Test auf Desktop (≥ 1024 px): Inhalt zentriert, max. ~ 800 px breit
- [ ] Browser-Zoom auf 200 % bricht das Layout nicht
- [ ] Tabellen sind in `overflow-x: auto`-Wrapper, scrollen statt auszubrechen

## 5. Druck / A4 (ADR-0007, ADR-0023)

- [ ] **A4-Vorschau auf Bildschirm** geprüft: URL um `?layout=a4` ergänzen oder Topbar-Button „A4-Vorschau" klicken
- [ ] Seitenumbrüche durch `.page-break-hint` bewusst gesetzt — keine wichtigen Inhalte zerschnitten (ohne A4-Blätter)
- [ ] **A4-Blätter** (ADR-0040, nur wenn `data-a4="blaetter"`): `python tools/a4_pruefen.py <datei>` meldet „Alles ok.“ – jedes Blatt passt, Druck hat so viele Seiten wie Blätter; je Blatt möglichst ≥ 10 mm frei; kein `.page-break-hint`
- [ ] Aufgaben-Karten passen jeweils auf eine Seite (sonst aufteilen)
- [ ] Tabellen, Boxen, Quiz-Fragen werden nicht zwischen zwei Seiten getrennt
- [ ] Keine Überschriften am Seitenende getrennt vom Folgeabschnitt
- [ ] Druckvorschau (`Strg/Cmd + P`) sieht aus wie die A4-Vorschau
- [ ] Topbar, Modals, Toast werden **nicht** gedruckt
- [ ] Schülerantworten in Inputs/Textareas sind im Druck sichtbar
- [ ] Lehrer-Lösungsblatt getestet: URL mit `?solutions=1` → alle Tipps und Lösungen sichtbar im Druck

## 6. Barrierefreiheit (ADR-0009)

- [ ] `<html lang="de">` (oder passende Sprache)
- [ ] Sinnvolle Überschriftenhierarchie: genau **ein** `<h1>`, danach `<h2>`/`<h3>`
- [ ] Alle Formularfelder haben ein `<label>` (verknüpft via `for=`)
- [ ] Alle `<img>` haben `alt`-Attribut (dekorativ → `alt=""`)
- [ ] Tab-Reihenfolge durchgehen: alle interaktiven Elemente erreichbar, logisch sortiert
- [ ] `Esc` schließt Modal-Dialoge
- [ ] Fokus-Outline (`*:focus-visible`) ist sichtbar — nicht entfernt
- [ ] Farbkontraste prüfen (z. B. WebAIM Contrast Checker): Text ≥ 4.5:1
- [ ] Im System-Dark-Mode testen: lesbar, Kontraste passen
- [ ] `prefers-reduced-motion`-Block vorhanden
- [ ] Texte: kurze Absätze, klare Sprache, keine Blocksatz-Lücken (linksbündig)

## 7. Letzter Cross-Browser-Smoke-Test

- [ ] Chrome / Edge (Desktop)
- [ ] Safari (iOS — echtes Gerät oder iOS-Simulator)
- [ ] Firefox (Desktop)
- [ ] Sticky-Menü, Modal, Export/Import in jedem Browser kurz angetippt

## 6b. HTML-Share (ADR-0037)

- [ ] Kein `localStorage`/`sessionStorage`/Cookie auf pages.lernix.site (Speicher-Helfer der Vorlage benutzt)
- [ ] Kein Export, kein Namensfeld auf HTML-Share; nichts nur für Lehrkräfte im Quelltext
- [ ] Nichts von Dritten nachgeladen (keine Web-Schriften, Tracker, eingebetteten Videos); kein `http://`
- [ ] Video von YouTube/Vimeo nur als Video-Karte **ohne Skript** (Link, neuer Tab, Hinweissatz); kein `<iframe>`, kein Vorschaubild vom Anbieter; Aufgaben auch ohne das Video lösbar (ADR-0039)
- [ ] Nach dem Hochladen: Datenschutz-Bericht ohne Befund

## 7a. iPad-Test (ADR-0036)

Erst messen: `python3 tools/ipad_pruefen.py seite.html` muss „Alles ok.“ melden (iPad hoch/quer, geteilte
Ansicht 320 px, iPhone; hell, dunkel, Kontrast erhöhen). Dann einmal am echten iPad:

- [ ] Hoch- und Querformat, geteilte Ansicht (Seite neben einer anderen App): nichts abgeschnitten, kein waagerechtes Scrollen
- [ ] Einstellungen › Anzeige & Helligkeit › Textgröße auf groß: Seite wächst mit, nichts überlappt
- [ ] Bedienungshilfen › Anzeige & Textgröße › „Kontrast erhöhen“ und „Bewegung reduzieren“ an: lesbar, keine Animationen
- [ ] Dunkelmodus: alles lesbar, Aufgabennummer, Dialoge heller als die Seite
- [ ] Mit dem Pencil in ein Antwortfeld schreiben (Scribble): Feld springt nicht, Text kommt an
- [ ] Zahl mit Komma eintippen (Zahlentastatur erscheint) → Rückmeldung stimmt
- [ ] Fachbegriff eintippen: keine Autokorrektur, kein Großbuchstabe am Anfang
- [ ] Zeichenfläche (wenn vorhanden): Hand auflegen malt nicht, ↶ holt Gelöschtes zurück
- [ ] Zur anderen App wechseln und zurück: Eingaben noch da, Timer pausiert
- [ ] Einmal auf dem iPhone: Antippen eines Felds zoomt nicht, Menü erreichbar
- [ ] Texte sagen „tippe“, Knöpfe beginnen mit einem Verb, kein „OK“-Dialog

## 7b. Canvas / Export-Module (wenn aktiv)

- [ ] **Canvas-Modul** (ADR-0019): pro Canvas eindeutiges `data-state`, Höhe ≥ 240 px, Touch-Action verifiziert (kein iPad-Scroll beim Zeichnen)
- [ ] **HTML-Export** (ADR-0020): Datei mit Antworten erzeugen, in neuem Tab öffnen — werden alle Eingaben (auch Canvas-Zeichnungen) wiederhergestellt?
- [ ] **PDF-Export** (ADR-0021, falls Snippet einkopiert): A4-Vorschau prüfen, PDF erzeugen, in GoodNotes/Reader öffnen — sieht's korrekt aus?
- [ ] Wenn Profil sensibel ist (Reflexion, Kompetenzraster): HTML-Export-Button mit Datenschutz-Hinweis versehen

## 7c. Beamer-Foliensatz (ADR-0032, wenn es eine Präsentation ist)

Für Foliensätze entfallen die Abschnitte 2 (State-Persistenz) und alle Aufgaben-/Quiz-Checks. Stattdessen:

- [ ] **Aus der letzten Reihe angesehen** — der einzige verlässliche Lesbarkeitstest. Mindestens einmal im echten Raum, mit dem echten Beamer
- [ ] **Clicker getestet**: `Bild auf` / `Bild ab` blättern vor und zurück (nicht nur die Pfeiltasten am Laptop)
- [ ] **Seitenverhältnis** passt zum Raum — `data-format="16:9"` oder `"4:3"`, keine schwarzen Balken links und rechts *und* oben und unten
- [ ] **Thema hell** beim Start, auch wenn der Laptop im Dark Mode läuft (`t` schaltet auf dunkel / hohen Kontrast)
- [ ] Jede Folie: **ein Gedanke, höchstens ~6 Zeilen**; nichts, was vorgelesen werden müsste
- [ ] **Schritte** (`.schritt`) decken in der richtigen Reihenfolge auf; die Lösung ist immer ein eigener Schritt
- [ ] **Referenten-Notizen** (`n`) bei allen Folien gefüllt, bei denen die Regie nicht selbsterklärend ist
- [ ] **Timer-Folien** starten beim Aufrufen und zeigen die richtige Zeit
- [ ] **Stift-Overlay** (`z`) zeichnet auf dem Präsentationsgerät sauber (Maus, Touch oder Stift)
- [ ] **Handout gedruckt** geprüft: `?layout=handout`, alle Schritte aufgedeckt, Notizenspalte lesbar, keine zerschnittenen Folien
- [ ] **Vollbild** (`f`) zeigt keine Browser-Leiste; die Steuerleiste blendet sich nach wenigen Sekunden aus
- [ ] Ein Reload (`F5`) landet wieder auf derselben Folie (Hash `#/n`)

## 8. Veröffentlichung

- [ ] Datei-Name aussagekräftig und URL-freundlich (`thema-stichwort-vYY-MM.html`)
- [ ] Hoster: Datei ist über den Link erreichbar
- [ ] Link einmal selbst auf dem Handy geöffnet (nicht nur Desktop)
- [ ] Eigener Stichprobentest: Eingabe → Reload → Eingabe noch da?

---

Wenn alle Punkte abgehakt sind: 🎉 Der Onepager ist bereit für den Klassensatz.
