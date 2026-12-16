"""Gleicht den Ordner dateien/ (Download-Seite für Greta) mit latex/code/ ab.

Aufruf (vom Repo-Root):
    python3 latex/scripts/dateien_abgleich.py            # kopieren (make dateien)
    python3 latex/scripts/dateien_abgleich.py --pruefen  # nur vergleichen (make test-code)

Quelle ist immer latex/code/etappeN/: Dorthin schreiben die Materialskripte,
dort liegen die Python-Dateien, die das Buch abdruckt. dateien/ enthält
Kopien, getrennt nach Zweck:

    dateien/               Material für die Arbeit (Textdateien)
    dateien/loesungen/     Musterlösungen des Codes zur Kontrolle

Die Lösungen heißen dort loesung_<name>.py. Lädt Greta eine davon in ihren
Arbeitsordner, überschreibt sie so nie ihre eigene Datei gleichen Namens.
Neue Datei: hier eintragen und in dateien/index.html bzw. loesungen.html
verlinken; --pruefen meldet beides, wenn es fehlt.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
CODE = WURZEL / "latex" / "code"
ZIEL = WURZEL / "dateien"

# Quelle (unter latex/code/) -> Ziel (unter dateien/)
MATERIAL = {
    "etappe1/chiffrat.txt": "chiffrat.txt",
    "etappe2/prosa.txt": "prosa.txt",
    "etappe3/brief.txt": "brief.txt",
    "etappe3/raetsel.txt": "raetsel.txt",
}
LOESUNGEN = {
    "etappe1/caesar.py": "loesungen/loesung_caesar.py",
    "etappe1/zaehlen.py": "loesungen/loesung_zaehlen.py",
    "etappe2/brecher.py": "loesungen/loesung_brecher.py",
    "etappe3/vigenere.py": "loesungen/loesung_vigenere.py",
}
# Seite, auf der die jeweilige Gruppe verlinkt sein muss.
SEITEN = {"index.html": MATERIAL, "loesungen.html": LOESUNGEN}


def main() -> int:
    pruefen = "--pruefen" in sys.argv[1:]
    fehler: list[str] = []
    for quelle, ziel in {**MATERIAL, **LOESUNGEN}.items():
        von, nach = CODE / quelle, ZIEL / ziel
        if pruefen:
            if not nach.exists() or von.read_bytes() != nach.read_bytes():
                fehler.append(f"dateien/{ziel} weicht von latex/code/{quelle} ab")
        else:
            nach.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(von, nach)
    # Jede Datei muss auf ihrer Seite verlinkt sein, und keine Lösung darf
    # auf der Materialseite stehen (die Trennung ist der Zweck der Übung).
    for seite, gruppe in SEITEN.items():
        html = (ZIEL / seite).read_text(encoding="utf-8") if (ZIEL / seite).exists() else ""
        for ziel in gruppe.values():
            if f'href="{ziel}"' not in html:
                fehler.append(f"dateien/{seite} verlinkt {ziel} nicht")
    index = (ZIEL / "index.html").read_text(encoding="utf-8") if (ZIEL / "index.html").exists() else ""
    if "loesung_" in index:
        fehler.append("dateien/index.html verlinkt eine Lösungsdatei direkt")
    for meldung in fehler:
        print("FEHLER:", meldung, "(make dateien)")
    if not fehler:
        print("OK dateien/ " + ("stimmt mit latex/code/ überein" if pruefen else "aktualisiert"))
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
