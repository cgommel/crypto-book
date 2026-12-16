"""Erzeugt Briefe, Bögen und Zahlen zu Etappe 3 (Vigenère bauen und brechen).

Aufruf (vom Repo-Root):  python3 latex/scripts/etappe3_material.py

Einzige Quelle für beide Briefe, alle Geheimtexte, Abstände, Koinzidenzindizes
und Trefferquoten des Kapitels. Die Funktionen kommen aus Gretas Datei
latex/code/etappe3/vigenere.py (alles vor der Region „messen“), damit Buch und
Code nicht auseinanderlaufen. Die Geheimtexte entstehen mit einer eigenen
Kontrollrechnung; Gretas `vigenere` muss dasselbe liefern.

Geprüft wird, was das Kapitel behauptet:
  1. Der Brecher aus Etappe 2 scheitert am Brief, die Strichliste ist flach.
  2. Carrolls Beispiel von 1868 stimmt Buchstabe für Buchstabe.
  3. Die markierten Wiederholungen liegen dort, wo der Bogen sie zeigt; alle
     echten Abstände sind Vielfache der Schlüssellänge, der zufällige nicht.
  4. Der Koinzidenzindex zeigt die Schlüssellänge, die Spalten liefern das
     Schlüsselwort, der ganze Angriff bricht Brief und Rätsel.
  5. Die Trefferquoten haben die Form, die der Text beschreibt.
Schlägt eine Prüfung fehl, endet das Skript mit Fehlercode.

Ausgabe (eingecheckt):
  latex/abbildungen/etappe3/*.tex            Makros, Raster, Tabellen
  latex/code/etappe3/brief.txt, raetsel.txt  Geheimtexte für Gretas Programme
"""

from __future__ import annotations

import contextlib
import io
import random
import sys
from collections import Counter
from functools import reduce
from math import gcd
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / "scripts"))
from etappe1_material import KLARTEXT as BRIEF_ETAPPE1  # noqa: E402

CODE = WURZEL / "code" / "etappe3"
ZIEL = WURZEL / "abbildungen" / "etappe3"
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SAATWERT = 1865

# --- Die beiden Briefe -------------------------------------------------
# Mit Wortlücken geschrieben, damit die Lösung lesbar bleibt; verschlüsselt
# wird ohne Lücken (sonst verrieten die Lücken die Wortgrenzen und Kasiski
# müsste Abstände mit und ohne Lücken unterscheiden).
BRIEF = (
    "LIEBE GRETA DU HAST UNS SCHON WIEDER ERWISCHT UND DIESMAL SOGAR MIT EINEM "
    "PROGRAMM WIR HABEN UNS DESHALB ETWAS NEUES AUSGEDACHT DIE SCHEIBE BLEIBT "
    "NICHT MEHR STEHEN NACH JEDEM BUCHSTABEN DREHEN WIR SIE WEITER UND WIE WEIT "
    "DAS SAGT UNS EIN GEHEIMES WORT DAS E SIEHT JETZT JEDES MAL ANDERS AUS UND "
    "DEINE STRICHLISTE WIRD FLACH WIE DER TISCH DES HUTMACHERS DIE GRINSEKATZE "
    "HAT ES SCHON VERSUCHT UND IST DARUEBER VERSCHWUNDEN NUR IHR GRINSEN HAENGT "
    "NOCH UEBER DEM WEG WIR SIND GESPANNT WIE LANGE DU BRAUCHST "
    "DEINE ALICE UND DEIN BOB"
)
BRIEF_WORT = "RAUPE"

RAETSEL = (
    "LIEBE GRETA DU HAST ES GESCHAFFT DREIHUNDERT JAHRE LANG GALT DAS ALS "
    "UNMOEGLICH UND DU BRAUCHST DAFUER EINEN NACHMITTAG UNSER FEHLER WAR DAS "
    "KURZE SCHLUESSELWORT WER IMMER WIEDER DASSELBE WORT BENUTZT HINTERLAESST "
    "EIN MUSTER BEIM NAECHSTEN BESUCH ZEIGEN WIR DIR EINE MASCHINE DIE SICH "
    "IHREN SCHLUESSEL SELBST ERFINDET MIT JEDEM TASTENDRUCK DREHT SICH EINE "
    "WALZE WEITER UND DAS MUSTER WIEDERHOLT SICH ERST NACH TAUSENDEN VON "
    "BUCHSTABEN SIE HEISST ENIGMA DAS BEDEUTET RAETSEL "
    "DEINE ALICE UND DEIN BOB"
)
RAETSEL_WORT = "TEEZEIT"

# Bleistift-Übung 1: verschlüsseln, entschlüsseln, Carroll.
BLEI_KLAR, BLEI_WORT = "WER STAHL DIE TORTEN", "HERZ"
BLEI_ANTWORT = "DER HERZBUBE"
CARROLL_KLAR, CARROLL_WORT = "MEETMEONTUESDAYEVENINGATSEVEN", "VIGILANCE"
CARROLL_GEHEIM = "HMKBXEBPXPMYLLYRXIIQTOLTFGZZV"
CARROLL_VON_HAND = 6  # so viele Buchstaben entschlüsselt Greta von Hand

