"""Erzeugt die Geheimtextzeile der Titelseite.

Der Buchtitel wird mit der Cäsar-Chiffre und dem Schlüssel 3 verschlüsselt,
genau wie in Etappe 1 beschrieben (und passend zur Scheibe auf dem Titel:
das D des inneren Rings steht unter dem äußeren A). Wer Etappe 1 hinter
sich hat, kann die Zeile lesen.

Aufruf von Hand (der Buch-Build ruft das Skript nicht auf):
    python3 latex/scripts/titel_material.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
TITEL = "ALICE UND BOB IM CHIFFRENLAND"
SCHLUESSEL = 3
ZIEL = Path(__file__).resolve().parents[1] / "abbildungen" / "titel"


def caesar(text: str, schluessel: int) -> str:
    """Verschiebt jeden Buchstaben um `schluessel` Plätze, alles andere bleibt."""
    return "".join(
        ALPHABET[(ALPHABET.index(z) + schluessel) % 26] if z in ALPHABET else z for z in text
    )


def main() -> int:
    geheim = caesar(TITEL, SCHLUESSEL)
    # Gegenprobe: Entschlüsseln muss wieder den Titel ergeben.
    if caesar(geheim, -SCHLUESSEL) != TITEL:
        print("FEHLER: Titelzeile lässt sich nicht zurückverschieben.")
        return 1
    print(f"{TITEL}\n{geheim}")
    ZIEL.mkdir(parents=True, exist_ok=True)
    (ZIEL / "chiffre.tex").write_text(
        "% Erzeugt von latex/scripts/titel_material.py — nicht von Hand ändern.\n"
        f"{geheim}%\n",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
