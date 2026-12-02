#!/usr/bin/env python3
"""Seiten auf Design-System v4 „Schule“ umstellen (ADR-0038), ohne den Inhalt anzufassen.

v4: Schulblau #2460AE (St.-Ursula-Realschule), helle Grautöne, flach (keine Schatten, keine Verläufe),
eckig (2–4 px), eine Schrift ohne Serifen, kein Gold und kein Orange; ein gefüllter Hauptknopf je
Bereich, Rot nur für Löschen/Zurücksetzen und „falsch“ (Apple HIG, Buttons).

Erkennt die Familie der Seite und setzt am Ende des letzten <style> im Kopf einen Block ein:
  - v2 „Editorial“ (Navy/Gold/Creme: Onepager, Infoseite, Fachwörter, Handyquiz und alle Seiten daraus)
  - v3 „Signal“ (Blau/Orange: Lernspiele, Präsentation, Übersicht)
  - v1 frühe Lernspiele mit eigenen Farbnamen (--tinte, --akzent, --linie …): nur die Farben
Seiten, die schon aus der v4-Vorlage stammen (Boilerplate v3.0), bleiben unverändert.

Aufruf:  python3 tools/design_v4.py seite.html [weitere …]   (ändert die Dateien)
         --probe      nur anzeigen, was geändert würde
         --erneuern   einen schon eingefügten Block durch die aktuelle Fassung ersetzen
Danach:  python3 tools/ipad_pruefen.py seite.html
"""
import re
import sys
from pathlib import Path

KENNUNG = "ADR-0038 Design v4"
SCHRIFT = '-apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif'

