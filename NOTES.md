# NOTES — Arbeitsstand

## 2026-12-14 — Projekt angelegt

**Was da ist:** Gerüst als Schwesterverzeichnis von `~/git/redundancy-book`.
Übernommen: Schriften, Präambel, Farben, Aufgaben-Umgebungen, Snippet-Extraktor,
latexmk-Konfiguration, Container-Build, Lizenzen, Schreibstil-Leitfaden,
Layout-Briefing. Neu: Aufgabentyp „Angriff" (Ziegelrot, Symbol ⚔), Rumpf baut
auch ohne Etappen, Auszug-Rumpf für einen Bereich von Etappen (ein Besuchstag).
`make` gebaut und geprüft: `pdf/buch.pdf`, 4 Seiten.

**Inhaltlich abgestimmt:** siehe `doku/inhaltsplan.md` und `doku/zielpublikum.md`.
Noch kein Kapiteltext — Christoph: „Noch nichts schreiben", „ganz langsam beginnen".

**Vorgehen:** erst Besuchstag 1 und 2 ausarbeiten, an Greta testen, dann weiter.

### Annahmen (nicht bestätigt)

- Lizenzen wie beim Schwesterbuch (CC BY-SA 4.0 / MIT / OFL).
- Greta ist inzwischen in der 11. Klasse.
- Dateinamen `etappeN.tex`, ein Kapitel pro Etappe; wie Besuchstage im Buch
  sichtbar werden (z. B. als Teil), ist noch nicht entschieden.

### Offene Punkte

- **Untertitel** des Buchs (Titelseite hat derzeit keinen).
- Dosierung der Wunderland-Rahmengeschichte (Vorschlag in `doku/inhaltsplan.md`).
- **Termin** von Gretas erstem Besuchstag.
- **Mode-5-Zähler** für Besuchstag 5 (Betriebsarten) finden (reines AES-CBC).
- Kompletter AES-128-Block von Hand: Werkstattbogen mit Zwischenständen jeder Runde.
- Mängelliste des Schwesterbuchs (`redundancy-book/doku/MAENGEL.md`) betrifft
  das gemeinsame Layout — offene Layout-Punkte dort gelten hier mit.

## 2026-12-14 — Titel

**Alice und Bob im Chiffrenland.** Verworfen: alle „Geheimnis"-Titel in
Anlehnung ans Schwesterbuch, „Alice, Bob und Greta" (gut, aber überholt),
„Alice und Bob im Wunderland der Chiffren" (trifft es, zu sperrig). Das Repo
bleibt `crypto-book`; der Master heißt jetzt `latex/alice-und-bob-im-chiffrenland.tex`.

## 2026-12-14 — Erster Entwurf: Vorwort und Etappe 1

**Geschrieben:** `latex/vorwort.tex` (Kaninchenbau-Parallele, Alice und Bob,
Aufbau, vier Aufgabentypen) und Etappe 1 „Der Sturz in den Kaninchenbau"
(Besuchstag 1, Vormittag) mit Lösungen, Glossar-Einträgen und Werkstattbögen
(Brief mit Schreibzeilen, Strichliste, leeres Diagramm, Schlüsseltabelle,
Chiffrierscheibe). Buch hat damit 28 Seiten.

**Inhalt Etappe 1:** Klartext/Geheimtext/Schlüssel → Cäsar als Teegesellschaft
→ Python → Angriff 1 (Durchprobieren) → Kerckhoffs, Schlüsselraum, 26! →
Angriff 2 (Brief von Alice und Bob per Häufigkeitsanalyse) → Zählen in Python.

**Der Brief:** 581 Buchstaben, Wortlücken erhalten, mittlere Abweichung vom
deutschen Durchschnitt 0,43 Prozentpunkte, Rangfolge E N I S T A R D
(Deutsch: E N I S R A T D). In den Zeilen 1–10 (208 Buchstaben), die Greta
von Hand zählt, stehen E und N klar vorn; Platz 3 ist das S, nicht das I —
das ist gewollt und wird in Aufgabe und Lösung thematisiert.

**Noch nicht gemacht:**

- Etappe 2 (dem Computer „Deutsch" beibringen: Kennzahl für Sprachähnlichkeit,
  automatischer Cäsar-Brecher) und Etappe 3 (Vigenère, Carrolls Alphabet
  Cipher, Kasiski/Koinzidenzindex, Rätsel zum Mitnehmen).