# Angriff 1: Diese Gruppen sind auf dem Bogen markiert. Die Gruppen mit vier
# und mehr Buchstaben stammen aus wiederholten Wörtern, ECB ist Zufall.
MARKIERT = ["AZEXTV", "JRUD", "PFVN", "UEMW", "ECB", "IYEH", "JGYSN", "YVBYG"]
ZUFALLSGRUPPE = "ECB"
RASTERBREITE = 35  # Buchstaben pro Zeile; Vielfaches von 5 und von 7

# Angriff 3: Trefferquoten des ganzen Angriffs.
TEXTLAENGEN = (100, 200, 300, 500)
WORTLAENGEN = (3, 5, 7, 9)
VERSUCHE = 1000


def kontroll_vigenere(text: str, wort: str, richtung: int = 1) -> str:
    """Unabhängige Kontrollrechnung (nur Buchstaben, keine Lücken)."""
    return "".join(
        ALPHABET[(ALPHABET.index(z) + richtung * ALPHABET.index(wort[i % len(wort)])) % 26]
        for i, z in enumerate(text)
    )


def komma(zahl: float, stellen: int = 1) -> str:
    return f"{zahl:.{stellen}f}".replace(".", "{,}")


def pruefe(bedingung: bool, meldung: str) -> None:
    print(("ok      " if bedingung else "FEHLER  ") + meldung)
    if not bedingung:
        sys.exit(1)


def fundstellen(text: str, gruppe: str) -> list[int]:
    """Alle Plätze (ab 1 gezählt), an denen `gruppe` beginnt."""
    return [i + 1 for i in range(len(text) - len(gruppe) + 1) if text.startswith(gruppe, i)]


def tex_raster(text: str, marken: dict[int, tuple[str, int]] | None = None, h: float = 11.2) -> str:
    """Geheimtext als TikZ-Raster mit Platzangaben und Schreibzeile.

    Links steht der Platz des ersten Buchstabens der Zeile, oben der Versatz
    der Spalte: Platz = Zahl links + Zahl oben. `marken` ordnet dem Platz des
    ersten Buchstabens einer markierten Gruppe (Kennbuchstabe, Länge) zu.
    """
    marken = marken or {}
    b = 4.7  # Zellenbreite in mm; h ist der Zeilenabstand
    z = [
        "% Erzeugt von latex/scripts/etappe3_material.py -- nicht von Hand ändern.",
        r"\begin{tikzpicture}[x=1mm, y=1mm, every node/.style={inner sep=0pt}]",
    ]
    for s in range(RASTERBREITE):
        z.append(rf"\node[font=\sffamily\tiny, text=black!55, anchor=base] at ({(s + 0.5) * b:.2f}, 3.2) {{+{s}}};")
    for start, (kennung, laenge) in sorted(marken.items()):
        zeile, spalte = divmod(start - 1, RASTERBREITE)
        if spalte + laenge > RASTERBREITE:
            raise SystemExit(f"Gruppe {kennung} an Platz {start} bricht über das Zeilenende")
        x0, y0 = spalte * b, -zeile * h
        z.append(rf"\fill[\rasterfarbe!22] ({x0 + 0.15:.2f}, {y0 - 1.6:.2f}) rectangle ({x0 + laenge * b - 0.15:.2f}, {y0 - 6.0:.2f});")
        z.append(rf"\draw[\rasterfarbe!75!black, line width=0.3mm] ({x0 + 0.15:.2f}, {y0 - 1.6:.2f}) rectangle ({x0 + laenge * b - 0.15:.2f}, {y0 - 6.0:.2f});")
        z.append(rf"\node[font=\sffamily\bfseries\scriptsize, text=\rasterfarbe!50!black, anchor=south west] at ({x0 + 0.2:.2f}, {y0 - 1.3:.2f}) {{{kennung}}};")
    for i, buchstabe in enumerate(text):
        zeile, spalte = divmod(i, RASTERBREITE)
        x, y = (spalte + 0.5) * b, -zeile * h
        if spalte == 0:
            z.append(rf"\node[font=\sffamily\scriptsize, text=black!55, anchor=base east] at (-1.6, {y - 5.0:.2f}) {{{i + 1}}};")
        z.append(rf"\node[font=\ttfamily\bfseries\large, anchor=base] at ({x:.2f}, {y - 5.0:.2f}) {{{buchstabe}}};")
        z.append(rf"\draw[gray, line width=0.3pt] ({x - 0.4 * b:.2f}, {y - 10.0:.2f}) -- ({x + 0.4 * b:.2f}, {y - 10.0:.2f});")
    z.append(r"\end{tikzpicture}")
    return "\n".join(z) + "\n"