V2 = """
:root{--brand:#2460AE;--brand-dark:#02408C;--brand-wash:#EDF2FA;
  --navy:#1F2933;--navy-bg:#2460AE;--navy-soft:#4B5563;--gold:#2460AE;--blue:#2460AE;--green:#1E7A4C;--red:#B42318;
  --bg:#F5F6F8;--bg-page:#FFFFFF;--bg-elevated:#F8F9FA;--bg-info:#EDF2FA;--bg-answer:#FFFFFF;--bg-bar:#FFFFFF;--bg-head:#F5F6F8;
  --fg:#1F2933;--fg-muted:#4B5563;--fg-soft:#6B7280;--border:#DCE0E5;--border-soft:#ECEEF1;
  --font-serif:var(--font-sans);--radius-sm:2px;--radius-md:3px;--radius-lg:4px;--shadow-sm:none;--shadow-md:none;}
@media (prefers-color-scheme:dark){:root{--brand:#7AA7E6;--brand-dark:#A9C6F0;--brand-wash:#1E2A3B;
  --navy:#E8EAED;--navy-bg:#2F6BBE;--navy-soft:#C3C9D2;--gold:#7AA7E6;--blue:#7AA7E6;--green:#5DBA85;--red:#F0928A;
  --bg:#17191C;--bg-page:#1F2226;--bg-elevated:#262A2F;--bg-info:#1E2A3B;--bg-answer:#1F2226;--bg-bar:#1F2226;--bg-head:#262A2F;
  --fg:#E8EAED;--fg-muted:#B8BEC6;--fg-soft:#9CA3AE;--border:#3D434B;--border-soft:#2C3036;}}
@media (prefers-contrast:more){:root{--fg-muted:#30353C;--fg-soft:#4B5563;--navy-soft:#1F2933;--border:#7D8590;
  --blue:#02408C;--brand:#02408C;--gold:#02408C;--green:#0F5033;--red:#8A1C12;}}
@media (prefers-contrast:more) and (prefers-color-scheme:dark){:root{--fg:#fff;--fg-muted:#D6DAE0;--fg-soft:#C4CBD8;
  --navy:#fff;--navy-soft:#D0D9EF;--border:#8A8A8A;--blue:#A9C6F0;--brand:#A9C6F0;--gold:#A9C6F0;--green:#8BD6AB;--red:#F5B0A8;}}
body{background:var(--bg);}
h1,h2,h3,.aufgabe__titel{font-family:var(--font-sans,SCHRIFT) !important;font-weight:650;}
h2{border-bottom:1px solid var(--border);}
.topbar{background:var(--bg-bar) !important;border-bottom:1px solid var(--border);box-shadow:none !important;}
.topbar__title{color:var(--brand) !important;}
.save-status,.progress{color:var(--fg-muted) !important;}
.save-dot.dirty{background:#B7791F;}
.progress__bar{background:var(--border-soft) !important;border-radius:0 !important;}
.progress__fill{background:var(--brand) !important;}
.tb-btn{background:var(--bg-page) !important;color:var(--fg) !important;border:1px solid var(--border) !important;}
.tb-btn--reset{background:transparent !important;color:var(--fg-muted) !important;}
.tb-btn--preview.is-active{background:var(--brand) !important;color:#fff !important;border-color:var(--brand) !important;}
@media (hover:hover){.tb-btn:hover{border-color:var(--brand) !important;color:var(--brand) !important;}}
.page{box-shadow:none !important;border:1px solid var(--border);}
@media (max-width:720px){.page{border:0;}}
.page-header{background:var(--bg-head) !important;color:var(--fg) !important;border-bottom:3px solid var(--brand) !important;}
.page-header h1{color:var(--navy) !important;}
.ue-label{color:var(--brand) !important;}
.meta-field label{color:var(--fg-muted) !important;}
.meta-field input{color:var(--fg) !important;border-bottom-color:var(--border) !important;}
.aufgabe{border-top:3px solid var(--brand) !important;box-shadow:none;}
.aufgabe__nr{background:var(--brand) !important;color:#fff !important;border-radius:2px !important;font-weight:700;}
@media (prefers-color-scheme:dark){.aufgabe__nr{background:#2F6BBE !important;}}
input[type="text"],input[type="number"],textarea{border:1px solid var(--border) !important;border-radius:2px !important;}
input[type="text"]:focus,input[type="number"]:focus,textarea:focus{border-color:var(--brand) !important;box-shadow:0 0 0 1px var(--brand);}
.merke{background:var(--bg-elevated) !important;border-left-color:var(--brand) !important;}
.hint-content{border-left-color:var(--brand) !important;}
.reveal-btn--solution{color:var(--navy-soft) !important;border-color:var(--border) !important;}
.solution-content{border-left-color:var(--green) !important;background:var(--bg-elevated) !important;}
.btn--primary{background:var(--brand) !important;border-color:var(--brand) !important;color:#fff !important;}
@media (prefers-color-scheme:dark){.btn--primary,.tb-btn--preview.is-active{background:#2F6BBE !important;border-color:#2F6BBE !important;}}
.abschnitt-fertig{background:var(--bg-info) !important;border-color:var(--brand) !important;}
.modal__panel{border-top:3px solid var(--brand) !important;}
#toast{background:#1F2933 !important;border-left-color:var(--brand) !important;}
.card,.karte,.box,.quiz-frage,.aufgabe{box-shadow:none !important;}
.page-header .stand,.page-header .stand strong,.page-header .page-sub,.page-header p{color:var(--fg-muted) !important;opacity:1 !important;}
.modus button{border-color:var(--border) !important;color:var(--fg) !important;background:var(--bg-page) !important;}
.modus button[aria-pressed="true"]{background:var(--brand) !important;border-color:var(--brand) !important;color:#fff !important;}
.vokabel-filter button[aria-pressed="true"],.test-weiter{background:var(--brand) !important;border-color:var(--brand) !important;color:#fff !important;}
@media (prefers-color-scheme:dark){.modus button[aria-pressed="true"],.vokabel-filter button[aria-pressed="true"],.test-weiter{background:#2F6BBE !important;border-color:#2F6BBE !important;}}
.vokabel-flip::after,.reveal-btn,.btn,.tb-btn,.test-weiter,.modus button,.vokabel-filter button{border-radius:3px !important;}
.verlauf-bar,.verlauf-fill{border-radius:0 !important;}
@media (max-width:600px){
  .topbar{flex-wrap:nowrap !important;gap:8px !important;min-height:0 !important;padding:4px 12px !important;}
  .topbar__brand{flex-wrap:nowrap !important;gap:8px !important;min-width:0;}
  .topbar__title{min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
  .save-status{gap:0 !important;}
  .save-status>:not(.save-dot){position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);}
  .progress__bar{display:none !important;}
  .topbar nav{gap:4px !important;flex-shrink:0;}
  .tb-btn{padding:0 !important;justify-content:center;min-width:44px;}
  .tb-btn .label{display:none !important;}
  .page-header{padding:16px 16px 12px !important;}
  .meta-row{gap:8px 16px !important;margin-top:8px !important;}
}
.page__header{background:var(--bg-head) !important;color:var(--fg) !important;border-bottom:3px solid var(--brand) !important;}
:is(.page-header,.page__header) :is(p,span,div,small,strong,em,time,li,label){color:var(--fg-muted) !important;opacity:1 !important;}
:is(.page-header,.page__header) :is(h1,h2){color:var(--navy) !important;}
:is(.page-header,.page__header) :is(.ue-label,.meta-row strong,.kicker){color:var(--brand) !important;}
:is(.page-header,.page__header) input{color:var(--fg) !important;border-bottom-color:var(--border) !important;}
[class$="__nr"],[class*="__nr "]{background:var(--brand) !important;color:#fff !important;border-radius:2px !important;}
@media (prefers-color-scheme:dark){[class$="__nr"],[class*="__nr "]{background:#2F6BBE !important;}}
"""

