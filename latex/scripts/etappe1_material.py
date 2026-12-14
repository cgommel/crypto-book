"""Erzeugt das Arbeitsmaterial zu Etappe 1 (Buchstabenersetzung).

Aufruf (vom Repo-Root):  python3 latex/scripts/etappe1_material.py

Das Skript ist die einzige Quelle für Klartext, Schlüssel und Chiffrat.
Es prüft, dass die Buchstabenhäufigkeit des Klartexts nah am deutschen
Durchschnitt liegt (sonst wäre die Häufigkeitsanalyse von Hand unfair),
und schreibt die TeX-Bausteine nach latex/abbildungen/etappe1/.
Die erzeugten Dateien werden eingecheckt; der Buch-Build ruft das
Skript nicht auf.
"""

from __future__ import annotations

import random
import string
import sys
import textwrap
from collections import Counter
from pathlib import Path

ALPHABET = string.ascii_uppercase
ZIEL = Path(__file__).resolve().parent.parent / "abbildungen" / "etappe1"

# Deutsche Buchstabenhäufigkeit in Prozent (Umlaute als AE/OE/UE, ß als SS
# eingerechnet). Quelle: übliche Tabelle nach Beutelspacher, "Kryptologie".
DEUTSCH = {
    "E": 17.40, "N": 9.78, "I": 7.55, "S": 7.27, "R": 7.00, "A": 6.51,
    "T": 6.15, "D": 5.08, "H": 4.76, "U": 4.35, "L": 3.44, "C": 3.06,
    "G": 3.01, "M": 2.53, "O": 2.51, "B": 1.89, "W": 1.89, "F": 1.66,
    "K": 1.21, "Z": 1.13, "P": 0.79, "V": 0.67, "J": 0.27, "Y": 0.04,
    "X": 0.03, "Q": 0.02,
}

# Der Brief von Alice und Bob. Ohne Satzzeichen, Wortlücken bleiben stehen.
KLARTEXT = (
    "LIEBE GRETA WENN DU DIESEN BRIEF LESEN KANNST BIST DU SCHON MITTEN IM "
    "KANINCHENBAU ANGEKOMMEN WIR HABEN UNS GROSSE MUEHE GEGEBEN JEDEN "
    "BUCHSTABEN ZU VERKLEIDEN UND TROTZDEM HAST DU UNS ERWISCHT DAS LIEGT "
    "NICHT AN UNSEREM SCHLUESSEL DENN DAVON GIBT ES MEHR ALS STERNE AM HIMMEL "
    "STEHEN ES LIEGT AN DER SPRACHE SELBST EIN BUCHSTABE KOMMT IM DEUTSCHEN "
    "VIEL OEFTER VOR ALS ALLE ANDEREN UND DARAN AENDERT KEINE VERKLEIDUNG "
    "ETWAS EINE GUTE CHIFFRE MUSS DESHALB DIE SPUREN DER SPRACHE VERWISCHEN "
    "WIE DAS GEHT ZEIGEN WIR DIR IN DEN NAECHSTEN WOCHEN ES WIRD SCHWIERIG "
    "WERDEN ABER DU WIRST STAUNEN WIE WEIT MAN MIT EINEM BLEISTIFT KOMMT "
    "PASS AUF DIE GRINSEKATZE AUF SIE HOERT IMMER MIT "
    "DEINE ALICE UND DEIN BOB"
)

SAATWERT = 1865  # Erscheinungsjahr von "Alice im Wunderland"
ZEILENBREITE = 34  # Zeichen pro Zeile auf dem Werkstattbogen
ZAEHLZEILEN = 10   # so viele Zeilen zählt Greta von Hand (Angriff 2a)


def schluessel_erzeugen(saat: int) -> dict[str, str]:
    """Zufällige Ersetzungstabelle Klar -> Geheim ohne Fixpunkte."""
    rng = random.Random(saat)
    while True:
        geheim = list(ALPHABET)
        rng.shuffle(geheim)
        if all(k != g for k, g in zip(ALPHABET, geheim)):
            return dict(zip(ALPHABET, geheim))


def verschluesseln(text: str, tabelle: dict[str, str]) -> str:
    return "".join(tabelle.get(z, z) for z in text)


def haeufigkeit(text: str) -> Counter[str]:
    return Counter(z for z in text if z in ALPHABET)


def pruefbericht(zaehler: Counter[str]) -> float:
    """Gibt die Tabelle aus und liefert die mittlere Abweichung in Prozentpunkten."""
    gesamt = sum(zaehler.values())
    abweichung = 0.0
    print(f"{'':2}{'Anzahl':>7}{'Text %':>8}{'Deutsch %':>10}")
    for z in sorted(ALPHABET, key=lambda b: -zaehler[b]):
        anteil = 100 * zaehler[z] / gesamt
        abweichung += abs(anteil - DEUTSCH[z])
        print(f"{z:2}{zaehler[z]:7}{anteil:8.2f}{DEUTSCH[z]:10.2f}")
    print(f"Buchstaben gesamt: {gesamt}")
    return abweichung / 26


def tex_chiffrat(chiffrat: str) -> str:
    """Chiffrat zeilenweise, unter jeder Zeile Platz für den Klartext."""
    zeilen = textwrap.wrap(chiffrat, ZEILENBREITE)
    teile = []
    for zeile in zeilen:
        zellen = "".join(
            r"\chiffzelle{%s}" % z if z != " " else r"\chiffluecke{}" for z in zeile
        )
        teile.append(r"\chiffzeile{%s}" % zellen)
    return "\n".join(teile) + "\n"


