# region verschieben
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def caesar(text, schluessel):
    """Verschiebt jeden Buchstaben um `schluessel` Plätze im Alphabet.

    Alles, was kein Großbuchstabe ist (Leerzeichen!), bleibt stehen.
    """
    ergebnis = ""
    for zeichen in text:
        if zeichen in ALPHABET:
            platz = ALPHABET.index(zeichen)
            ergebnis += ALPHABET[(platz + schluessel) % 26]
        else:
            ergebnis += zeichen
    return ergebnis


geheim = caesar("FOLGE DEM WEISSEN KANINCHEN", 3)
print(geheim)                 # IROJH GHP ZHLVVHQ NDQLQFKHQ
print(caesar(geheim, -3))     # und wieder zurück
# endregion


# region alle_schluessel
def alle_schluessel(geheimtext):
    """Probiert alle 26 Verschiebungen durch und druckt jede aus."""
    for schluessel in range(26):
        print(schluessel, caesar(geheimtext, -schluessel))


alle_schluessel("HTC DTYO STPC LWWP GPCCFPNVE")
# endregion
