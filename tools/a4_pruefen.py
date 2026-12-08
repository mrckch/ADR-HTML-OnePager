#!/usr/bin/env python3
"""A4-Blätter prüfen (ADR-0040).

Für Seiten mit <body data-a4="blaetter">: Passt jedes <section class="a4-blatt"> auf eine A4-Seite?

  1. Misst in der A4-Vorschau (?layout=a4) jedes Blatt mit window.a4Pruefen() der Vorlage:
     Höhe und freier Platz in mm (nutzbar 261 mm bei 18 mm Rand).
  2. Druckt die Seite wie Strg+P (Chromium, A4, CSS-Seitengröße) und zählt die PDF-Seiten:
     Es müssen genau so viele sein wie Blätter.

Seiten ohne Blatt-Modus: nur die Seitenzahl im Druck, kein Fehler.

Aufruf:  python tools/a4_pruefen.py seite.html [weitere.html …]
         --pdf ORDNER       legt den Druck je Seite als PDF ab (zum Ansehen)
         --loesungen        zusätzlich mit ?solutions=1 (Lehrer-Lösungsblatt) drucken und zählen
Braucht playwright (chromium) und pypdf. Exit-Code 1, wenn ein Blatt zu voll ist oder die
Seitenzahl nicht stimmt.

Grenzen: gemessen wird mit den Eingaben, wie sie in der Datei stehen (leer). Aufgedeckte Lösungen
und lange Antworten können ein knappes Blatt im Druck überlaufen lassen – lieber 10 mm frei lassen.
"""
import argparse
import io
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright
from pypdf import PdfReader

KNAPP_MM = 10   # weniger frei → Hinweis (kein Fehler)


def druckseiten(page, url, ziel=None):
    page.goto(url)
    page.wait_for_load_state("load")
    page.emulate_media(media="print")
    daten = page.pdf(format="A4", prefer_css_page_size=True)
    page.emulate_media(media="screen")
    if ziel:
        Path(ziel).write_bytes(daten)
    return len(PdfReader(io.BytesIO(daten)).pages)


def pruefen(browser, datei, pdf_ordner, mit_loesungen):
    pfad = Path(datei).resolve()
    url = pfad.as_uri()
    page = browser.new_page(viewport={"width": 1200, "height": 1000})
    fehler_js = []
    page.on("pageerror", lambda e: fehler_js.append(str(e)))
    probleme, hinweise = [], []

    page.goto(url + "?layout=a4")
    page.wait_for_load_state("load")
    page.evaluate("() => document.fonts ? document.fonts.ready : null")
    modus = page.evaluate("() => document.body.dataset.a4 || ''")
    blaetter = None
    if modus == "blaetter":
        if not page.evaluate("() => typeof window.a4Pruefen === 'function'"):
            probleme.append("a4Pruefen() fehlt – Seite nicht aus der aktuellen Vorlage gebaut (ADR-0040)")
        else:
            blaetter = page.evaluate("() => window.a4Pruefen()") or []
            if not blaetter:
                probleme.append('data-a4="blaetter" gesetzt, aber kein <section class="a4-blatt">')
            if page.evaluate("() => document.querySelectorAll('.page-break-hint').length"):
                probleme.append(".page-break-hint im Blatt-Modus – entfernen, die Blätter trennen selbst")

    ziel = None
    if pdf_ordner:
        Path(pdf_ordner).mkdir(parents=True, exist_ok=True)
        ziel = Path(pdf_ordner) / (pfad.stem + ".pdf")
    seiten = druckseiten(page, url, ziel)

    print(f"\n{pfad.name}")
    if blaetter is not None:
        for b in blaetter:
            zeile = f"  Seite {b['seite']}: {b['hoehe_mm']} mm, frei {b['frei_mm']} mm"
            if b["frei_mm"] < 0:
                zeile += f"  ← {-b['frei_mm']} mm zu voll"
                probleme.append(f"Seite {b['seite']} ist {-b['frei_mm']} mm zu voll")
            elif b["frei_mm"] < KNAPP_MM:
                zeile += "  (knapp)"
                hinweise.append(f"Seite {b['seite']} knapp ({b['frei_mm']} mm frei)")
            print(zeile)
        print(f"  Druck: {seiten} Seiten, Blätter: {len(blaetter)}")
        if blaetter and seiten != len(blaetter):
            probleme.append(f"Druck hat {seiten} Seiten statt {len(blaetter)}")
        if mit_loesungen and blaetter:
            ls = druckseiten(page, url + "?solutions=1",
                             (Path(pdf_ordner) / (pfad.stem + "_loesungen.pdf")) if pdf_ordner else None)
            print(f"  Druck mit Lösungen: {ls} Seiten")
            if ls != len(blaetter):
                hinweise.append(f"mit Lösungen {ls} Seiten statt {len(blaetter)} (Lösungsblatt läuft über)")
    else:
        print(f"  kein A4-Blatt-Modus; Druck: {seiten} Seiten")
    if ziel:
        print(f"  PDF: {ziel}")
    for f in fehler_js:
        probleme.append(f"Skriptfehler: {f}")
    for h in hinweise:
        print(f"  Hinweis: {h}")
    for p in probleme:
        print(f"  FEHLER: {p}")
    page.close()
    return not probleme


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dateien", nargs="+")
    ap.add_argument("--pdf", metavar="ORDNER")
    ap.add_argument("--loesungen", action="store_true")
    args = ap.parse_args()
    ok = True
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for d in args.dateien:
            ok &= pruefen(browser, d, args.pdf, args.loesungen)
        browser.close()
    print("\nAlles ok." if ok else "\nEs gibt Fehler.")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