def tex_quadrat() -> str:
    """Das Vigenère-Quadrat: 26 Cäsar-Alphabete untereinander."""
    b = 4.7  # Kantenlänge einer Zelle in mm
    z = [
        "% Erzeugt von latex/scripts/etappe3_material.py -- nicht von Hand ändern.",
        r"\begin{tikzpicture}[x=1mm, y=1mm, every node/.style={inner sep=0pt}]",
        rf"\fill[\rasterfarbe!22] (0, 0) rectangle ({27 * b:.2f}, {-b:.2f});",
        rf"\fill[\rasterfarbe!22] (0, 0) rectangle ({b:.2f}, {-27 * b:.2f});",
    ]
    for i in range(28):
        staerke = "0.3mm" if i in (0, 1, 27) else "0.1mm"
        z.append(rf"\draw[black!45, line width={staerke}] (0, {-i * b:.2f}) -- ({27 * b:.2f}, {-i * b:.2f});")
        z.append(rf"\draw[black!45, line width={staerke}] ({i * b:.2f}, 0) -- ({i * b:.2f}, {-27 * b:.2f});")
    for i, buchstabe in enumerate(ALPHABET, 1):
        # Kopfzeile: Klartext. Kopfspalte: Schlüsselbuchstabe.
        z.append(rf"\node[font=\ttfamily\bfseries\small, anchor=base] at ({(i + 0.5) * b:.2f}, {-0.5 * b - 1.3:.2f}) {{{buchstabe}}};")
        z.append(rf"\node[font=\ttfamily\bfseries\small, anchor=base] at ({0.5 * b:.2f}, {-(i + 0.5) * b - 1.3:.2f}) {{{buchstabe}}};")
    for zeile in range(26):
        for spalte in range(26):
            buchstabe = ALPHABET[(zeile + spalte) % 26]
            z.append(rf"\node[font=\ttfamily\footnotesize, anchor=base] at ({(spalte + 1.5) * b:.2f}, {-(zeile + 1.5) * b - 1.2:.2f}) {{{buchstabe}}};")
    z.append(rf"\node[font=\sffamily\scriptsize, anchor=south west] at ({b:.2f}, 1.0) {{Klartextbuchstabe $\rightarrow$}};")
    z.append(rf"\node[font=\sffamily\scriptsize, anchor=north west, rotate=-90] at (-1.0, {-b:.2f}) {{Schlüsselbuchstabe $\rightarrow$}};")
    z.append(r"\end{tikzpicture}")
    return "\n".join(z) + "\n"


def zellen(text: str) -> str:
    """Buchstabenliste für ein Schreibraster ('-' = Wortlücke)."""
    return ",".join("-" if z == " " else z for z in text)