V3 = """
:root{--blue:#2460AE;--blue-dark:#02408C;--blue-deep:#02408C;--blue-wash:#EDF2FA;
  --brand-surface:#2460AE;--on-brand:#FFFFFF;--on-accent:#FFFFFF;--orange:#2460AE;--orange-wash:#EDF2FA;
  --ink:#1F2933;--ink-2:#30363D;--muted:#4B5563;--bg-alt:#F5F6F8;--border:#DCE0E5;--border-2:#C3C9D2;
  --shadow:none;--radius:3px;--radius-lg:4px;--font-display:SCHRIFT;--font-sans:SCHRIFT;}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--blue:#7AA7E6;--blue-dark:#A9C6F0;--blue-deep:#A9C6F0;
  --blue-wash:#1E2A3B;--brand-surface:#1F2226;--on-brand:#E8EAED;--on-accent:#0B1220;--orange:#7AA7E6;--orange-wash:#1E2A3B;
  --ink:#E8EAED;--ink-2:#D2D6DC;--muted:#B8BEC6;--bg:#17191C;--bg-alt:#17191C;--bg-card:#1F2226;--border:#3D434B;
  --border-2:#4A515B;--shadow:none;}}
button.haupt,.btn-primary,.btn--primary{background:var(--blue) !important;border-color:var(--blue) !important;
  color:var(--on-accent) !important;letter-spacing:normal !important;text-transform:none !important;}
.kicker,.chip,.badge,.tag,.pill{border-radius:3px !important;}
.balken,.progress,.progress__bar{border-radius:0 !important;}
.karte,.card,.folie,.slide{box-shadow:none !important;}
.sbtn{min-width:44px !important;min-height:44px !important;}
"""


V1 = """
:root{--bg:#F5F6F8;--flaeche:#FFFFFF;--karte:#FFFFFF;--tinte:#1F2933;--leise:#4B5563;--linie:#DCE0E5;
  --akzent:#2460AE;--blau:#2460AE;--gut:#1E7A4C;--schlecht:#B42318;--gruen:#1E7A4C;--rot:#B42318;}
@media (prefers-color-scheme:dark){:root{--bg:#17191C;--flaeche:#1F2226;--karte:#1F2226;--tinte:#E8EAED;--leise:#B8BEC6;
  --linie:#3D434B;--akzent:#7AA7E6;--blau:#7AA7E6;--gut:#5DBA85;--schlecht:#F0928A;--gruen:#5DBA85;--rot:#F0928A;}}
body{font-family:SCHRIFT;}
h1,h2,h3{font-family:SCHRIFT !important;}
"""


def familie(t: str) -> str | None:
    low = t.lower()
    if "boilerplate v3.0" in low or "design-system v4" in low and KENNUNG.lower() not in low:
        return None                       # schon aus der v4-Vorlage
    if re.search(r"--orange:\s*#ff5e14|--brand-surface:", low):
        return "v3"
    if re.search(r"--gold:\s*#e8a838|--navy:\s*#1a2340|--bg:\s*#f5f2eb", low):
        return "v2"
    if re.search(r"--tinte:\s*#", low):
        return "v1"                       # frühe Lernspiele und Spiele mit eigenen Farbnamen
    return None


def block_fuer(fam: str) -> str:
    css = {"v1": V1, "v2": V2, "v3": V3}[fam].replace("SCHRIFT", SCHRIFT)
    return (f"\n/* ===== {KENNUNG} „Schule“ (Schulblau, hell, flach – ADR-0038, ADR-HTML-OnePager) ===== */"
            f"{css}/* ===== /{KENNUNG} ===== */\n")


def umstellen(p: Path, probe: bool, erneuern: bool = False) -> str:
    t = p.read_bytes().decode("utf-8")
    if KENNUNG in t:
        if not erneuern:
            return "schon umgestellt"
        t = re.sub(r"\r?\n/\* ===== " + re.escape(KENNUNG) + r".*?/\* ===== /" + re.escape(KENNUNG) + r" ===== \*/\r?\n",
                   "", t, flags=re.S)
    fam = familie(t)
    if fam is None:
        return "keine v2/v3-Seite – übersprungen"
    b = block_fuer(fam)
    if "\r\n" in t:
        b = b.replace("\n", "\r\n")
    low = t.lower()
    kopf_ende, erstes_skript = low.find("</head>"), low.find("<script")
    grenze = min(x for x in (kopf_ende, erstes_skript, len(t)) if x >= 0)
    i = low.rfind("</style>", 0, grenze)
    if i < 0:
        return "kein <style> im Kopf – übersprungen"
    t = t[:i] + b + t[i:]
    if not probe:
        p.write_bytes(t.encode("utf-8"))
    return f"umgestellt ({fam})" + (" – Probe" if probe else "")


if __name__ == "__main__":
    probe, erneuern = "--probe" in sys.argv, "--erneuern" in sys.argv
    for a in [x for x in sys.argv[1:] if not x.startswith("--")]:
        print(f"{umstellen(Path(a), probe, erneuern):34} {a}")
