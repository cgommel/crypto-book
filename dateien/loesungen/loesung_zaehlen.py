# region zaehlen
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def buchstaben_zaehlen(text):
    """Liefert ein Dictionary Buchstabe -> Anzahl (nur A bis Z)."""
    anzahl = {}
    for buchstabe in ALPHABET:
        anzahl[buchstabe] = 0
    for zeichen in text:
        if zeichen in ALPHABET:
            anzahl[zeichen] += 1
    return anzahl


def rangliste(text):
    """Druckt die Buchstaben nach Häufigkeit sortiert, mit Prozentwert."""
    anzahl = buchstaben_zaehlen(text)
    gesamt = sum(anzahl.values())
    sortiert = sorted(ALPHABET, key=lambda b: anzahl[b], reverse=True)
    for buchstabe in sortiert:
        prozent = 100 * anzahl[buchstabe] / gesamt
        print(buchstabe, anzahl[buchstabe], round(prozent, 1), "%")


# Den Brief aus dem Werkstattbogen findest du als Datei chiffrat.txt.
with open("chiffrat.txt") as datei:
    brief = datei.read()

rangliste(brief)
# endregion
