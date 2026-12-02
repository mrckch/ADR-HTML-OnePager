#!/usr/bin/env python3
"""Fertige Onepager auf ADR-0036 (iPad zuerst, iPhone danach) nachrüsten, ohne den Inhalt anzufassen.

Fügt am Ende des letzten <style> einen Block ein:
  - Grundschrift 17 und Textgröße des Geräts (Dynamic Type), im Druck wie vorher
  - Tippflächen ≥ 44, Felder ≥ 16 px (kein Auto-Zoom auf dem iPhone), Hover nur mit Maus
  - Token des alten Design-Systems v2 nur dann ersetzen, wenn die Seite noch den alten Wert hat
    (--blue #4A90D9, --red #C0645A, --fs-* in px, dunkles --navy #6c84c4, --fg-muted #a8aeb6)
  - Text auf Gold (.aufgabe__nr) dunkel, auch im Dunkelmodus

Beamer-Foliensätze (ADR-0032) bleiben unberührt. Zweimal laufen lassen schadet nicht (Kennung im Block).

Aufruf:  python3 tools/ipad_nachruesten.py seite.html [weitere …]   (ändert die Dateien)
         --probe   nur anzeigen, was geändert würde
         --erneuern  einen schon eingefügten Block durch die aktuelle Fassung ersetzen
Danach:  python3 tools/ipad_pruefen.py seite.html
"""
import re
import sys
from pathlib import Path

KENNUNG = "ADR-0036 Nachrüstung"


def ist_foliensatz(t: str) -> bool:
    return bool(re.search(r'class="[^"]*\bfolie\b|ADR-0032|praesentation-boilerplate', t))


def block_fuer(t: str) -> str:
    low = t.lower()
    hell, dunkel, druck = [], [], []
    if re.search(r"--blue:\s*#4a90d9", low): hell.append("--blue:#2A6CB8;")
    if re.search(r"--red:\s*#c0645a", low): hell.append("--red:#A8473D;")
    alt_fs = {"--fs-base": ("15px", "1rem"), "--fs-sm": ("13px", ".882rem"), "--fs-xs": ("11px", ".765rem"),
              "--fs-lg": ("17px", "1.176rem"), "--fs-h3": ("18px", "1.176rem"), "--fs-h2": ("22px", "1.294rem")}
    for name, (alt, neu) in alt_fs.items():
        if re.search(re.escape(name) + r":\s*" + alt, low):
            hell.append(f"{name}:{neu};"); druck.append(f"{name}:{alt};")
    if re.search(r"--navy:\s*#6c84c4", low): dunkel.append("--navy:#8fa3d9;")
    if re.search(r"--fg-muted:\s*#a8aeb6", low): dunkel.append("--fg-muted:#b4bac2;")
    if re.search(r"--blue:\s*#6fb0e8", low) or hell: dunkel.append("--blue:#6FB0E8;--red:#E29083;")
    if re.search(r"--green:\s*#1a6b45", low): dunkel.append("--green:#5DBA85;")
    zeilen = [f"/* ===== {KENNUNG} (Apple-Leitlinien, siehe ADR-HTML-OnePager) ===== */",
              "html{-webkit-text-size-adjust:100%;font-size:106.25%;}",
              "@supports (-webkit-touch-callout:none){html{font:-apple-system-body;}}",
              "@media print{html{font-size:100% !important;}}"]
    if hell: zeilen.append(":root{" + "".join(hell) + "}")
    if dunkel: zeilen.append("@media (prefers-color-scheme:dark){:root{" + "".join(dunkel) + "}}")
    if druck: zeilen.append("@media print{:root{" + "".join(druck) + "}}")
    zeilen += [
        "body{font-size:max(1rem,16px);}",
        "button,[role=\"button\"],summary,select{min-height:44px !important;min-width:44px;"
        "touch-action:manipulation;-webkit-tap-highlight-color:transparent;}",
        "button:active{filter:brightness(.9);}",
        "input:not([type=\"checkbox\"]):not([type=\"radio\"]):not([type=\"range\"]):not([type=\"color\"]):not([type=\"file\"]),"
        "textarea,select{font-size:max(1rem,16px) !important;min-height:44px !important;}",
        "label:has(> input[type=\"checkbox\"]),label:has(> input[type=\"radio\"]){min-height:44px;display:flex;"
        "align-items:center;gap:.6em;}",
        ".quiz-option,.check{min-height:44px;}",
        ".quiz-option label,.check label{min-height:44px;display:flex;align-items:center;flex:1;}",
        ".aufgabe__nr{color:#1a2340;}",
        "@media not (prefers-color-scheme:dark){.schwierigkeit,.stufe{color:#8A5A00;}}",
        ".stats{color:var(--fg-muted,#555a60);}",
        "@media (prefers-color-scheme:dark){.aufgabe--gate .aufgabe__nr{color:#0d1018;}}",
        "@media (hover:none){button:hover,.btn:hover{transform:none !important;}}",
        "@media print{button,[role=\"button\"],summary,select,input,textarea,.quiz-option,.check,"
        ".quiz-option label,.check label{min-height:0 !important;}}",
        f"/* ===== /{KENNUNG} ===== */",
    ]
    return "\n" + "\n".join(zeilen) + "\n"


def ruesten(p: Path, probe: bool, erneuern: bool = False) -> str:
    t = p.read_bytes().decode("utf-8")   # Zeilenenden unverändert lassen
    if KENNUNG in t:
        if not erneuern: return "schon nachgerüstet"
        t = re.sub(r"\n/\* ===== " + KENNUNG + r".*?/\* ===== /" + KENNUNG + r" ===== \*/\n", "", t, flags=re.S)
    if ist_foliensatz(t): return "Foliensatz – übersprungen"
    b = block_fuer(t)
    if "\r\n" in t: b = b.replace("\r\n", "\n").replace("\n", "\r\n")
    low = t.lower()
    kopf_ende = low.find("</head>")
    erstes_skript = low.find("<script")
    grenze = min(x for x in (kopf_ende, erstes_skript, len(t)) if x >= 0)
    i = low.rfind("</style>", 0, grenze)   # nur ein <style> im Kopf, nie eine Zeichenkette im Skript
    if i < 0:
        if kopf_ende < 0: return "kein <style> und kein </head> – übersprungen"
        t = t[:kopf_ende] + "<style>" + b + "</style>\n" + t[kopf_ende:]
    else:
        t = t[:i] + b + t[i:]
    if not probe: p.write_bytes(t.encode("utf-8"))
    return "nachgerüstet" + (" (Probe)" if probe else "")


if __name__ == "__main__":
    probe, erneuern = "--probe" in sys.argv, "--erneuern" in sys.argv
    for a in [x for x in sys.argv[1:] if not x.startswith("--")]:
        print(f"{ruesten(Path(a), probe, erneuern):28} {a}")
