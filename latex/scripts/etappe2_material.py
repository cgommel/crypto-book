"""Erzeugt Übungstexte und Zahlen zu Etappe 2 (dem Computer „Deutsch“ beibringen).

Aufruf (vom Repo-Root):  python3 latex/scripts/etappe2_material.py

Einzige Quelle für alle Geheimtexte, Punktesummen und Trefferquoten des
Kapitels. Die Funktionen kommen aus Gretas Datei latex/code/etappe2/brecher.py
(alles vor der Region „messen“), damit Buch und Code nicht auseinanderlaufen.

Geprüft wird, was das Kapitel behauptet:
  1. Deutscher Text bekommt etwa 7,6 Deutschpunkte, Buchstabensalat etwa 3,8.
  2. Die Deutschpunkte wählen denselben Schlüssel wie der quadratische
     Abstand zur deutschen Verteilung.
  3. Der Punkte-Brecher ist der E-Methode bei kurzen Texten weit überlegen.
  4. Jede Übung geht so aus, wie Aufgabe und Lösung es sagen.
Schlägt eine Prüfung fehl, endet das Skript mit Fehlercode.
Ausgabe: latex/abbildungen/etappe2/werte.tex und treffer.tex (eingecheckt).
"""

from __future__ import annotations

import contextlib
import io
import random
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / "scripts"))
from etappe1_material import KLARTEXT  # noqa: E402

# Gretas Code laden, ohne die Messung am Ende auszuführen; die Probeausgaben
# der Datei werden verschluckt.
_quelle = (WURZEL / "code" / "etappe2" / "brecher.py").read_text().split("# region messen")[0]
_ns: dict = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(_quelle, "brecher.py", "exec"), _ns)
ALPHABET: str = _ns["ALPHABET"]
DEUTSCH: dict[str, float] = _ns["DEUTSCH"]
caesar, schluessel_raten = _ns["caesar"], _ns["schluessel_raten"]
deutschpunkte, caesar_brechen = _ns["deutschpunkte"], _ns["caesar_brechen"]

ZIEL = WURZEL / "abbildungen" / "etappe2"
PROSA = "".join((WURZEL / "code" / "etappe2" / "prosa.txt").read_text().split())
LAENGEN = (5, 10, 15, 20, 30, 40, 60, 100)
VERSUCHE = 3000
SAATWERT = 1865

# Ganze Punkte für die Rechnung von Hand.
GERUNDET = {b: round(DEUTSCH[b]) for b in ALPHABET}

# Bleistift-Übung 1: ein Zettel, drei Verdächtige.
BLEI_KLARTEXT, BLEI_SCHLUESSEL = "DIE KATZE GRINST", 9

# Angriff 2: sechs Zettel. True = der Brecher soll ihn knacken.
ZETTEL = [
    ("MALT DIE ROSEN ROT", 5, True),
    ("AB MIT DEM KOPF", 21, False),
    ("WARUM IST EIN RABE WIE EIN SCHREIBTISCH", 14, True),
    ("TRINK MICH", 8, False),
    ("DAS GRINSEN BLEIBT", 17, True),
    ("SCHLAF HASELMAUS", 3, False),
]
ROEMISCH = ["I", "II", "III", "IV", "V", "VI"]


def komma(zahl: float, stellen: int = 1) -> str:
    return f"{zahl:.{stellen}f}".replace(".", "{,}")


def summe_gerundet(text: str) -> tuple[int, int]:
    werte = [GERUNDET[z] for z in text if z in ALPHABET]
    return sum(werte), len(werte)


def abstand(text: str) -> float:
    """Quadratischer Abstand der Buchstabenanteile (in Prozent) zum Deutschen."""
    return sum((100 * text.count(b) / len(text) - DEUTSCH[b]) ** 2 for b in ALPHABET)


def pruefe(bedingung: bool, meldung: str) -> None:
    print(("ok      " if bedingung else "FEHLER  ") + meldung)
    if not bedingung:
        sys.exit(1)


def zellen(text: str) -> str:
    """Buchstabenliste für die Punktezeilen des Werkstattbogens ('-' = Lücke)."""
    return ",".join("-" if z == " " else z for z in text)


