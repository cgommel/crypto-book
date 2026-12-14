"""Rechnet die Zahlen zu Etappe 2 nach (dem Computer „Deutsch“ beibringen).

Aufruf (vom Repo-Root):  python3 latex/scripts/etappe2_material.py

Geprüft wird, was das Kapitel behauptet:
  1. Deutscher Text bekommt etwa 7 Deutschpunkte, Buchstabensalat etwa 4.
  2. Die Deutschpunkte wählen immer denselben Schlüssel wie der quadratische
     Abstand zur deutschen Verteilung (die beiden Kennzahlen sind gleichwertig).
  3. Der Punkte-Brecher ist der E-Methode bei kurzen Texten weit überlegen.
Ergebnis: latex/abbildungen/etappe2/werte.tex (Trefferquoten je Textlänge).
Schlägt eine Prüfung fehl, endet das Skript mit Fehlercode.
"""

from __future__ import annotations

import random
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / "code" / "etappe2"))
sys.path.insert(0, str(WURZEL / "scripts"))

from deutsch import ALPHABET, DEUTSCH, caesar, caesar_brechen, deutschpunkte, schluessel_raten  # noqa: E402
from etappe1_material import KLARTEXT  # noqa: E402

ZIEL = WURZEL / "abbildungen" / "etappe2"
# Eigene Prosa des Buchs (Einführungskapitel), nur Buchstaben, Umlaute aufgelöst.
PROSA = "".join((WURZEL / "scripts" / "daten" / "deutsch_prosa.txt").read_text().split())
LAENGEN = (5, 10, 15, 20, 30, 40, 60, 100)
VERSUCHE = 3000
SAATWERT = 1865


def abstand(text: str) -> float:
    """Quadratischer Abstand der Buchstabenanteile (in Prozent) zum Deutschen."""
    return sum((100 * text.count(b) / len(text) - DEUTSCH[b]) ** 2 for b in ALPHABET)


def brechen_mit_abstand(geheim: str) -> int:
    return min(range(26), key=lambda k: abstand(caesar(geheim, -k)))


def pruefe(bedingung: bool, meldung: str) -> None:
    print(("ok      " if bedingung else "FEHLER  ") + meldung)
    if not bedingung:
        sys.exit(1)


def main() -> None:
    rng = random.Random(SAATWERT)

    # 1. Größenordnung der Punkte
    erwartet_deutsch = sum(p * p for p in DEUTSCH.values()) / 100
    erwartet_salat = sum(DEUTSCH.values()) / 26
    brief = deutschpunkte(KLARTEXT)
    pruefe(abs(sum(DEUTSCH.values()) - 100) < 0.05, f"Tabelle summiert sich auf {sum(DEUTSCH.values()):.2f} %")
    pruefe(7.0 < erwartet_deutsch < 7.8, f"Erwartung Deutsch: {erwartet_deutsch:.2f} Punkte")
    pruefe(3.7 < erwartet_salat < 4.0, f"Erwartung Buchstabensalat: {erwartet_salat:.2f} Punkte")
    pruefe(abs(brief - erwartet_deutsch) < 0.5, f"Brief aus Etappe 1: {brief:.2f} Punkte")
    pruefe(caesar_brechen("HTC DTYO STPC LWWP GPCCFPNVE") == 11, "Geheimtext aus Angriff 1: Schlüssel 11")

    # 2. und 3. Trefferquoten über die Textlänge
    zeilen = []
    for n in LAENGEN:
        treffer_e = treffer_p = gleich = 0
        for _ in range(VERSUCHE):
            start = rng.randrange(len(PROSA) - n)
            schluessel = rng.randrange(1, 26)
            geheim = caesar(PROSA[start:start + n], schluessel)
            mit_punkten = caesar_brechen(geheim)
            treffer_e += schluessel_raten(geheim) == schluessel
            treffer_p += mit_punkten == schluessel
            gleich += mit_punkten == brechen_mit_abstand(geheim)
        quote_e, quote_p = 100 * treffer_e / VERSUCHE, 100 * treffer_p / VERSUCHE
        print(f"  n={n:>3}: E-Methode {quote_e:5.1f} %, Punkte {quote_p:5.1f} %, gleich wie Abstand {100*gleich/VERSUCHE:5.1f} %")
        # Abweichungen nur bei exaktem Gleichstand zweier Schlüssel möglich
        pruefe(gleich >= 0.99 * VERSUCHE, f"n={n}: Punkte und Abstand wählen denselben Schlüssel")
        zeilen.append((n, quote_e, quote_p))

    quoten = {n: (e, p) for n, e, p in zeilen}
    pruefe(quoten[20][1] > 90, "ab 20 Buchstaben trifft der Punkte-Brecher in über 90 % der Fälle")
    pruefe(quoten[20][0] < 60, "die E-Methode liegt bei 20 Buchstaben unter 60 %")
    pruefe(quoten[100][1] > 99.5, "bei 100 Buchstaben irrt der Punkte-Brecher praktisch nie")

    ZIEL.mkdir(parents=True, exist_ok=True)
    koord_e = " ".join(f"({n},{e:.1f})" for n, e, _ in zeilen)
    koord_p = " ".join(f"({n},{p:.1f})" for n, _, p in zeilen)
    (ZIEL / "werte.tex").write_text(
        "% Erzeugt von latex/scripts/etappe2_material.py -- nicht von Hand ändern.\n"
        f"\\gdef\\punktedeutsch{{{erwartet_deutsch:.1f}}}\n"
        + f"\\gdef\\punktesalat{{{erwartet_salat:.1f}}}\n"
        + f"\\gdef\\punktebrief{{{brief:.1f}}}\n"
        + f"\\gdef\\trefferemethode{{{koord_e}}}\n"
        + f"\\gdef\\trefferpunkte{{{koord_p}}}\n"
    )
    print("geschrieben:", ZIEL / "werte.tex")


if __name__ == "__main__":
    main()
