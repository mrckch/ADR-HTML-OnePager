#!/usr/bin/env python3
"""iPad-/iPhone-Prüfung für Onepager (ADR-0036).

Lädt eine oder mehrere HTML-Dateien in Geräte-Ansichten (iPad hoch/quer, Split View, iPhone) und
in hell, dunkel und „Kontrast erhöhen“ und prüft, was Apples Human Interface Guidelines verlangen:

  - keine Skriptfehler
  - kein waagerechtes Scrollen der Seite
  - Tippflächen mindestens 44 × 44 (Links im Fließtext ausgenommen)
  - Schrift nicht unter 11 px, Grundschrift mindestens 16 px
  - Eingabefelder mindestens 16 px (sonst zoomt Safari auf dem iPhone ins Feld)
  - Textkontrast mindestens 4,5 : 1 (große Schrift 3 : 1), im Dunkelmodus Hinweis unter 7 : 1

Aufruf:  python tools/ipad_pruefen.py templates/onepager-boilerplate.html [weitere.html …]
         --bilder ORDNER   legt je Ansicht ein Bildschirmfoto ab
         --nur iphone      nur eine Ansicht (ipad-hoch, ipad-quer, split, iphone)
Braucht playwright (chromium; webkit wird genommen, wenn es läuft). Exit-Code 1 bei Fehlern.

Grenzen: Chromium ist nicht Safari. Dynamic Type (-apple-system-body), Scribble, Pencil-Druck und
der Auto-Zoom lassen sich nur am Gerät prüfen — dafür die Liste „iPad-Test“ in CHECKLIST.md.
"""
import argparse
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ANSICHTEN = {
    "ipad-hoch": dict(viewport={"width": 820, "height": 1180}, device_scale_factor=2),
    "ipad-quer": dict(viewport={"width": 1180, "height": 820}, device_scale_factor=2),
    "split":     dict(viewport={"width": 320, "height": 1180}, device_scale_factor=2),
    "iphone":    dict(viewport={"width": 390, "height": 844}, device_scale_factor=3),
}
MODI = [("hell", "light", "no-preference"), ("dunkel", "dark", "no-preference"),
        ("kontrast", "light", "more"), ("kontrast-dunkel", "dark", "more")]

MESSEN = r"""
() => {
  const sichtbar = el => {
    const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'
      && !el.closest('[hidden], [aria-hidden="true"], .modal[hidden]');
  };
  const name = el => {
    const t = (el.getAttribute('aria-label') || el.textContent || el.value || el.id || '').trim();
    return `${el.tagName.toLowerCase()}${el.className && typeof el.className === 'string'
      ? '.' + el.className.trim().split(/\s+/)[0] : ''} „${t.slice(0, 30)}“`;
  };
  const out = { klein: [], schrift: [], felder: [], kontrast: [], basis: 0, ueberlauf: 0 };
  out.basis = parseFloat(getComputedStyle(document.body).fontSize);
  out.ueberlauf = document.documentElement.scrollWidth - window.innerWidth;

  // Tippflächen
  const ziele = document.querySelectorAll('button, a[href], select, input, textarea, [role="button"], summary');
  for (const el of ziele) {
    if (!sichtbar(el)) continue;
    if (el.tagName === 'A' && getComputedStyle(el).display === 'inline') {
      // Link im Fließtext (umgebender Text deutlich länger als der Link) zählt nicht als Tippfläche
      const umgebung = (el.parentElement?.textContent || '').trim().length;
      if (el.closest('p, li, td') || umgebung > (el.textContent || '').trim().length + 20) continue;
    }
    if (el.type === 'file' && el.classList.contains('visually-hidden')) continue;
    let r = el.getBoundingClientRect();
    if (el.type === 'checkbox' || el.type === 'radio') {
      // zählt die Zeile/das Label, das die Tippfläche bildet
      const lab = (el.id && document.querySelector(`label[for="${el.id}"]`)) || el.closest('label');
      const zeile = el.parentElement;
      const rl = lab ? lab.getBoundingClientRect() : r, rz = zeile.getBoundingClientRect();
      r = { width: Math.max(rl.width, rz.width), height: Math.max(rl.height, Math.min(rz.height, 200)) };
    }
    if (r.width < 43.5 || r.height < 43.5)
      out.klein.push(`${name(el)} ${Math.round(r.width)}×${Math.round(r.height)}`);
  }

  // Schriftgrößen und Kontrast an Textknoten
  const farbe = s => { const m = s.match(/[\d.]+/g); return m ? m.map(Number) : null; };
  const lum = ([r, g, b]) => { const f = c => (c /= 255) <= .03928 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4;
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b); };
  const hintergrund = el => {
    for (let e = el; e; e = e.parentElement) {
      const s = getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage !== 'none') return null;   // Verlauf/Bild: nicht messbar
      const c = farbe(s.backgroundColor);
      if (c && (c.length < 4 || c[3] > .9)) return c.slice(0, 3);
      if (c && c[3] > 0) return null;                                     // halbtransparent: nicht messbar
    }
    return [255, 255, 255];
  };
  const gesehen = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const n = walker.currentNode; if (!n.textContent.trim()) continue;
    const el = n.parentElement; if (!el || gesehen.has(el) || !sichtbar(el)) continue;
    if (el.closest('script, style, noscript, canvas, svg')) continue;
    gesehen.add(el);
    const s = getComputedStyle(el), fs = parseFloat(s.fontSize);
    if (fs < 11) out.schrift.push(`${name(el)} ${fs}px`);
    const fg = farbe(s.color), bg = hintergrund(el);
    if (!fg || !bg || (fg.length > 3 && fg[3] < .9)) continue;
    const L1 = lum(fg.slice(0, 3)), L2 = lum(bg), k = (Math.max(L1, L2) + .05) / (Math.min(L1, L2) + .05);
    const gross = fs >= 24 || (fs >= 18.6 && parseInt(s.fontWeight) >= 700);
    const soll = gross ? 3 : 4.5;
    if (k < soll) out.kontrast.push(`${name(el)} ${k.toFixed(2)}:1 (soll ${soll})`);
    else if (k < 7 && !gross) out.kontrast.push(`~${name(el)} ${k.toFixed(2)}:1`);  // nur Hinweis
  }

  // Eingabefelder
  for (const el of document.querySelectorAll('input, textarea, select')) {
    if (!sichtbar(el) || ['checkbox', 'radio', 'file', 'range', 'color'].includes(el.type)) continue;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < 16) out.felder.push(`${name(el)} ${fs}px`);
  }
  return out;
}
"""