def main() -> None:
    rng = random.Random(SAATWERT)
    aus: list[str] = ["% Erzeugt von latex/scripts/etappe2_material.py -- nicht von Hand ändern."]

    def makro(name: str, wert: object) -> None:
        aus.append(f"\\gdef\\{name}{{{wert}}}")

    # --- 1. Größenordnung der Punkte ---
    erwartet_deutsch = sum(p * p for p in DEUTSCH.values()) / 100
    erwartet_salat = sum(DEUTSCH.values()) / 26
    brief = deutschpunkte(KLARTEXT)
    pruefe(abs(sum(DEUTSCH.values()) - 100) < 0.05, f"Tabelle summiert sich auf {sum(DEUTSCH.values()):.2f} %")
    pruefe(7.0 < erwartet_deutsch < 7.8, f"Erwartung Deutsch: {erwartet_deutsch:.2f} Punkte")
    pruefe(3.7 < erwartet_salat < 4.0, f"Erwartung Buchstabensalat: {erwartet_salat:.2f} Punkte")
    pruefe(abs(brief - erwartet_deutsch) < 0.5, f"Brief aus Etappe 1: {brief:.2f} Punkte")
    makro("punktedeutsch", komma(erwartet_deutsch))
    makro("punktesalat", komma(erwartet_salat))
    makro("punktebrief", komma(brief))
    sortiert = sorted(ALPHABET, key=lambda b: -DEUTSCH[b])
    makro("punktegerundet", ",".join(f"{b}/{GERUNDET[b]}" for b in sortiert))
    makro("punktegerundetsumme", sum(GERUNDET.values()))

    # --- Python-Einheit 1: die E-Methode am Zettel aus Angriff 1 ---
    alt = "HTC DTYO STPC LWWP GPCCFPNVE"
    falsch = schluessel_raten(alt)
    pruefe(falsch != 11 and caesar_brechen(alt) == 11, f"Zettel aus Angriff 1: E-Methode rät {falsch}, Punkte finden 11")
    klar = caesar(alt, -11)
    pruefe(klar.count("E") == klar.count("R") == 4, "im Klartext stehen E und R gleichauf (je 4)")
    makro("altzettel", alt)
    makro("altfalschschluessel", falsch)
    makro("altfalschtext", caesar(alt, -falsch))
    makro("punktewerbistdu", komma(deutschpunkte("WER BIST DU")))
    makro("punktepxk", komma(deutschpunkte("PXK UBLM WN")))
    makro("punktealtfalsch", komma(deutschpunkte(caesar(alt, -falsch))))
    makro("punktealtrichtig", komma(deutschpunkte(klar)))

    # --- Bleistift-Übung 1: drei Verdächtige ---
    geheim = caesar(BLEI_KLARTEXT, BLEI_SCHLUESSEL)
    k_e = schluessel_raten(geheim)
    rang = sorted(range(26), key=lambda k: -summe_gerundet(caesar(geheim, -k))[0])
    k_zweit = rang[1]
    pruefe(rang[0] == BLEI_SCHLUESSEL == caesar_brechen(geheim), "Bleistift 1: richtiger Schlüssel hat die meisten Punkte (gerundet und genau)")
    pruefe(k_e not in (BLEI_SCHLUESSEL, k_zweit), f"Bleistift 1: E-Methode rät daneben ({k_e}), dritter Verdächtiger ist {k_zweit}")
    makro("bleigeheim", geheim)
    makro("bleischluessel", BLEI_SCHLUESSEL)
    for kuerzel, k in (("A", k_e), ("B", BLEI_SCHLUESSEL), ("C", k_zweit)):
        text = caesar(geheim, -k)
        s, n = summe_gerundet(text)
        print(f"  Verdächtiger {kuerzel}: Schlüssel {k:2}  {text}  Summe {s}  Schnitt {s/n:.1f}  genau {deutschpunkte(text):.1f}")
        makro(f"bleitext{kuerzel}", text)
        makro(f"bleizellen{kuerzel}", zellen(text))
        makro(f"bleik{kuerzel}", k)
        makro(f"bleisumme{kuerzel}", s)
        makro(f"bleischnitt{kuerzel}", komma(s / n))
        makro(f"bleieinzeln{kuerzel}", " + ".join(str(GERUNDET[z]) for z in text if z in ALPHABET))
    makro("bleianzahl", summe_gerundet(BLEI_KLARTEXT)[1])

    # --- Angriff 2: sechs Zettel ---
    for nr, (klartext, k, soll) in zip(ROEMISCH, ZETTEL):
        g = caesar(klartext, k)
        gefunden = caesar_brechen(g)
        pruefe((gefunden == k) == soll, f"Zettel {nr}: {klartext!r} wird {'geknackt' if soll else 'NICHT geknackt'} (Brecher sagt {gefunden}: {caesar(g, -gefunden)})")
        makro(f"zettel{nr}", g)
        makro(f"zettelklar{nr}", klartext)
        makro(f"zettelk{nr}", k)
        makro(f"zettelrat{nr}", gefunden)
        makro(f"zetteltext{nr}", caesar(g, -gefunden))
        makro(f"zettelpunkte{nr}", komma(deutschpunkte(klartext)))
        makro(f"zettelpunktefalsch{nr}", komma(deutschpunkte(caesar(g, -gefunden))))

    # --- Lösungen: Ranglisten und ein Satz, der den Brecher hereinlegt ---
    def rangliste(g: str) -> list[int]:
        return sorted(range(26), key=lambda k: -deutschpunkte(caesar(g, -k)))

    r = rangliste(alt)
    pruefe(r[0] == 11 and r[2] == falsch, f"Zettel aus Angriff 1: Platz 2 ist Schlüssel {r[1]}, die E-Zeile steht auf Platz 3")
    makro("altzweitk", r[1])
    makro("altzweittext", caesar(alt, -r[1]))
    makro("altzweitpunkte", komma(deutschpunkte(caesar(alt, -r[1]))))
    for nr, (klartext, k, soll) in zip(ROEMISCH, ZETTEL):
        if not soll:
            platz = rangliste(caesar(klartext, k)).index(k) + 1
            pruefe(2 <= platz <= 5, f"Zettel {nr}: richtige Zeile auf Platz {platz}")
            makro(f"zettelplatz{nr}", platz)
    satz = "OMA MAG KAKAO UND OPA MAG MOKKA"
    g = caesar(satz, 7)
    pruefe(caesar_brechen(g) != 7 and summe_gerundet(satz)[1] >= 20, f"Hereinlege-Satz ({summe_gerundet(satz)[1]} Buchstaben, {deutschpunkte(satz):.1f} Punkte) wird nicht geknackt")
    makro("hereinsatz", satz)
    makro("hereinanzahl", summe_gerundet(satz)[1])
    makro("hereinpunkte", komma(deutschpunkte(satz)))
    makro("hereingeheim", g)
    makro("hereinfalsch", caesar(g, -caesar_brechen(g)))
    # Frage zum Mitnehmen: Brief mit halb richtiger Schlüsseltabelle
    # (13 Buchstaben stimmen, 13 sind untereinander vertauscht).
    werte = []
    for _ in range(2000):
        wahl = rng.sample(range(26), 13)
        ziel = wahl[:]
        while any(x == y for x, y in zip(wahl, ziel)):
            rng.shuffle(ziel)
        tausch = {ALPHABET[x]: ALPHABET[y] for x, y in zip(wahl, ziel)}
        werte.append(deutschpunkte("".join(tausch.get(z, z) for z in KLARTEXT)))
    halb = sum(werte) / len(werte)
    pruefe(5.2 < halb < 6.2, f"Brief mit halb richtiger Tabelle: im Mittel {halb:.2f} Punkte")
    makro("punktehalb", komma(halb))

    # --- 2. und 3. Trefferquoten über die Textlänge ---
    zeilen = []
    for n in LAENGEN:
        treffer_e = treffer_p = gleich = 0
        for _ in range(VERSUCHE):
            start = rng.randrange(len(PROSA) - n)
            schluessel = rng.randrange(1, 26)
            g = caesar(PROSA[start:start + n], schluessel)
            mit_punkten = caesar_brechen(g)
            treffer_e += schluessel_raten(g) == schluessel
            treffer_p += mit_punkten == schluessel
            gleich += mit_punkten == min(range(26), key=lambda k: abstand(caesar(g, -k)))
        zeilen.append((n, 100 * treffer_e / VERSUCHE, 100 * treffer_p / VERSUCHE))
        pruefe(gleich >= 0.99 * VERSUCHE, f"n={n:>3}: E-Methode {zeilen[-1][1]:5.1f} %, Punkte {zeilen[-1][2]:5.1f} %, Punkte und Abstand einig")
    quoten = {n: (e, p) for n, e, p in zeilen}
    pruefe(quoten[20][1] > 90, "ab 20 Buchstaben trifft der Punkte-Brecher in über 90 % der Fälle")
    pruefe(quoten[20][0] < 60, "die E-Methode liegt bei 20 Buchstaben unter 60 %")
    pruefe(quoten[100][1] > 99.5, "bei 100 Buchstaben irrt der Punkte-Brecher praktisch nie")
    pruefe(quoten[100][0] < 97, "die E-Methode irrt auch bei 100 Buchstaben noch")
    makro("trefferemethode", " ".join(f"({n},{e:.1f})" for n, e, _ in zeilen))
    makro("trefferpunkte", " ".join(f"({n},{p:.1f})" for n, _, p in zeilen))
    # Dieselben Werte über der laufenden Nummer der Länge (für das Diagramm,
    # dessen x-Achse die acht Längen gleichmäßig verteilt).
    makro("trefferekurve", " ".join(f"({i},{e:.1f})" for i, (_, e, _) in enumerate(zeilen, 1)))
    makro("trefferpunktekurve", " ".join(f"({i},{p:.1f})" for i, (_, _, p) in enumerate(zeilen, 1)))
    makro("prosalaenge", len(PROSA))

    ZIEL.mkdir(parents=True, exist_ok=True)
    (ZIEL / "werte.tex").write_text("\n".join(aus) + "\n", encoding="utf-8")
    tabelle = ["% Erzeugt von latex/scripts/etappe2_material.py -- nicht von Hand ändern.",
               "\\begin{tabular}{rrr}", "\\toprule",
               "Buchstaben & „Such das E“ & Deutschpunkte \\\\", "\\midrule"]
    tabelle += [f"{n} & {round(e)}\\,\\% & {round(p)}\\,\\% \\\\" for n, e, p in zeilen]
    tabelle += ["\\bottomrule", "\\end{tabular}"]
    (ZIEL / "treffer.tex").write_text("\n".join(tabelle) + "\n", encoding="utf-8")
    print("geschrieben:", ZIEL / "werte.tex", "und treffer.tex")


if __name__ == "__main__":
    main()