def tex_spitze(zaehler: Counter[str], anzahl: int = 10) -> str:
    """Lösungstabelle: die häufigsten Geheimbuchstaben der Handzählung."""
    spitze = zaehler.most_common(anzahl)
    kopf = " & ".join(r"\texttt{%s}" % b for b, _ in spitze)
    werte = " & ".join(str(n) for _, n in spitze)
    return (
        "\\begin{tabular}{l*{%d}{c}}\n\\toprule\n" % anzahl
        + "Geheim & " + kopf + " \\\\\n"
        + "Anzahl & " + werte + " \\\\\n"
        + "\\bottomrule\n\\end{tabular}\n"
    )


def main() -> int:
    tabelle = schluessel_erzeugen(SAATWERT)
    chiffrat = verschluesseln(KLARTEXT, tabelle)
    klar = haeufigkeit(KLARTEXT)
    mittel = pruefbericht(klar)
    rang_text = "".join(sorted(ALPHABET, key=lambda b: -klar[b]))[:8]
    print(f"Rangfolge Text:    {rang_text}")
    print(f"Rangfolge Deutsch: {''.join(sorted(ALPHABET, key=lambda b: -DEUTSCH[b]))[:8]}")
    print(f"Mittlere Abweichung: {mittel:.2f} Prozentpunkte")
    print("Schlüssel Klar   :", ALPHABET)
    print("Schlüssel Geheim :", "".join(tabelle[z] for z in ALPHABET))
    print(chiffrat)

    geheim = haeufigkeit(chiffrat)
    gesamt = sum(geheim.values())
    ZIEL.mkdir(parents=True, exist_ok=True)
    (ZIEL / "chiffrat.tex").write_text(tex_chiffrat(chiffrat), encoding="utf-8")
    # Handzählung: die ersten ZAEHLZEILEN Zeilen des Bogens. Der Lösungstext
    # behauptet, dass dort E und N vorn stehen und Platz drei das S ist
    # (nicht das I) — das wird hier geprüft, damit Text und Bogen nie
    # auseinanderlaufen, wenn jemand die Zeilenbreite ändert.
    zeilen = textwrap.wrap(chiffrat, ZEILENBREITE)
    hand = haeufigkeit("".join(zeilen[:ZAEHLZEILEN]))
    rueck = {g: k for k, g in tabelle.items()}
    spitze_klar = "".join(rueck[b] for b, _ in hand.most_common(3))
    print(f"Handzählung Zeilen 1-{ZAEHLZEILEN}: {sum(hand.values())} Buchstaben, Spitze {hand.most_common(10)}")
    print(f"Zeilen gesamt: {len(zeilen)}; Spitze der Handzählung im Klartext: {spitze_klar}")
    if spitze_klar != "ENS":
        print("FEHLER: Lösungstext zu Angriff 2 passt nicht mehr zur Handzählung.")
        return 1
    (ZIEL / "spitze.tex").write_text(tex_spitze(hand), encoding="utf-8")
    # Das leere Diagramm auf dem Werkstattbogen muss den höchsten Balken der
    # Handzählung fassen: nächste Fünferlinie oberhalb des Spitzenwerts.
    diagrammhoehe = (hand.most_common(1)[0][1] // 5 + 1) * 5
    deutsch_liste = ", ".join(
        f"{b}/{w:.2f}" for b, w in sorted(DEUTSCH.items(), key=lambda paar: -paar[1])
    )
    (ZIEL / "werte.tex").write_text(
        "% Erzeugt von latex/scripts/etappe1_material.py — nicht von Hand ändern.\n"
        "% \\gdef, weil die Kapitel in einer \\foreach-Schleife (Gruppe) geladen werden.\n"
        f"\\gdef\\briefzaehlzeilen{{{ZAEHLZEILEN}}}\n"
        f"\\gdef\\briefzaehlbuchstaben{{{sum(hand.values())}}}\n"
        f"\\gdef\\briefbuchstaben{{{gesamt}}}\n"
        f"\\gdef\\briefdiagrammhoehe{{{diagrammhoehe}}}\n"
        "% Deutsche Buchstabenhäufigkeit in Prozent, absteigend sortiert,\n"
        "% als Liste für \\foreach \\b/\\w (Kapitel und Werkstattbogen).\n"
        f"\\gdef\\deutschsortiert{{{deutsch_liste}}}\n",
        encoding="utf-8",
    )
    # Vollständige tabular-Umgebung: ein \input mitten in einer Tabelle
    # verträgt sich nicht mit booktabs (\bottomrule direkt danach).
    (ZIEL / "schluessel.tex").write_text(
        "\\begin{tabular}{*{26}{c}}\n\\toprule\n"
        + " & ".join(ALPHABET) + " \\\\\n\\midrule\n"
        + " & ".join(tabelle[z] for z in ALPHABET) + " \\\\\n"
        + "\\bottomrule\n\\end{tabular}\n",
        encoding="utf-8",
    )
    (ZIEL / "chiffrat.txt").write_text(chiffrat + "\n", encoding="utf-8")
    # Harte Grenze: wenn der Text kippt, soll das beim Erzeugen auffallen.
    return 0 if mittel < 0.6 and rang_text[0] == "E" and rang_text[1] == "N" else 1


if __name__ == "__main__":
    sys.exit(main())
