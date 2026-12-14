# crypto-book — „Alice und Bob im Chiffrenland"

Kryptographie-Buch für Greta, Schwesterprojekt von `~/git/redundancy-book`
(„Das Geheimnis der Redundanz"). Langzeitprojekt, privat (nicht UT).

## Zuerst lesen

1. `NOTES.md` — Arbeitsstand, Annahmen, offene Punkte.
2. `doku/inhaltsplan.md` — roter Faden, Festlegungen, Wunderland-Figuren.
3. `doku/zielpublikum.md` und `doku/schreibstil.md` — für wen und in welchem Ton.
4. `doku/feedback-greta.md` — vor jedem neuen Besuchstag.

## Arbeitsweise

- **Iterativ:** zwei bis drei Besuchstage schreiben, an Greta testen, Erfahrungen
  einarbeiten. Nicht das ganze Buch auf einmal.
- Einheit ist der **Besuchstag** (ganzer Tag, alle zwei Wochen) mit drei
  **Etappen** von je etwa 2 Stunden; eine Etappe ist ein Kapitel
  (`latex/kapitel/etappeN.tex`, Lösung `latex/loesungen/etappeN.tex`,
  Werkstattbögen `latex/anhang/etappeN.tex`).
- Jede Chiffre wird erst gebaut (Bleistift, Python) und dann gebrochen
  (Aufgabentyp `angriff`). Das Niveau soll hoch sein; Greta ist sehr schnell.
- **Überzeugende Arbeitsblätter** sind Christoph ausdrücklich wichtig.
- **Alles zum Ausschneiden gehört in `\begin{bastelbogen}{Name}`** (Christoph,
  2026-12-14: nie eine Doppelseite zerschneiden, bis ins LaTeX abgesichert,
  Rückseite gekennzeichnet). Nie von Hand mit `\clearpage` nachbauen.
- Anspielungen auf „Alice im Wunderland" immer wieder, aber dosiert; nur
  Carroll und Tenniel (gemeinfrei), nichts aus dem Disney-Film.
- **Fotos:** Lehrbuch-Anmutung, nicht wissenschaftliche Arbeit — Bilder folgen
  dem Lesefluss, gern mit umlaufendem Text (`\textbild`), gute Platzausnutzung
  (Christoph, 2026-12-14). Immer JPEG, nie PNG für Fotos (PDF-Größe).
- **Gleichzeitig Gebrauchtes auf eine Doppelseite** (Christoph, 2026-12-14):
  Was man beim Arbeiten zusammen im Blick braucht (Brief und Strichliste),
  muss aufgeschlagen nebeneinander liegen, nie Vorder- und Rückseite eines
  Blatts — sonst wird Zählen und Strichemachen zur Qual.
  `werkstattbogen` erzwingt das in der Voreinstellung.
- **Arbeitsblätter dicht setzen:** kein halb leeres Blatt, zusammengehörige
  Bögen auf möglichst wenige Seiten (Christoph, 2026-12-14).
- Nach jeder Änderung `make` laufen lassen und die betroffenen Seiten ansehen
  (`pdftoppm -r 50 -png`), nicht nur auf „Build ok" vertrauen.

## Inhaltliche Sorgfalt

- **Jede Zahl im Buch nachrechnen**, jedes Beispielchiffrat per Skript erzeugen.
  Klartext, Schlüssel und Geheimtext eines Werkstattbogens haben genau eine
  Quelle: `latex/scripts/etappeN_material.py`. Das Skript prüft seine eigenen
  Annahmen (z. B. Buchstabenhäufigkeit) und endet sonst mit Fehlercode.
- Historische Angaben (Jahreszahlen, Namen) nur, wenn sicher; sonst weglassen.
- Python-Snippets unter `latex/code/etappeN/` sind eigenständig lauffähig und
  werden über Region-Marker eingebunden (`\pythoncodeteil`). Deutsche,
  sprechende Bezeichner wie im Schwesterbuch (Ausnahme von der sonst üblichen
  Regel „Bezeichner englisch": Greta soll den Code lesen können).

## LaTeX-Fallen (schon hineingetreten)

- Nicht `git checkout <datei>` zum Zurücknehmen eines Testeingriffs, wenn die
  Datei noch uncommittete Arbeit enthält — erst committen, dann testen.
- Kein `\foreach` innerhalb von `tabular`.
- Kapitel werden in einer `\foreach`-Schleife geladen, also in einer Gruppe:
  Makros, die ein Kapitel für Anhang oder Lösungen definiert, brauchen `\gdef`.
- KOMA `parskip=half` wirkt auch in selbstgebauten Zeilenrastern; dort lokal
  `\parskip=0pt` setzen.
- Kein `\input` in einer Tabelle direkt vor `\bottomrule` — ganze `tabular`
  ins eingebundene File legen.
- Nur typografische Anführungszeichen „…“; ASCII-`"` löst Babel-Kürzel aus.
- `latexmk` endet beim ersten Lauf mit Fehlercode, obwohl das PDF stimmt; echte
  Fehler stehen als `datei.tex:zeile:` im Log unter `build/latex/`.

## Material für die AES-Besuchstage

Zählertelegramme (wM-Bus) sind roter Faden der AES-Tage. Schlüssel und
erfasste Zähler liegen außerhalb dieses Repos in `~/wmbus-dossier/`
(`secrets.env`, `dossier.md`). **Schlüssel nie ins Repo, nie ins Buch;**
Zählernummern anonymisieren (letzte vier Stellen → 1234), außer es ist
Christophs eigener Zähler und er gibt ihn frei.

## Git

Branches `master` / `develop` / `feature/*`. Commit-Texte deutsch, kurz, ohne
Hinweis auf KI (im Buch selbst steht der KI-Hinweis im Impressum, das ist
gewollt). Remote: `origin` = `https://github.com/cgommel/crypto-book` (öffentlich, seit
2026-12-14; dieselbe Adresse steht im Impressum). Alles im Repo ist damit
öffentlich lesbar.
Vor der Weitergabe eines PDFs: erst committen, dann `make` (sonst steht ein `+`
hinter dem Commit im Impressum).