- Schnellspur-Text ohne Wortlücken.
- Auszug-PDF pro Besuchstag und Werkstattbögen als eigene PDFs zum Drucken
  (Chiffrierscheibe aus dem gebundenen Buch auszuschneiden ist unpraktisch).
- Kein Mensch hat den Brief bisher von Hand gebrochen; die 50 Minuten sind
  geschätzt.
- Besuchstage sind im Buch bisher nur als Zeile unter der Kapitelüberschrift
  sichtbar.

## 2026-12-14 — Bastelbogen abgesichert, Enigma eingeplant

- Neue Umgebung `bastelbogen` (`latex/befehle.tex`): Vorderseite erzwungen,
  Rückseite gekennzeichnet, harte Prüfung über den Shipout-Zähler, `make`
  scheitert bei Verstoß. Gegenprobe gemacht (überlanger Bogen → rc 2).
  Chiffrierscheibe liegt jetzt auf den PDF-Seiten 21/22. Entscheidung:
  Bastelinhalt immer auf die Vorderseite; die Variante „Inhalt links,
  Vorderseite markiert" würde zwei Seiten statt einer verschenken.
- Enigma ist Besuchstag 2 (von Christoph bestätigt); alle späteren Tage sind im
  Inhaltsplan um eins verschoben, das Buch hat damit elf Besuchstage.

## 2026-12-14 — Fotos eingebunden, Werkstattbögen verdichtet

- Fünf Fotos übernommen (JPEG, je 0,2–0,9 MB), siehe `doku/bildquellen.md`.
  Neue Befehle `\textbild` (Textumlauf, ragt 1,8 cm in den Außenrand) und
  `\breitbild`; Bildnachweis entsteht automatisch. In Etappe 1 steht die
  Chiffrierscheibe von J. H. Steward neben einem neuen Absatz zu Sueton und
  Alberti. Die vier Enigma/Bombe-Fotos warten auf Besuchstag 2.
- Werkstattbögen zu Etappe 1: von vier Seiten auf zwei (Vorder- und Rückseite
  eines Blatts): Brief mit 34 Zeichen pro Zeile in 22 Zeilen, danach
  Schlüsseltabelle, Strichliste und Diagramm. Der Bastelbogen folgt ohne
  Füllseite. Buch: 28 Seiten, PDF rund 0,4 MB.
- Die Handzählung (Zeilen 1–10) umfasst jetzt 279 Buchstaben. Tabelle und
  Zahlen in der Lösung kommen aus dem Generator, der auch prüft, dass E, N, S
  die Spitze bilden.
- **Nicht geprüft:** ob die Schreibzeilen (rund 5 mm Höhe, 4,1 mm Breite pro
  Buchstabe) für Gretas Handschrift reichen — am Ausdruck ansehen.
- Lizenzangaben der Fotos stammen aus der Commons-API, die Dateiseiten hat
  niemand gelesen.
