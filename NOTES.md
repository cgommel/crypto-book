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
- **Mode-5-Zähler** für Besuchstag 4 finden (reines AES-CBC).
- Kompletter AES-128-Block von Hand: Werkstattbogen mit Zwischenständen jeder Runde.
- Mängelliste des Schwesterbuchs (`redundancy-book/doku/MAENGEL.md`) betrifft
  das gemeinsame Layout — offene Layout-Punkte dort gelten hier mit.

## 2026-12-14 — Titel

**Alice und Bob im Chiffrenland.** Verworfen: alle „Geheimnis"-Titel in
Anlehnung ans Schwesterbuch, „Alice, Bob und Greta" (gut, aber überholt),
„Alice und Bob im Wunderland der Chiffren" (trifft es, zu sperrig). Das Repo
bleibt `crypto-book`; der Master heißt jetzt `latex/alice-und-bob-im-chiffrenland.tex`.