def main() -> None:
    aus: list[str] = [
        "% Erzeugt von latex/scripts/etappe3_material.py -- nicht von Hand ändern.",
        "% \\gdef, weil die Kapitel in einer \\foreach-Schleife (Gruppe) geladen werden.",
    ]

    def makro(name: str, wert: object) -> None:
        aus.append(f"\\gdef\\{name}{{{wert}}}")

    kopf = "% Erzeugt von latex/scripts/etappe3_material.py -- nicht von Hand ändern.\n"
    ZIEL.mkdir(parents=True, exist_ok=True)

    # --- Geheimtexte erzeugen (vor dem Laden von Gretas Code: der liest brief.txt) ---
    klar = BRIEF.replace(" ", "")
    geheim = kontroll_vigenere(klar, BRIEF_WORT)
    raetsel_klar = RAETSEL.replace(" ", "")
    raetsel = kontroll_vigenere(raetsel_klar, RAETSEL_WORT)
    (CODE / "brief.txt").write_text(geheim + "\n", encoding="utf-8")
    (CODE / "raetsel.txt").write_text(raetsel + "\n", encoding="utf-8")

    # --- Gretas Code laden, ohne die Messung; Probeausgaben werden verschluckt ---
    quelle = (CODE / "vigenere.py").read_text().split("# region messen")[0]
    ns: dict = {}
    with contextlib.chdir(CODE), contextlib.redirect_stdout(io.StringIO()) as ausgabe:
        exec(compile(quelle, "vigenere.py", "exec"), ns)
    deutsch: dict[str, float] = ns["DEUTSCH"]
    caesar, deutschpunkte, caesar_brechen = ns["caesar"], ns["deutschpunkte"], ns["caesar_brechen"]
    vigenere, abstaende = ns["vigenere"], ns["abstaende"]
    index, index_nach_spalten = ns["koinzidenzindex"], ns["index_nach_spalten"]
    vigenere_brechen, laenge_raten, knacken = ns["vigenere_brechen"], ns["laenge_raten"], ns["vigenere_knacken"]
    zeilen_ausgabe = ausgabe.getvalue().splitlines()

    pruefe(vigenere(klar, BRIEF_WORT) == geheim, "Gretas vigenere stimmt mit der Kontrollrechnung überein")
    pruefe(vigenere(geheim, BRIEF_WORT, -1) == klar, "Entschlüsseln mit richtung=-1 liefert den Brief")
    makro("vgbrieflaenge", len(klar))
    makro("vgbrieflaengeminus", len(klar) - 1)
    makro("vgwort", BRIEF_WORT)
    makro("vgwortlaenge", len(BRIEF_WORT))
    makro("vgklartext", BRIEF)
    makro("vggeheimanfang", geheim[:40])

    # --- 1. Der Brecher aus Etappe 2 scheitert, die Strichliste ist flach ---
    k = caesar_brechen(geheim)
    versuch = caesar(geheim, -k)
    pruefe(deutschpunkte(versuch) < 5.5, f"Cäsar-Brecher am Brief: Schlüssel {k}, nur {deutschpunkte(versuch):.2f} Punkte")
    pruefe(zeilen_ausgabe[0].startswith(f"{k} {versuch[:40]}"), "erste Ausgabezeile von vigenere.py passt dazu")
    makro("vgcaesarschluessel", k)
    makro("vgcaesartext", versuch[:40])
    makro("vgcaesarpunkte", komma(deutschpunkte(versuch)))
    zaehlung = Counter(geheim)
    (top, top_n), (zweit, zweit_n) = zaehlung.most_common(2)
    selten, selten_n = min(((b, zaehlung[b]) for b in ALPHABET), key=lambda paar: paar[1])
    e_n = Counter(klar)["E"]
    pruefe(100 * top_n / len(geheim) < 8 and selten_n >= 3, f"Strichliste flach: {top} {top_n}-mal ({100 * top_n / len(geheim):.1f} %), seltenster {selten} {selten_n}-mal")
    pruefe(len(zaehlung) == 26, "alle 26 Buchstaben kommen im Geheimtext vor")
    makro("vgtop", top)
    makro("vgtopanzahl", top_n)
    makro("vgtopprozent", komma(100 * top_n / len(geheim)))
    makro("vgzweit", zweit)
    makro("vgzweitanzahl", zweit_n)
    makro("vgselten", selten)
    makro("vgseltenanzahl", selten_n)
    makro("vgklaranzahlE", e_n)
    makro("vgklarprozentE", komma(100 * e_n / len(klar)))
    makro("vgerwartetE", round(0.174 * len(klar)))

    # --- Bleistift-Übung 1 ---
    blei_geheim = vigenere(BLEI_KLAR, BLEI_WORT)
    antwort_geheim = vigenere(BLEI_ANTWORT, BLEI_WORT)
    pruefe(vigenere(blei_geheim, BLEI_WORT, -1) == BLEI_KLAR, f"Bleistift 1: {BLEI_KLAR} -> {blei_geheim}")
    pruefe(zeilen_ausgabe[27] == blei_geheim, "Probeausgabe von vigenere() in vigenere.py ist dieser Geheimtext")
    makro("vgbleiklar", BLEI_KLAR)
    makro("vgbleiwort", BLEI_WORT)
    makro("vgbleigeheim", blei_geheim)
    makro("vgbleizellen", zellen(BLEI_KLAR))
    makro("vgbleianzahl", len(BLEI_KLAR.replace(" ", "")))
    # Schlüsselzeile der Lösung: das Wort, immer wieder, in den Lücken ausgesetzt.
    nummer, schluesselzeile = 0, ""
    for zeichen in BLEI_KLAR:
        schluesselzeile += " " if zeichen == " " else BLEI_WORT[nummer % len(BLEI_WORT)]
        nummer += zeichen != " "
    makro("vgbleischluesselzeile", schluesselzeile)
    # Was aus den E des Klartexts wird (Frage in der Übung).
    ohne = BLEI_KLAR.replace(" ", "")
    e_bilder = [vigenere(ohne, BLEI_WORT)[i] for i, z in enumerate(ohne) if z == "E"]
    pruefe(len(e_bilder) == 3 and len(set(e_bilder)) == 3, f"Bleistift 1: die drei E werden zu {e_bilder}")
    makro("vgbleiebilder", ", ".join(e_bilder[:-1]) + " und " + e_bilder[-1])
    makro("vgbleieanzahl", len(e_bilder))
    makro("vgbleieverschieden", len(set(e_bilder)))
    # Umgekehrt: ein Geheimbuchstabe, hinter dem verschiedene Klartextbuchstaben stecken.
    g_ohne = vigenere(ohne, BLEI_WORT)
    doppelt = next(b for b, n in Counter(g_ohne).most_common() if len({ohne[i] for i, z in enumerate(g_ohne) if z == b}) > 1)
    herkunft = sorted({ohne[i] for i, z in enumerate(g_ohne) if z == doppelt})
    makro("vgbleidoppelt", doppelt)
    makro("vgbleidoppeltherkunft", ", ".join(herkunft[:-1]) + " und " + herkunft[-1])
    makro("vgantwortgeheim", antwort_geheim)
    makro("vgantwortklar", BLEI_ANTWORT)
    makro("vgantwortzellen", zellen(antwort_geheim))
    makro("vgschluesselzahl", f"{26 ** 5:,}".replace(",", "\\,"))

    # Beispiele im Fließtext und in Python-Einheit 2.
    pruefe(vigenere("ALICE", "HUT") == "HFBJY", "Textbeispiel: ALICE mit HUT wird HFBJY")
    makro("vgbeispielgeheim", vigenere("ALICE", "HUT"))
    lauter_e = vigenere("E" * 12, BLEI_WORT)
    pruefe(lauter_e == caesar(BLEI_WORT, 4) * 3, f"zwölf E mit {BLEI_WORT}: {lauter_e}")
    makro("vglautere", lauter_e)
    makro("vglauterewort", caesar(BLEI_WORT, 4))
    wied_a, wied_b = vigenere("DIEKATZEDIEMAUS", BLEI_WORT), vigenere("DIEMAUSDIEKATZE", BLEI_WORT)
    pruefe(wied_a[0:3] == wied_a[8:11] and wied_b[0:3] != wied_b[7:10], f"Wiederholung: {wied_a} (Abstand 8), {wied_b} (Abstand 7)")
    makro("vgwiedA", wied_a)
    makro("vgwiedB", wied_b)
    makro("vgwiedgruppe", wied_a[0:3])
    makro("vgwiedanders", wied_b[7:10])
    # Zufällige Wiederholungen: Überschlag für Angriff 1 (d).
    paare = len(klar) * (len(klar) - 1) // 2
    makro("vgpaare", f"{paare:,}".replace(",", "\\,"))
    makro("vgpaaregerundet", f"{round(paare, -3):,}".replace(",", "\\,"))
    makro("vgzufalldreier", komma(paare / 26 ** 3, 0))
    makro("vgzufallvierer", komma(paare / 26 ** 4))
    pruefe(4 < paare / 26 ** 3 < 7 and paare / 26 ** 4 < 0.3, f"Überschlag Zufallstreffer: Dreier {paare / 26 ** 3:.1f}, Vierer {paare / 26 ** 4:.2f}")

    # --- 2. Carroll 1868 ---
    pruefe(vigenere(CARROLL_KLAR, CARROLL_WORT) == CARROLL_GEHEIM, "Carrolls Beispiel: MEET ME ON TUESDAY ... mit VIGILANCE stimmt")
    makro("vgcarrollgeheim", CARROLL_GEHEIM)
    makro("vgcarrollwort", CARROLL_WORT)
    makro("vgcarrollzellen", zellen(CARROLL_GEHEIM))
    makro("vgcarrollvonhand", CARROLL_VON_HAND)
    makro("vgcarrollanfang", CARROLL_KLAR[:CARROLL_VON_HAND])
    makro("vgcarrollklar", "MEET ME ON TUESDAY EVENING AT SEVEN")

    # --- 3. Kasiski von Hand: markierte Gruppen ---
    marken: dict[int, tuple[str, int]] = {}
    zeilen_loesung, zeilen_bogen, echte = [], [], []
    for kennung, gruppe in zip("abcdefghij", MARKIERT):
        orte = fundstellen(geheim, gruppe)
        pruefe(len(orte) == 2, f"Gruppe {kennung} {gruppe}: Plätze {orte}, Klartext {[klar[o - 1:o - 1 + len(gruppe)] for o in orte]}")
        abstand = orte[1] - orte[0]
        zufall = gruppe == ZUFALLSGRUPPE
        pruefe((abstand % len(BRIEF_WORT) != 0) == zufall, f"  Abstand {abstand} ist {'kein' if zufall else 'ein'} Vielfaches von {len(BRIEF_WORT)}")
        if not zufall:
            echte.append(abstand)
            pruefe(klar[orte[0] - 1:orte[0] - 1 + len(gruppe)] == klar[orte[1] - 1:orte[1] - 1 + len(gruppe)], "  dahinter steht zweimal derselbe Klartext")
        else:
            makro("vgzufallkennung", kennung)
            makro("vgzufallgruppe", gruppe)
            makro("vgzufallabstand", abstand)
            makro("vgzufallklarA", klar[orte[0] - 1:orte[0] - 1 + len(gruppe)])
            makro("vgzufallklarB", klar[orte[1] - 1:orte[1] - 1 + len(gruppe)])
        for ort in orte:
            marken[ort] = (kennung, len(gruppe))
        teiler = ", ".join(str(t) for t in range(2, 11) if abstand % t == 0) or "keiner"
        klartext = klar[orte[0] - 1:orte[0] - 1 + len(gruppe)] if not zufall else "Zufall"
        zeilen_loesung.append(f"{kennung} & \\texttt{{{gruppe}}} & {orte[0]} & {orte[1]} & {abstand} & {teiler} & \\texttt{{{klartext}}} \\\\")
        zeilen_bogen.append(f"{kennung} & \\ttfamily\\bfseries {gruppe} & & & " + "& " * 9 + "\\\\ \\hline")
    pruefe(reduce(gcd, echte) == len(BRIEF_WORT), f"größter gemeinsamer Teiler der echten Abstände {sorted(echte)} ist {len(BRIEF_WORT)}")
    makro("vggruppenzahl", len(MARKIERT))
    makro("vgrasterbreite", RASTERBREITE)
    makro("vgechteabstaende", ", ".join(str(a) for a in sorted(echte)))
    (ZIEL / "brief.tex").write_text(tex_raster(geheim, marken, h=12.6), encoding="utf-8")
    (ZIEL / "kasiski-loesung.tex").write_text(
        kopf + "\\begin{tabular}{@{}llrrrll@{}}\n\\toprule\n"
        "& Gruppe & 1. Platz & 2. Platz & Abstand & teilbar durch & Klartext \\\\\n\\midrule\n"
        + "\n".join(zeilen_loesung) + "\n\\bottomrule\n\\end{tabular}\n", encoding="utf-8")
    (ZIEL / "kasiski-bogen.tex").write_text(
        kopf + "\\begin{tabular}{@{}c|p{18mm}|p{17mm}|p{17mm}|p{19mm}|" + "p{6.4mm}|" * 9 + "@{}}\n"
        "& \\footnotesize Gruppe & \\footnotesize 1. Platz & \\footnotesize 2. Platz & \\footnotesize Abstand & "
        + " & ".join(f"\\footnotesize\\centering {t}" + ("\\arraybackslash" if t == 10 else "") for t in range(2, 11))
        + " \\\\ \\hline\n" + "\n".join(zeilen_bogen) + "\n\\end{tabular}\n", encoding="utf-8")

    # --- Kasiski in Python: Dreiergruppen und ihre Teiler ---
    gefunden = abstaende(geheim)
    teilbar = {t: sum(a % t == 0 for a in gefunden) for t in range(2, 13)}
    pruefe(teilbar[5] > 0.75 * len(gefunden), f"Dreiergruppen: {teilbar[5]} von {len(gefunden)} Abständen durch 5 teilbar")
    pruefe(max(v for t, v in teilbar.items() if t not in (5, 10)) < 0.6 * teilbar[5], f"  kein anderer Teiler kommt in die Nähe: {teilbar}")
    pruefe(zeilen_ausgabe[28] == f"{len(gefunden)} Abstände", "Ausgabe von vigenere.py passt dazu")
    makro("vgabstaendezahl", len(gefunden))
    makro("vgabstaendefuenf", teilbar[5])
    makro("vgabstaendezehn", teilbar[10])
    makro("vgabstaendezwei", teilbar[2])
    makro("vgabstaendedrei", teilbar[3])
    makro("vgabstaenderest", len(gefunden) - teilbar[5])
    (ZIEL / "teiler.tex").write_text(
        kopf + "\\begin{tabular}{@{}l" + "r" * 11 + "@{}}\n\\toprule\nTeiler & "
        + " & ".join(str(t) for t in range(2, 13)) + " \\\\\n\\midrule\nteilbare Abstände & "
        + " & ".join(str(teilbar[t]) for t in range(2, 13)) + " \\\\\n\\bottomrule\n\\end{tabular}\n", encoding="utf-8")
    vierer = abstaende(geheim, 4)
    pruefe(all(a % 5 == 0 for a in vierer), f"Vierergruppen: alle {len(vierer)} Abstände durch 5 teilbar")
    makro("vgviererzahl", len(vierer))

    # --- 4. Koinzidenzindex ---
    index_deutsch = sum(p * p for p in deutsch.values()) / 100
    index_zufall = 100 / 26
    pruefe(abs(index("ANANAS") - 100 * 8 / 30) < 1e-9, "ANANAS: 8 von 30 Paaren, 26,7 %")
    pruefe(abs(index_deutsch - 7.6) < 0.05 and abs(index_zufall - 3.8) < 0.05, f"Messlatte: Deutsch {index_deutsch:.2f} %, Zufall {index_zufall:.2f} %")
    prosa = "".join((CODE / "prosa.txt").read_text().split())
    pruefe(prosa == "".join((WURZEL / "code" / "etappe2" / "prosa.txt").read_text().split()), "prosa.txt ist dieselbe Datei wie in Etappe 2")
    werte = {"prosa": index(prosa), "klar": index(klar), "geheim": index(geheim),
             "etappe1": index(BRIEF_ETAPPE1), "caesar": index(caesar(klar, 7))}
    pruefe(abs(werte["prosa"] - 7.6) < 0.6 and abs(werte["klar"] - 7.6) < 0.6, f"Index prosa.txt {werte['prosa']:.2f}, Brief im Klartext {werte['klar']:.2f}")
    pruefe(abs(werte["caesar"] - werte["klar"]) < 1e-9, "Cäsar ändert den Index nicht")
    pruefe(4.0 < werte["geheim"] < 4.8, f"Index des Geheimtexts {werte['geheim']:.2f}")
    makro("vgindexdeutsch", komma(index_deutsch))
    # Messlatte der Deutschpunkte aus Etappe 2 (dieselben Zahlen); eigene Makros,
    # weil der Auszug der Etappe 3 die Werte der Etappe 2 nicht lädt.
    makro("vgpunktedeutsch", komma(index_deutsch))
    makro("vgpunktesalat", komma(sum(deutsch.values()) / 26))
    makro("vgindexzufall", komma(index_zufall))
    makro("vgindexprosa", komma(werte["prosa"]))
    makro("vgindexklar", komma(werte["klar"]))
    makro("vgindexgeheim", komma(werte["geheim"]))
    makro("vgindexetappeI", komma(werte["etappe1"]))
    makro("vgindexananas", komma(index("ANANAS")))
    makro("vgindexEE", komma(17.4 * 17.4 / 100))
    spalten = {n: index_nach_spalten(geheim, n) for n in range(1, 13)}
    pruefe(spalten[5] > 6.5 and spalten[10] > 6.5, f"Index nach Spalten: Länge 5 {spalten[5]:.2f}, Länge 10 {spalten[10]:.2f}")
    sonst = [v for n, v in spalten.items() if n not in (5, 10)]
    pruefe(max(sonst) < 5.0, f"  alle anderen Längen zwischen {min(sonst):.2f} und {max(sonst):.2f}")
    makro("vgindexfuenf", komma(spalten[5]))
    makro("vgindexzehn", komma(spalten[10]))
    makro("vgindexsonstmin", komma(min(sonst)))
    makro("vgindexsonstmax", komma(max(sonst)))
    makro("vgindexkurve", " ".join(f"({n},{v:.2f})" for n, v in spalten.items()))
    (ZIEL / "index.tex").write_text(
        kopf + "\\begin{tabular}{@{}l" + "r" * 12 + "@{}}\n\\toprule\nLänge & "
        + " & ".join(str(n) for n in spalten) + " \\\\\n\\midrule\nIndex in \\% & "
        + " & ".join(komma(v) for v in spalten.values()) + " \\\\\n\\bottomrule\n\\end{tabular}\n", encoding="utf-8")

    # --- Angriff 2: Spalte für Spalte ---
    zeilen_spalten = []
    for nummer in range(5):
        spalte = geheim[nummer::5]
        k = caesar_brechen(spalte)
        (haeufig, haeufig_n), = Counter(spalte).most_common(1)
        pruefe(ALPHABET[k] == BRIEF_WORT[nummer], f"Spalte {nummer + 1}: {len(spalte)} Buchstaben, häufigster {haeufig} ({haeufig_n}), Index {index(spalte):.1f}, Schlüssel {k} = {ALPHABET[k]}")
        zeilen_spalten.append(f"{nummer + 1} & {len(spalte)} & \\texttt{{{haeufig}}} ({haeufig_n}-mal) & {komma(index(spalte))} & {k} & \\texttt{{{ALPHABET[k]}}} \\\\")
        if nummer == 0:
            makro("vgspalteIanfang", spalte[:30])
            makro("vgspalteIlaenge", len(spalte))
            makro("vgspalteIindex", komma(index(spalte)))
            makro("vgspalteItop", haeufig)
            makro("vgspalteItopanzahl", haeufig_n)
            makro("vgspalteItopprozent", round(100 * haeufig_n / len(spalte)))
            makro("vgspalteIschluessel", k)
    (ZIEL / "spalten.tex").write_text(
        kopf + "\\begin{tabular}{@{}rrlrrl@{}}\n\\toprule\n"
        "Spalte & Buchstaben & häufigster & Index in \\% & \\texttt{caesar\\_brechen} & Schlüsselbuchstabe \\\\\n\\midrule\n"
        + "\n".join(zeilen_spalten) + "\n\\bottomrule\n\\end{tabular}\n", encoding="utf-8")
    pruefe(vigenere_brechen(geheim, 5) == BRIEF_WORT and knacken(geheim) == BRIEF_WORT, "vigenere_brechen und vigenere_knacken finden das Schlüsselwort")
    pruefe(vigenere_brechen(geheim, 10) == BRIEF_WORT * 2, "mit Länge 10 kommt das Wort doppelt heraus")
    # Abkürzung über den bekannten Briefanfang.
    anfang = "LIEBE"
    pruefe(klar.startswith(anfang) and BRIEF_ETAPPE1.startswith("LIEBE GRETA"), "beide Briefe beginnen mit LIEBE GRETA")
    pruefe(kontroll_vigenere(geheim[:5], anfang, -1) == BRIEF_WORT, f"Geheimtext {geheim[:5]} minus {anfang} ergibt das Schlüsselwort")
    makro("vgcribgeheim", geheim[:5])
    makro("vgcribklar", anfang)
    makro("vgcribzehn", kontroll_vigenere(geheim[:10], "LIEBEGRETA", -1))
    pruefe(klar.endswith("DEINEALICEUNDDEINBOB"), "der Brief endet wie der aus Etappe 1")

    # --- Rätsel zum Mitnehmen ---
    r_spalten = {n: index_nach_spalten(raetsel, n) for n in range(1, 15)}
    pruefe(laenge_raten(raetsel) == len(RAETSEL_WORT) and knacken(raetsel) == RAETSEL_WORT, f"Rätsel: Angriff findet {knacken(raetsel)}")
    pruefe(vigenere(raetsel, RAETSEL_WORT, -1) == raetsel_klar, "Rätsel lässt sich mit dem Wort entschlüsseln")
    r_sonst = [v for n, v in r_spalten.items() if n % 7]
    pruefe(r_spalten[7] > 7 and max(r_sonst) < 5.6, f"Rätsel: Index bei Länge 7 {r_spalten[7]:.2f}, sonst höchstens {max(r_sonst):.2f}")
    makro("vgraetsellaenge", len(raetsel))
    makro("vgraetselwort", RAETSEL_WORT)
    makro("vgraetselwortlaenge", len(RAETSEL_WORT))
    makro("vgraetselklartext", RAETSEL)
    makro("vgraetselindex", komma(index(raetsel)))
    makro("vgraetselindexsieben", komma(r_spalten[7]))
    makro("vgraetselindexsonst", komma(max(r_sonst)))
    makro("vgraetselverschiedene", len(set(RAETSEL_WORT)))
    (ZIEL / "raetsel.tex").write_text(tex_raster(raetsel), encoding="utf-8")
    (ZIEL / "quadrat.tex").write_text(tex_quadrat(), encoding="utf-8")

    # --- 5. Trefferquoten des ganzen Angriffs ---
    rng = random.Random(SAATWERT)
    quoten: dict[tuple[int, int], float] = {}
    doppelte_fehler = fehler_drei = 0
    for n in TEXTLAENGEN:
        for wl in WORTLAENGEN:
            treffer = 0
            for _ in range(VERSUCHE):
                start = rng.randrange(len(prosa) - n)
                wort = "".join(rng.choice(ALPHABET) for _ in range(wl))
                gefunden_wort = knacken(vigenere(prosa[start:start + n], wort))
                treffer += gefunden_wort == wort
                if (n, wl) == (500, 3) and gefunden_wort != wort:
                    fehler_drei += 1
                    doppelte_fehler += len(set(wort)) < 3
            quoten[n, wl] = 100 * treffer / VERSUCHE
        print(f"        n={n:>3}: " + "  ".join(f"L={wl}: {quoten[n, wl]:5.1f} %" for wl in WORTLAENGEN))
    pruefe(quoten[100, 9] < 15 and quoten[100, 3] > 60, "100 Buchstaben: kurzes Wort meist gefunden, langes fast nie")
    pruefe(quoten[500, 5] > 99 and quoten[500, 7] > 99 and quoten[500, 9] > 93, "500 Buchstaben reichen für Wörter bis Länge 9")
    pruefe(all(quoten[a, wl] <= quoten[b, wl] + 3 for wl in WORTLAENGEN for a, b in zip(TEXTLAENGEN, TEXTLAENGEN[1:])), "mehr Text hilft immer")
    pruefe(90 < quoten[500, 3] < 98, f"Wortlänge 3 bleibt bei {quoten[500, 3]:.1f} % hängen")
    pruefe(fehler_drei > 0 and doppelte_fehler >= 0.9 * fehler_drei, f"  Ursache: {doppelte_fehler} von {fehler_drei} Fehlschlägen haben einen doppelten Buchstaben im Wort")
    # Warum: Sind zwei der drei Schlüsselbuchstaben gleich, dann teilen sich zwei
    # Drittel des Texts eine Verschiebung. Der Index des unzerlegten Texts liegt
    # dann um 6, also an der Schwelle von laenge_raten, und kippt oft darüber.
    erwartung = 5 / 9 * index_deutsch + 4 / 9 * index_zufall
    indizes, zu_kurz = [], 0
    for _ in range(400):
        start = rng.randrange(len(prosa) - 500)
        a, b = rng.sample(ALPHABET, 2)
        g = vigenere(prosa[start:start + 500], rng.choice([a + a + b, a + b + a, b + a + a]))
        indizes.append(index(g))
        zu_kurz += laenge_raten(g) == 1
    mittel = sum(indizes) / len(indizes)
    pruefe(abs(mittel - erwartung) < 0.3, f"  Wort mit doppeltem Buchstaben: Index unzerlegt im Mittel {mittel:.2f} (Überschlag {erwartung:.2f})")
    pruefe(0.25 < zu_kurz / 400 < 0.75, f"  in {zu_kurz / 4:.0f} % dieser Fälle rät laenge_raten die Länge 1")
    makro("vgdoppeltindex", komma(mittel))
    makro("vgdoppeltquote", round(zu_kurz / 4))
    makro("vgquotedreilang", round(quoten[500, 3]))
    for n in TEXTLAENGEN:
        for wl in WORTLAENGEN:
            makro(f"vgquote{'abcd'[TEXTLAENGEN.index(n)]}{'abcd'[WORTLAENGEN.index(wl)]}", round(quoten[n, wl]))
    (ZIEL / "treffer.tex").write_text(
        kopf + "\\begin{tabular}{@{}rrrrr@{}}\n\\toprule\n"
        "& \\multicolumn{4}{c}{Länge des Schlüsselworts} \\\\\nBuchstaben im Text & "
        + " & ".join(str(wl) for wl in WORTLAENGEN) + " \\\\\n\\midrule\n"
        + "\n".join(f"{n} & " + " & ".join(f"{round(quoten[n, wl])}\\,\\%" for wl in WORTLAENGEN) + " \\\\" for n in TEXTLAENGEN)
        + "\n\\bottomrule\n\\end{tabular}\n", encoding="utf-8")

    (ZIEL / "werte.tex").write_text("\n".join(aus) + "\n", encoding="utf-8")
    print("geschrieben:", ZIEL, "sowie brief.txt und raetsel.txt in", CODE)


if __name__ == "__main__":
    main()