- Schlüsseltabelle nach Christophs Rückmeldung („zu wenig Platz") in zwei
  Reihen zu 13 Buchstaben umgebaut, Felder 9,4 mm × 9,5 mm. Die Rückseite des
  Bogens kommt dafür ohne `center`-Umgebungen und ohne Absatzabstand aus;
  unten bleiben rund 3 cm Luft. Maßstab für künftige Bögen: Felder zum
  Hineinschreiben mindestens etwa 9 mm.

## 2026-12-14 — Impressum

Rückseite des Titelblatts: Titel, © 2026, CC BY-SA 4.0 (Text), MIT (Code),
Verweis auf den Bildnachweis, Schriften, Hinweis auf KI-unterstützte
Entstehung, Repo-Adresse, Branch + Commit + Baudatum.

**Bestätigt 2026-12-14:** Das Buch liegt öffentlich unter
`https://github.com/cgommel/crypto-book` (bewusst GitHub statt Gitea, wie das
Schwesterbuch); `develop` und `master` sind gepusht, samt `doku/` und
`NOTES.md`, so von Christoph entschieden.

Der KI-Hinweis nennt bewusst kein Produkt („KI-Sprachmodell").

## 2026-12-14 — Diagramm auf dem Werkstattbogen zu niedrig

In den Zeilen 1 bis 10 des Briefs steht das R 48-mal, das leere Diagramm
reichte nur bis 46. Die Höhe kommt jetzt als `\briefdiagrammhoehe` aus
`etappe1_material.py` (nächste Fünferlinie über dem Spitzenwert, derzeit 50).

## 2026-12-14 — Neue Buchgestaltung und Werkstattbögen als eigene Blätter

Branch `feature/gestaltung`. Christoph wollte eine schickere Optik für das
ganze Buch und überzeugendere Arbeitsblätter.

### Buch (`latex/gestaltung.tex`)

Eine Schicht über Präambel und Aufgaben-Umgebungen:

- Hausfarbe `cTinte` (dunkles Tintenblau) für Überschriften, Fußlinie und
  Randstriche; `cMerk` (warmes Gelb) für Merksatz- und Tipp-Rahmen.
- Lesetext bleibt Source Serif Regular. Kapitel- und Abschnittsüberschriften
  in Source Serif, farbig. Serifenlos sind Kästen, Etiketten, Aufgabentitel
  und Bögen, und zwar in **Light und Semibold** (Schnitte ins Repo geholt,
  `latex/fonts/README.md`). Durchgehend serifenloser Lesetext war ausprobiert
  und verworfen; die Zeile steht auskommentiert am Ende der Datei.
- Kapitelkopf: kurzer Balken, Etikett („Etappe 1“, am Gedankenstrich aus dem
  Titel geschnitten), Titel, darunter das Band der vier Aufgabenfarben.
- Fußzeile über Text- und Randspalte statt Kopfzeile: feine Linie in der
  Hausfarbe, darunter Kapiteltitel und Seitenzahl. Ein gefüllter dunkler
  Balken war ausprobiert und Christoph zu schwer.
- Zeitangaben als kleines Schild (`\dauer{10}`).
- Kästen nur umrandet, nie gefüllt, mit eckigen Ecken (Christoph: wenig bis
  gar nicht abrunden).
- Bausteine: `auftakt`, `randblock`, `lernziele` (Liste zum Abhaken, auch für
  „Was du heute gelernt hast“), `\material`, `merksatz`, `tipp`, `\loesungzu`.
- Titelseite als Linienzeichnung: zwei Alphabetringe, um drei verdreht, der
  Titel darunter Cäsar-verschlüsselt (`scripts/titel_material.py`, Schlüssel 3).
- Aufgabentitel in der abgedunkelten Farbe der Aufgabenart; die Randspalte
  mit Symbol ist unverändert (die Ausrichtung dort war mühsam erarbeitet).

Bewusst nicht angefasst: Satzspiegel des Buchs, Code-Blöcke (grauer Grund
bleibt), Glossar. `doku/LAYOUT_BRIEFING.md` beschreibt weiter die Randspalte
und die vier Aufgabenfarben; Kopfzeile und Überschriften dort sind überholt.

### Bögen (`latex/werkstatt.tex`)

- Umgebung `werkstattbogen`: eigener Satzspiegel (18 mm Rand), Kopf und
  Farblinie im Shipout-Hook, Seitenlage und Seitenzahl hart geprüft
  („Werkstattbogen-Fehler“ lässt `make` scheitern).
- **Doppelseite ist Pflicht** (Christoph): Brief und Strichliste müssen
  aufgeschlagen nebeneinander liegen, sonst wird das Zählen zur Qual.
  Voreinstellung deshalb `beginn=links`, `seiten=2`. Ein erster Entwurf mit
  Vorder- und Rückseite eines Blatts war genau falsch. Regel steht in `CLAUDE.md`.
- Seitenfolge im Anhang von Etappe 1: Übersichtsseite mit Kapitelkopf →
  Doppelseite Brief | Schlüsseltabelle, Strichliste, Diagramm → Notizblatt
  mit Rechenkästchen (Rückseite der Strichliste, statt Leerseite) →
  Bastelbogen auf eigenem Blatt. Buch bleibt bei 28 Seiten.
- Brief mit 4,9 statt 4,1 mm breiten Zellen, ganz auf einer Seite;
  Zählbereich (Zeilen 1 bis 10) am Rand markiert (`\chiffmarkbis`).
- Auf der rechten Seite: Tipp neben der Schlüsseltabelle, Abhakliste der
  Schritte (a) bis (f), Vergleichsprofil „Deutsch im Durchschnitt“. Die
  Häufigkeitsliste hat eine Quelle (`\deutschsortiert` aus
  `etappe1_material.py`), Kapitel und Bogen nutzen sie.
- `bastelbogen` steht jetzt in derselben Datei und nutzt denselben Rahmen
  (Fußzeile „Vorderseite“/„Rückseite“). Scheiben 12 % größer.
- Fuß der Bögen wie im Buch: feine Linie in der Farbe des Bogens, Text
  darunter abgedunkelt (Pastelltöne allein sind als Schrift zu blass).

### Hineingetreten

- `minipage[t]` richtet sich an der Grundlinie des ersten Kastens aus; für
  Spalten nebeneinander `\vspace{0pt}` voranstellen (steckt in `werkspalte`).
- Kleber am Ende einer `minipage` wird entfernt: `\leaders…\vfill` braucht
  ein `\null` dahinter.
- `\hrule` in einer leeren `\vbox` hat Breite null; Breite ausdrücklich angeben.
- microtype kann unter XeTeX nicht sperren; Etiketten sperren über fontspec
  (`LetterSpace`).
- scrlayer-scrpage macht `\newgeometry` nicht mit; Kopf und Fuß der Bögen
  deshalb mit festen Papierkoordinaten.
- Die Commit-SHA für Source Sans in `latex/fonts/README.md` taugt nicht als
  Download-Adresse; Tag `3.052R` verwenden.

### Offen

- Ausdruck steht aus: reicht die Strichspalte für 48 Striche beim R, trägt der
  Light-Schnitt in kleinen Graden im Laserdruck, passt die größere innere
  Scheibe sauber unter die äußere.
- Die Übersichtsseite der Werkstattbögen ist nur zu einem Drittel gefüllt.
- Eigenes PDF nur mit den Bögen zum Drucken (Make-Target) fehlt noch.
- Auszug-Rumpf lädt die neue Gestaltung, ist damit aber noch nicht gebaut worden.

## 2026-12-14 — Einführungskapitel „Bevor es losgeht“

Branch `feature/einfuehrung` (auf `feature/gestaltung`). Christoph fehlte eine
Einführung: Wer sind Alice und Bob, was hat es mit dem Kaninchenbau auf sich.

- Neues unnummeriertes Kapitel `latex/einfuehrung.tex` vor Etappe 1, vier
  Seiten: der Sturz, Tür und goldener Schlüssel (als Bild für das
  Schlüsselproblem), Alice und Bob seit dem RSA-Aufsatz von 1978, Steckbriefe
  der Besetzung, „Wozu das alles“.
- Baustein `steckbrief` (mit `\steckbild` für ein Bild rechts) in
  `latex/gestaltung.tex`.
- Vier Tenniel-Zeichnungen von Wikimedia Commons, siehe `doku/bildquellen.md`.
- Vorwort gekürzt: „Der Kaninchenbau“ und „Alice und Bob“ sind in die
  Einführung gewandert, vorn steht nur noch ein Verweis.
- Etappe 1 beginnt jetzt auf Seite 5, das Buch hat 32 Seiten.

Annahmen: Greta kennt „Alice im Wunderland“ nicht aus eigener Lektüre; die
Besetzung Kaninchen/Grinsekatze/Herzkönigin gilt damit als festgelegt.

Hineingetreten: `wrapfigure` direkt nach einer Überschrift hebt deren
Umbruchschutz auf (deshalb `\clearpage` vor „Die Tür und der Schlüssel“), und
ein Kasten kurz nach dem Bild wird eingerückt, wenn man den Umfluss nicht mit
`\WFclear` beendet.

Offen: Seite 4 der Einführung trägt nur ein paar Zeilen.

## 2026-12-14 — Etappe 2 „Wer bist du?“ (erster Entwurf)

Branch `feature/etappe2`. Besuchstag 1, Mittag: dem Computer „Deutsch“
beibringen. Geschrieben sind Kapitel, Lösungen, Werkstattbogen (Doppelseite
plus Notizblatt), drei Glossar-Einträge; `\maxetappe` steht auf 2, das Buch
hat 50 Seiten.

**Ablauf:** Wiedereinstieg (das Auge hat in Etappe 1 die richtige Zeile
erkannt) → „Such das E“ in Python, scheitert ausgerechnet am Zettel aus
Etappe 1 (E und R stehen dort 4:4, bei Gleichstand gewinnt der alphabetisch
erste Geheimbuchstabe) → Deutschpunkte von Hand an drei Verdächtigen →
`deutschpunkte` und `caesar_brechen` → Angriff auf den eigenen Brecher: sechs
Zettel (drei knackt er nicht), Trefferquote messen, Brecher hereinlegen →
Schnellspur: warum Deutschpunkte und quadratischer Abstand dasselbe wählen.

**Quelle aller Texte und Zahlen:** `latex/scripts/etappe2_material.py`
(schreibt `latex/abbildungen/etappe2/werte.tex` und `treffer.tex`). Das Skript
lädt Gretas Code aus `latex/code/etappe2/brecher.py` (alles vor der Region
`messen`), damit Buch und Code nicht auseinanderlaufen.

### Die Kennzahl: Deutschpunkte

Jeder Buchstabe bringt so viele Punkte, wie er im Deutschen Prozent hat;
Summe geteilt durch die Länge. Deutsch landet bei 7,6, Buchstabensalat bei 3,8
(der Brief aus Etappe 1: 7,6). Gewählt, weil man sie mit Bleistift und einer
gerundeten Tabelle ausrechnen kann.

Trefferquoten (3000 Zufallsausschnitte je Länge aus `prosa.txt`, das ist der
Text des Einführungskapitels, 5912 Buchstaben): „Such das E“ / Deutschpunkte
bei 5 Buchstaben 23 / 51 %, bei 10: 38 / 76 %, bei 20: 56 / 96 %, bei 30:
64 / 99 %, bei 100: 95 / 100 %.

Die Deutschpunkte wählen immer denselben Schlüssel wie der quadratische
Abstand zur deutschen Verteilung (im Skript geprüft; Begründung in
Bleistift-Übung 2). Chi-Quadrat verworfen: bei 10 Buchstaben etwas besser,
ab 20 etwas schlechter, von Hand unangenehm.

### Hineingetreten

- `latexmk` merkt nicht, wenn sich nur eine Python-Datei unter `latex/code/`
  ändert: Die Schnipsel entstehen erst während des Laufs. Nach Code-Änderungen
  die Kapiteldatei anfassen (`touch`) oder `make clean`.
- Docstring-Zeilen im Code höchstens etwa 60 Zeichen, sonst bricht minted sie
  im Kasten um.

### Offen

- Niemand hat die Etappe bisher durchgearbeitet; die Zeiten (120 Minuten)
  sind geschätzt.
- Figur der Etappe ist die Raupe („Wer bist du?“), nur im Titel und im
  Auftakt. Im Inhaltsplan ist sie für Teil II vorgesehen; das verträgt sich,
  sollte aber beim Schreiben von Teil II wieder aufgegriffen werden.
- Das Einführungskapitel ist zugleich Messkorpus: Wer es stark umschreibt,
  muss `prosa.txt` nicht nachziehen, die Zahlen bleiben dann aber an den
  alten Text gebunden.
- Etappe 3 (Vigenère, Carrolls Chiffre, Rätsel zum Mitnehmen) fehlt.

## 2026-12-16 — Einzel-PDFs für Gretas ersten Besuchstag

`make auszuege` baut `pdf/chiffrenland-einfuehrung.pdf`,
`chiffrenland-etappe1.pdf` und `chiffrenland-etappe2.pdf` (Master
`latex/chiffrenland-*.tex` über `auszug-rumpf.tex`; `make alles` nimmt sie mit,
damit liegen sie auch in den CI-Artefakten). Jede Etappe enthält Kapitel,
Werkstattbögen und Lösungen.

Die Bogenprüfung läuft je PDF: Doppelseiten beginnen auf einer geraden
PDF-Seite, der Bastelbogen auf einer ungeraden mit freier Rückseite. Das
stimmt nur, wenn ab Seite 1 doppelseitig gedruckt wird (lange Kante).

Die Lösungen stecken im selben PDF wie die Etappe. Wer sie Greta nicht
mitgeben will, druckt nur bis zur Seite vor „Lösungen“.

## 2026-12-16 — Etappe 3 durchgerechnet (noch kein Kapiteltext)

Branch `feature/etappe3`. Besuchstag 1, Nachmittag: Vigenère bauen und
brechen. Vorversuch mit Entwurf des Briefs: `latex/scripts/entwurf/etappe3_vorversuch.py`
(wird zum Materialskript, sobald die Gliederung steht).

### Zahlen

- **Koinzidenzindex:** Deutsch 7,6 %, Zufall 3,8 %. Das sind dieselben beiden
  Zahlen wie die Messlatte der Deutschpunkte aus Etappe 2 (beides ist die
  Summe der quadrierten Anteile) — Greta kennt sie schon.
- **Briefentwurf:** 438 Buchstaben, Schlüsselwort RAUPE. Häufigster
  Geheimbuchstabe 7,1 % (statt 17 % für das E). Koinzidenzindex 4,4 %;
  nach Spalten zerlegt bei Länge 5 und 10 jeweils 7,2 %, sonst 4,2 bis 4,5 %.
- **Kasiski:** zwölf wiederholte Vierergruppen, Abstände 25, 40, 80, 200, 245,
  265, 390 — alle durch 5 teilbar. Bei Dreiergruppen 33 von 40 Abständen.
- **Spaltenbruch:** `caesar_brechen` aus Etappe 2 liefert je Spalte R, A, U, P, E.
- **Wie viel Text braucht der Angriff** (ganzer Schlüssel richtig, Länge per
  Koinzidenzindex, 400 Versuche): bei 100 Buchstaben 77 % (Schlüssellänge 3),
  51 % (5), 16 % (7), 5 % (9); bei 200: 94 / 96 / 69 / 51 %; bei 300:
  95 / 99 / 94 / 77 %; bei 500: 95 / 100 / 100 / 98 %.
- **Carroll:** Schlüsselwort VIGILANCE, Klartext MEET ME ON TUESDAY EVENING AT
  SEVEN ergibt nachgerechnet HMKBXEBPXPMYLLYRXIIQTOLTFGZZV. Am 2026-12-16 an
  der Quelle geprüft (Wikisource, „The Alphabet-Cipher (1868)“): Jahr,
  Schlüsselwort, Klartext und Geheimtext stimmen. Carroll schreibt, ohne
  Schlüsselwort sei das Entziffern „impossible“; das Wort „unbreakable“
  steht nicht im Text.

## 2026-12-16 — Etappe 3 geschrieben („Ein Grinsen ohne Katze“)

Christoph: „wir probieren das mal aus, wenn es an einem Tag nicht fertig wird,
kein Problem“. Damit ist Besuchstag 1 im Entwurf vollständig. Branch
`feature/etappe3`, nicht gemergt, nicht gepusht.

**Aufbau:** Brief ohne Wortlücken (438 Buchstaben, Schlüsselwort RAUPE) →
Brecher aus Etappe 2 scheitert → Vigenère von Hand (Quadrat oder Scheibe,
Carrolls Beispiel) → `vigenere` in Python → Angriff 1: Kasiski von Hand an
acht markierten Gruppen, danach alle Dreiergruppen in Python → Bleistift 2 und
Python 3: Koinzidenzindex → Angriff 2: jede Spalte ein Cäsar, dazu die
Abkürzung über den bekannten Briefanfang → Angriff 3 (Schnellspur):
Trefferquoten messen → Rätsel zum Mitnehmen (TEEZEIT) → Forschungsauftrag
Enigma.

**Entscheidungen**

- Wiederholungen sind vormarkiert (sieben echte, eine zufällige Dreiergruppe
  als Ausreißer); das Suchen übernimmt danach Python. Gretas Aufgabe ist das
  Schließen, nicht das Suchen.
- Der Brief steht in Zeilen zu 35 Buchstaben: Vielfaches von 5 und 7, also
  stehen bei beiden Briefen gleich verschlüsselte Buchstaben untereinander.
  Platz eines Buchstabens = Zahl links + Zahl über der Spalte.
- Der Koinzidenzindex ist Pflicht, die Trefferquoten sind Schnellspur.
- Bekannter Klartext (LIEBE → RAUPE) ist als Brücke zur Enigma eingebaut.
- Der Forschungsauftrag heißt „Bis zum nächsten Besuchstag“, nicht „über die
  Weihnachtsferien“, damit das Blatt nicht an ein Datum gebunden ist. Er hat
  bewusst keine Lösungen; Frage 7 lässt Greta an einem Simulator einen
  Testwert erzeugen, den ihre Python-Enigma später treffen muss.
- `\werkresthoehe` setzt jetzt `\nointerlineskip` (sonst rutschte eine Spalte
  nach einem TikZ-Bild oder einer Textzeile auf die nächste Seite).

**Bogenfolge im Anhang:** Übersicht · Doppelseite Brief/Protokoll ·
Doppelseite Quadrat/Rätsel · Messbogen (links) · Enigma-Blatt (Vorder- und
Rückseite). Kein Füllblatt. Einzel-PDF `pdf/chiffrenland-etappe3.pdf`, 28
Seiten.

**Geprüft:** `etappe3_material.py` endet mit 70 „ok“; `make alles` baut alle
fünf PDFs ohne LaTeX-Fehler, Bogenprüfung für Buch und Einzel-PDF bestanden;
Seiten am Bildschirm angesehen.

**Nicht geprüft**

- Kein Ausdruck. Schreibzeilen im Brief sind 4,7 mm breit (Etappe 1: 4,9 mm).
- Zeiten (zusammen rund 125 Minuten) sind geschätzt; die Etappe ist voll.
- Historische Angaben aus dem Gedächtnis, nicht an einer Quelle geprüft:
  Bellaso 1553, Vigenère 1586, Kasiski 1863 (preußischer Major), Friedman
  Anfang der 1920er-Jahre. Carroll 1868 ist an Wikisource geprüft (siehe oben).
- Die Enigma-Einstellung in Frage 7 (Walzen I-II-III, Umkehrwalze B, Ringe A,
  Stellung AAA, keine Stecker) ist eine übliche Testeinstellung; an einem
  Simulator ausprobiert hat sie hier niemand.
- Die Aussage in Lösung 3 (d), eine Schwelle von 6,5 koste bei kurzen Texten
  Treffer, stützt sich auf einen einzelnen Lauf mit 300 Versuchen; im Buch
  steht sie deshalb nur als Aufforderung zum Ausprobieren.

**Offen:** Tenniels Raupe als Bild (verriete das Schlüsselwort, höchstens in
der Lösung). `develop` ist 4 Commits vor `origin/develop`.

## 2026-12-16 — Download-Seite für Gretas Dateien

- Ordner `dateien/` wird von `master` als GitHub Pages veröffentlicht
  (`.github/workflows/pages.yml`): <https://cgommel.github.io/crypto-book/>.
  Handgeschriebenes HTML ohne fremde Ressourcen, Buchfarben.
- Zwei Seiten, bewusst getrennt (Christoph): `index.html` = Material für die
  Arbeit (Textdateien je Etappe), `loesungen.html` = Lösungen zur Verifikation
  (`loesungen/loesung_*.py`). Die Materialseite nennt keine Lösungsdatei.
- Einzige Quelle bleibt `latex/code/etappeN/`; `make dateien` kopiert,
  `make test-code` prüft Gleichstand und Verlinkung
  (`latex/scripts/dateien_abgleich.py`). Neue Etappe: Datei dort in `MATERIAL`
  bzw. `LOESUNGEN` eintragen und auf der Seite verlinken.
- Im Buch: `\datei{name.txt}` setzt hinter jeden Dateinamen ein gezeichnetes
  Download-Zeichen (TikZ, weil die Symbolschrift keines hat); die
  Materialzeile jeder Etappe erklärt es und nennt die Adresse.
- Verworfen: gedruckter Linkzettel (Christoph: die eine Adresse genügt) und
  Links auf `raw.githubusercontent.com` (nicht abtippbar).
- Offen: Seite geht erst live, wenn der Stand auf `master` liegt und Pages im
  Repo auf „GitHub Actions“ gestellt ist. HTML bisher nur lokal angesehen.

## 2026-12-16 — Release bei jedem Merge nach master

Christoph will bei jedem Merge nach `master` eine GitHub-Release mit dem
Gesamt-PDF und den Einzelheften. `release.yml` läuft dafür jetzt auch bei
Push auf `master` und bildet den Tag selbst (`vJJJJ.MM.TT-hash`, der Hash
hält mehrere Merges am selben Tag auseinander). Tags von Hand gehen weiter.
In Kauf genommen: Auf `master` bauen `build` und `release` jeweils einmal.
