ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Aus brecher.py (Etappe 2), unverändert übernommen: die Tabelle,
# die Teegesellschaft, die Deutschpunkte und der Brecher.
DEUTSCH = {
    "E": 17.40, "N": 9.78, "I": 7.55, "S": 7.27, "R": 7.00, "A": 6.51,
    "T": 6.15, "D": 5.08, "H": 4.76, "U": 4.35, "L": 3.44, "C": 3.06,
    "G": 3.01, "M": 2.53, "O": 2.51, "B": 1.89, "W": 1.89, "F": 1.66,
    "K": 1.21, "Z": 1.13, "P": 0.79, "V": 0.67, "J": 0.27, "Y": 0.04,
    "X": 0.03, "Q": 0.02,
}


def caesar(text, schluessel):
    ergebnis = ""
    for zeichen in text:
        if zeichen in ALPHABET:
            platz = ALPHABET.index(zeichen)
            ergebnis += ALPHABET[(platz + schluessel) % 26]
        else:
            ergebnis += zeichen
    return ergebnis


def deutschpunkte(text):
    summe = 0
    anzahl = 0
    for zeichen in text:
        if zeichen in ALPHABET:
            summe += DEUTSCH[zeichen]
            anzahl += 1
    return summe / anzahl


def caesar_brechen(geheimtext):
    bester_schluessel = 0
    beste_punkte = 0
    for schluessel in range(26):
        punkte = deutschpunkte(caesar(geheimtext, -schluessel))
        if punkte > beste_punkte:
            bester_schluessel = schluessel
            beste_punkte = punkte
    return bester_schluessel


# region brief
# Der neue Brief von Alice und Bob, diesmal ohne Wortlücken.
with open("brief.txt") as datei:
    brief = datei.read().strip()

schluessel = caesar_brechen(brief)
versuch = caesar(brief, -schluessel)
print(schluessel, versuch[:40], deutschpunkte(versuch))

for buchstabe in ALPHABET:
    print(buchstabe, brief.count(buchstabe))
# endregion


# region vigenere
def vigenere(text, schluesselwort, richtung=1):
    """Cäsar, bei dem jeder Buchstabe einen eigenen Schlüssel hat.

    Der erste Buchstabe rückt so weit, wie der erste Buchstabe
    des Schlüsselworts sagt (A = 0, B = 1 ...), der zweite so
    weit wie der zweite, und nach dem letzten geht es von vorn
    los. Mit richtung=-1 wird entschlüsselt.
    """
    ergebnis = ""
    nummer = 0
    for zeichen in text:
        if zeichen in ALPHABET:
            stelle = nummer % len(schluesselwort)
            schluessel = ALPHABET.index(schluesselwort[stelle])
            ergebnis += caesar(zeichen, richtung * schluessel)
            nummer += 1
        else:
            ergebnis += zeichen
    return ergebnis


print(vigenere("WER STAHL DIE TORTEN", "HERZ"))
# endregion


# region abstaende
def abstaende(text, laenge=3):
    """Sucht Gruppen aus `laenge` Buchstaben, die später noch
    einmal vorkommen, und sammelt die Abstände dazwischen."""
    ergebnis = []
    for platz in range(len(text) - laenge):
        gruppe = text[platz:platz + laenge]
        naechster = text.find(gruppe, platz + 1)
        if naechster != -1:
            ergebnis.append(naechster - platz)
    return ergebnis


gefunden = abstaende(brief)
print(len(gefunden), "Abstände")
for teiler in range(2, 13):
    teilbar = 0
    for abstand in gefunden:
        if abstand % teiler == 0:
            teilbar += 1
    print(teiler, teilbar)
# endregion


# region index
def koinzidenzindex(text):
    """Zwei Buchstaben blind aus dem Text gezogen: Wie
    wahrscheinlich (in Prozent) sind beide gleich?"""
    paare = 0
    gesamt = 0
    for buchstabe in ALPHABET:
        anzahl = text.count(buchstabe)
        paare += anzahl * (anzahl - 1)
        gesamt += anzahl
    return 100 * paare / (gesamt * (gesamt - 1))


print(koinzidenzindex("ANANAS"))
print(koinzidenzindex(brief))
# endregion


# region spalten
def index_nach_spalten(text, laenge):
    """Zerlegt den Text in `laenge` Spalten und liefert den
    Durchschnitt ihrer Koinzidenzindizes."""
    summe = 0
    for nummer in range(laenge):
        spalte = text[nummer::laenge]
        summe += koinzidenzindex(spalte)
    return summe / laenge


for laenge in range(1, 13):
    print(laenge, round(index_nach_spalten(brief, laenge), 1))
# endregion


# region brechen
def vigenere_brechen(geheimtext, laenge):
    """Bricht jede Spalte für sich, als wäre sie ein Cäsar-Zettel."""
    schluesselwort = ""
    for nummer in range(laenge):
        spalte = geheimtext[nummer::laenge]
        schluesselwort += ALPHABET[caesar_brechen(spalte)]
    return schluesselwort


wort = vigenere_brechen(brief, 5)
print(wort)
print(vigenere(brief, wort, -1))
# endregion


# region knacken
def laenge_raten(geheimtext, hoechstens=12):
    """Die kürzeste Länge, bei der die Spalten deutsch aussehen."""
    for laenge in range(1, hoechstens + 1):
        if index_nach_spalten(geheimtext, laenge) > 6:
            return laenge
    return hoechstens


def vigenere_knacken(geheimtext):
    """Der ganze Angriff: erst die Länge, dann das Wort."""
    return vigenere_brechen(geheimtext, laenge_raten(geheimtext))


print(vigenere_knacken(brief))
# endregion


# region messen
import random

# Deutscher Text ohne Lücken und Satzzeichen, wie in Etappe 2.
with open("prosa.txt") as datei:
    PROSA = datei.read().replace("\n", "")


def trefferquote(textlaenge, wortlaenge, versuche=200):
    """Wie oft (in Prozent) findet der Angriff ein zufälliges
    Schlüsselwort mit `wortlaenge` Buchstaben?"""
    treffer = 0
    for _ in range(versuche):
        start = random.randrange(len(PROSA) - textlaenge)
        wort = ""
        for _ in range(wortlaenge):
            wort += random.choice(ALPHABET)
        geheim = vigenere(PROSA[start:start + textlaenge], wort)
        if vigenere_knacken(geheim) == wort:
            treffer += 1
    return 100 * treffer / versuche


for textlaenge in (100, 200, 300, 500):
    for wortlaenge in (3, 5, 7, 9):
        print(textlaenge, wortlaenge,
              trefferquote(textlaenge, wortlaenge))
# endregion
