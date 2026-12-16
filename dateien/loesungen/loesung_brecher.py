# region tabelle
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# So oft kommt jeder Buchstabe in deutschen Texten vor, in Prozent.
DEUTSCH = {
    "E": 17.40, "N": 9.78, "I": 7.55, "S": 7.27, "R": 7.00, "A": 6.51,
    "T": 6.15, "D": 5.08, "H": 4.76, "U": 4.35, "L": 3.44, "C": 3.06,
    "G": 3.01, "M": 2.53, "O": 2.51, "B": 1.89, "W": 1.89, "F": 1.66,
    "K": 1.21, "Z": 1.13, "P": 0.79, "V": 0.67, "J": 0.27, "Y": 0.04,
    "X": 0.03, "Q": 0.02,
}
# endregion


# Die Teegesellschaft aus Etappe 1, unverändert.
def caesar(text, schluessel):
    ergebnis = ""
    for zeichen in text:
        if zeichen in ALPHABET:
            platz = ALPHABET.index(zeichen)
            ergebnis += ALPHABET[(platz + schluessel) % 26]
        else:
            ergebnis += zeichen
    return ergebnis


# region e_methode
def schluessel_raten(geheimtext):
    """Erste Idee: Der häufigste Buchstabe wird schon das E sein."""
    haeufigster = "A"
    for buchstabe in ALPHABET:
        if geheimtext.count(buchstabe) > geheimtext.count(haeufigster):
            haeufigster = buchstabe
    return (ALPHABET.index(haeufigster) - ALPHABET.index("E")) % 26


geheim = "HTC DTYO STPC LWWP GPCCFPNVE"
schluessel = schluessel_raten(geheim)
print(schluessel, caesar(geheim, -schluessel))
# endregion


# region punkte
def deutschpunkte(text):
    """Punkte pro Buchstabe: je deutscher der Text, desto mehr.

    Jeder Buchstabe zählt so viel wie sein Prozentwert im Deutschen.
    Geteilt wird durch die Länge, damit kurze und lange Texte
    vergleichbar sind.
    """
    summe = 0
    anzahl = 0
    for zeichen in text:
        if zeichen in ALPHABET:
            summe += DEUTSCH[zeichen]
            anzahl += 1
    return summe / anzahl


print(deutschpunkte("WER BIST DU"))
print(deutschpunkte("PXK UBLM WN"))
# endregion


# region brechen
def caesar_brechen(geheimtext):
    """Probiert alle 26 Schlüssel. Die meisten Punkte gewinnen."""
    bester_schluessel = 0
    beste_punkte = 0
    for schluessel in range(26):
        punkte = deutschpunkte(caesar(geheimtext, -schluessel))
        if punkte > beste_punkte:
            bester_schluessel = schluessel
            beste_punkte = punkte
    return bester_schluessel


schluessel = caesar_brechen(geheim)
print(schluessel, caesar(geheim, -schluessel))
# endregion


# region messen
import random

# Deutscher Text ohne Lücken und Satzzeichen.
with open("prosa.txt") as datei:
    PROSA = datei.read().replace("\n", "")


def trefferquote(brecher, laenge, versuche=1000):
    """Wie oft (in Prozent) findet `brecher` den Schlüssel
    eines Textes mit `laenge` Buchstaben?"""
    treffer = 0
    for _ in range(versuche):
        start = random.randrange(len(PROSA) - laenge)
        schluessel = random.randrange(1, 26)
        geheim = caesar(PROSA[start:start + laenge], schluessel)
        if brecher(geheim) == schluessel:
            treffer += 1
    return 100 * treffer / versuche


for laenge in (5, 10, 15, 20, 30, 40, 60, 100):
    print(laenge,
          trefferquote(schluessel_raten, laenge),
          trefferquote(caesar_brechen, laenge))
# endregion
