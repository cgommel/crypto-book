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
- **Remote:** Repo `crypto-book` in Gitea (`gitea.gommel.net`, Account `cgommel`)
  muss Christoph anlegen; danach `origin` setzen und pushen.
- **CI** aus dem Schwesterprojekt übernehmen, sobald das Remote steht
  (dort GitHub Actions; für Gitea prüfen).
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

**Annahme, bitte prüfen:** Als Adresse steht
`https://github.com/cgommel/crypto-book` im Impressum (Christoph sprach von
einem GitHub-Link; das Schwesterbuch liegt unter `cgommel/…`). Dieses Repo
gibt es noch nicht, und laut globaler Regel ist sonst Gitea der Ort für
private Projekte. Sobald klar ist, wo das Buch öffentlich liegt: `\buchrepo`
in `latex/impressum.tex` anpassen und `origin` setzen.

Der KI-Hinweis nennt bewusst kein Produkt („KI-Sprachmodell").
