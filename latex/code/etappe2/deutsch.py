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


def caesar(text, schluessel):
    """Die Teegesellschaft aus Etappe 1."""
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
    haeufigster = max(ALPHABET, key=geheimtext.count)
    return (ALPHABET.index(haeufigster) - ALPHABET.index("E")) % 26
# endregion


# region punkte
def deutschpunkte(text):
    """Jeder Buchstabe bringt so viele Punkte, wie er im Deutschen Prozent hat.

    Geteilt durch die Länge, damit lange und kurze Texte vergleichbar sind.
    Deutscher Text landet bei etwa 7, Buchstabensalat bei etwa 4.
    """
    summe = 0
    anzahl = 0
    for zeichen in text:
        if zeichen in ALPHABET:
            summe += DEUTSCH[zeichen]
            anzahl += 1
    return summe / anzahl
# endregion


# region brechen
def caesar_brechen(geheimtext):
    """Probiert alle 26 Schlüssel und nimmt den mit den meisten Punkten."""
    bester = 0
    for schluessel in range(26):
        versuch = caesar(geheimtext, -schluessel)
        if deutschpunkte(versuch) > deutschpunkte(caesar(geheimtext, -bester)):
            bester = schluessel
    return bester


geheim = "HTC DTYO STPC LWWP GPCCFPNVE"
schluessel = caesar_brechen(geheim)
print(schluessel, caesar(geheim, -schluessel))   # 11 WIR SIND HIER ALLE VERRUECKT
# endregion