VOLL = "--voll" in sys.argv


def pruefe(browser, datei: Path, ansichten, bilder: Path | None):
    fehler = 0
    print(f"\n=== {datei.name}")
    for an in ansichten:
        for modus, schema, kontrast in MODI:
            if an != "ipad-hoch" and modus != "hell":
                continue  # Modi nur einmal (iPad hoch), Größen nur hell — spart Zeit
            ctx = browser.new_context(**ANSICHTEN[an], is_mobile=True, has_touch=True,
                                      color_scheme=schema, locale="de-DE")
            pg = ctx.new_page()
            js = []
            pg.on("pageerror", lambda e: js.append(str(e)))
            pg.emulate_media(color_scheme=schema, contrast=kontrast)
            pg.goto(datei.resolve().as_uri())
            pg.wait_for_timeout(300)
            m = pg.evaluate(MESSEN)
            probleme = []
            if js: probleme.append(("F", "Skriptfehler: " + "; ".join(js[:3])))
            if m["ueberlauf"] > 1: probleme.append(("F", f"Seite scrollt waagerecht ({m['ueberlauf']} px)"))
            if modus == "hell":
                if m["basis"] < 16: probleme.append(("F", f"Grundschrift {m['basis']} px (Apple: 17)"))
                for k in m["klein"]: probleme.append(("F", "Tippfläche < 44: " + k))
                for s in m["schrift"]: probleme.append(("F", "Schrift < 11 px: " + s))
                for f in m["felder"]: probleme.append(("F", "Feld < 16 px (iPhone zoomt): " + f))
            for k in m["kontrast"]:
                if k.startswith("~"):
                    if schema == "dark": probleme.append(("H", "Dunkel unter 7:1: " + k[1:]))
                else:
                    probleme.append(("F", "Kontrast: " + k))
            # gleiche Meldungen zusammenfassen
            gesehen, zeilen = {}, []
            for art, txt in probleme:
                gesehen[(art, txt)] = gesehen.get((art, txt), 0) + 1
            for (art, txt), n in gesehen.items():
                zeilen.append(f"  {'FEHLER' if art == 'F' else 'Hinweis'}  {txt}{f'  (×{n})' if n > 1 else ''}")
            fehler += sum(1 for a, _ in gesehen if a == "F")
            status = "ok" if not zeilen else f"{sum(1 for a,_ in gesehen if a=='F')} Fehler"
            print(f"- {an:9} {modus:15} {status}")
            for z in (zeilen if VOLL else zeilen[:25]): print(z)
            if len(zeilen) > 25 and not VOLL: print(f"  … {len(zeilen) - 25} weitere")
            if bilder:
                bilder.mkdir(parents=True, exist_ok=True)
                pg.screenshot(path=str(bilder / f"{datei.stem}_{an}_{modus}.png"), full_page=False)
            ctx.close()
    return fehler


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dateien", nargs="+", type=Path)
    ap.add_argument("--bilder", type=Path)
    ap.add_argument("--nur", choices=list(ANSICHTEN))
    ap.add_argument("--voll", action="store_true", help="alle Meldungen statt der ersten 25")
    a = ap.parse_args()
    ansichten = [a.nur] if a.nur else list(ANSICHTEN)
    with sync_playwright() as p:
        try:
            browser = p.webkit.launch()
            print("Browser: WebKit (wie Safari)")
        except Exception:
            browser = p.chromium.launch()
            print("Browser: Chromium (WebKit fehlt hier – Safari-Eigenheiten am Gerät prüfen)")
        summe = sum(pruefe(browser, d, ansichten, a.bilder) for d in a.dateien)
        browser.close()
    print(f"\n{summe} Fehler" if summe else "\nAlles ok.")
    sys.exit(1 if summe else 0)


if __name__ == "__main__":
    main()
