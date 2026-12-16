"""Vorversuch Etappe 3: Vigenère bauen und brechen."""
import contextlib, io, random, re, sys
from collections import Counter, defaultdict
from functools import reduce
from math import gcd
src = open("latex/code/etappe2/brecher.py").read().split("# region messen")[0]
ns = {}
with contextlib.redirect_stdout(io.StringIO()): exec(src, ns)
A, D, caesar, punkte, cbrechen = ns["ALPHABET"], ns["DEUTSCH"], ns["caesar"], ns["deutschpunkte"], ns["caesar_brechen"]
PROSA = "".join(open("latex/code/etappe2/prosa.txt").read().split())

def vig(t, key, richtung=1):
    out, i = "", 0
    for z in t:
        if z in A:
            out += A[(A.index(z) + richtung * A.index(key[i % len(key)])) % 26]; i += 1
        else: out += z
    return out
def ic(t):
    n = len(t); c = Counter(t); return 100 * sum(v * (v - 1) for v in c.values()) / (n * (n - 1))
def ic_spalten(t, L): return sum(ic(t[i::L]) for i in range(L)) / L
def laenge_raten(t, maxL=12, schwelle=6.0):
    for L in range(1, maxL + 1):
        if ic_spalten(t, L) > schwelle: return L
    return max(range(1, maxL + 1), key=lambda L: ic_spalten(t, L))
def brechen(t):
    L = laenge_raten(t); return "".join(A[cbrechen(t[i::L])] for i in range(L))
def kasiski(t, n=3):
    orte = defaultdict(list)
    for i in range(len(t) - n + 1): orte[t[i:i+n]].append(i)
    return {k: v for k, v in orte.items() if len(v) > 1}

# Carroll 1868: Schlüsselwort VIGILANCE
m = "MEETMEONTUESDAYEVENINGATSEVEN"; c = vig(m, "VIGILANCE")
print("Carroll:", c, c == "HMKBXEBPXPMYLLYRXIIQTOLTFGZZV")

print("IC Deutsch (Erwartung):", round(sum(p*p for p in D.values())/100, 2), " Zufall:", round(100/26, 2), " Prosa gemessen:", round(ic(PROSA), 2))

KLAR = ("LIEBE GRETA DU HAST UNS SCHON WIEDER ERWISCHT UND DIESMAL SOGAR MIT EINEM PROGRAMM "
        "WIR HABEN UNS DESHALB ETWAS NEUES AUSGEDACHT DIE SCHEIBE BLEIBT NICHT MEHR STEHEN "
        "NACH JEDEM BUCHSTABEN DREHEN WIR SIE WEITER UND WIE WEIT DAS SAGT UNS EIN GEHEIMES WORT "
        "DAS E SIEHT JETZT JEDES MAL ANDERS AUS UND DEINE STRICHLISTE WIRD FLACH WIE DER TISCH DES HUTMACHERS "
        "DIE GRINSEKATZE HAT ES SCHON VERSUCHT UND IST DARUEBER VERSCHWUNDEN "
        "NUR IHR GRINSEN HAENGT NOCH UEBER DEM WEG WIR SIND GESPANNT WIE LANGE DU BRAUCHST "
        "DEINE ALICE UND DEIN BOB")
kl = KLAR.replace(" ", "")
print("Klartext:", len(kl), "Buchstaben, IC", round(ic(kl), 2), "Punkte", round(punkte(kl), 2))
for key in ("RAUPE", "PILZ", "TEEZEIT", "KANINCHEN"):
    g = vig(kl, key)
    print(f"\nSchlüssel {key} (L={len(key)}): IC gesamt {ic(g):.2f}")
    print("  IC nach Spalten:", " ".join(f"{L}:{ic_spalten(g, L):.1f}" for L in range(1, 11)))
    rep = kasiski(g, 3)
    abst = Counter()
    for k, v in rep.items():
        for a, b in zip(v, v[1:]): abst[b - a] += 1
    echt = sum(n for d, n in abst.items() if d % len(key) == 0); alle = sum(abst.values())
    print(f"  Kasiski: {len(rep)} wiederholte Dreier, {alle} Abstände, davon {echt} Vielfache von {len(key)}")
    lang = {k: v for k, v in kasiski(g, 4).items()}
    print("  wiederholte Vierer:", {k: [b - a for a, b in zip(v, v[1:])] for k, v in lang.items()})
    print("  gebrochen:", brechen(g), "| Spalten einzeln:", "".join(A[cbrechen(g[i::len(key)])] for i in range(len(key))))
    print("  häufigste Geheimbuchstaben:", Counter(g).most_common(5), "max Anteil %.1f" % (100*Counter(g).most_common(1)[0][1]/len(g)))

# Trefferquote des automatischen Brechers
rng = random.Random(1865)
print("\nTrefferquote ganzer Schlüssel (Länge per IC, Spalten per Deutschpunkte), 400 Versuche")
print("  n    " + "  ".join(f"L={L}" for L in (3, 5, 7, 9)))
for n in (50, 100, 150, 200, 300, 500):
    zeile = []
    for L in (3, 5, 7, 9):
        t = 0
        for _ in range(400):
            s = rng.randrange(len(PROSA) - n); key = "".join(rng.choice(A) for _ in range(L))
            g = vig(PROSA[s:s+n], key)
            # Schlüssel mit Periode (z.B. ABAB) ausnehmen wäre feiner; hier zählt exakter Treffer
            t += brechen(g) == key
        zeile.append(f"{t/4:5.1f}")
    print(f"  {n:<4} " + " ".join(zeile))
# Nur Spaltenbruch bei bekannter Länge
print("bei bekannter Länge:")
for n in (50, 100, 150, 200, 300):
    zeile = []
    for L in (3, 5, 7, 9):
        t = 0
        for _ in range(400):
            s = rng.randrange(len(PROSA) - n); key = "".join(rng.choice(A) for _ in range(L))
            g = vig(PROSA[s:s+n], key)
            t += "".join(A[cbrechen(g[i::L])] for i in range(L)) == key
        zeile.append(f"{t/4:5.1f}")
    print(f"  {n:<4} " + " ".join(zeile))
