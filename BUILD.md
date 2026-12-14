---
stand: 8fdb373
datum: 2026-12-14
---

# Buch aus den Quellen bauen

Das Buch wird aus LaTeX-Quellen gebaut, mit `xelatex`, `glossaries-extra`,
`tcolorbox` und `minted` (Code-Highlighting via Pygments). Der Werkzeugkasten
stammt aus dem Schwesterprojekt `redundancy-book`.

## Schnellstart

```bash
make             # Hauptbuch nach pdf/alice-und-bob-im-chiffrenland.pdf
make test-code   # prüft die Python-Snippets syntaktisch
make clean       # entfernt build/latex/ und pdf/
```

Fertige PDFs landen in `pdf/`, LaTeX-Zwischendateien in `build/latex/`.
Beide sind gitignored.

## Container-Build

```bash
make container         # bevorzugt Apple `container`, Fallback `docker`
ENGINE=docker make container
make container-clean
```

## Lokale Voraussetzungen (ohne Container)

```bash
sudo tlmgr install fvextra framed newunicodechar latexmk \
                   tcolorbox changepage tikzfill pdfcol \
                   needspace unicode-math collection-latexextra
brew install --cask font-dejavu   # Marginalien-Symbole
brew install pygments
```

Die Schriften (Source Serif 4, Source Sans 3, Source Code Pro, STIX Two Math)
liegen vendored unter `latex/fonts/`.

## Verzeichnisstruktur

```text
.
├── Makefile
├── latex/
│   ├── alice-und-bob-im-chiffrenland.tex
│   │                          Hauptbuch-Master (Titelseite, \maxetappe)
│   ├── buch-rumpf.tex         Body fürs Hauptbuch (Schleife über die Etappen)
│   ├── auszug-rumpf.tex       Body für Auszüge (\auszugvon .. \auszugbis)
│   ├── impressum.tex          Rückseite des Titelblatts (Lizenz, KI-Hinweis, Git-Stand)
│   ├── bildquellen.tex        Quellenregister der Fotos
│   ├── praeambel.tex          Pakete, Geometrie, Schriften, Kopfzeile
│   ├── farben.tex             CMYK-Farbset für die vier Aufgabentypen
│   ├── befehle.tex            Aufgaben-Umgebungen, Code-Snippet-Wrapper
│   ├── glossar.tex            Glossar-Einträge
│   ├── kapitel/etappeN.tex    Etappen
│   ├── loesungen/etappeN.tex  Lösungen pro Etappe
│   ├── anhang/etappeN.tex     optionale Anhänge (Tabellen, Werkstattbögen)
│   ├── code/etappeN/*.py      lauffähige Python-Snippets mit Region-Markern
│   ├── scripts/extract_region.py     schneidet Code-Regionen zur Build-Zeit aus
│   ├── scripts/etappeN_material.py   erzeugt Werkstattbogen-Bausteine (von Hand aufrufen)
│   ├── abbildungen/etappeN/          erzeugte TeX-Bausteine, eingecheckt
│   └── fonts/
├── build/                     Dockerfile, in-container.sh
├── doku/                      redaktionelle Dokumentation
└── knowledge/                 Fremdliteratur
```

## Eine Etappe hinzufügen

1. `latex/kapitel/etappeN.tex` und `latex/loesungen/etappeN.tex` anlegen.
2. In `latex/alice-und-bob-im-chiffrenland.tex` `\maxetappe` hochziehen.

## Aufgaben-Umgebungen

```latex
\begin{bleistiftuebung}{N}{Titel} ... \end{bleistiftuebung}   % orange
\begin{pythoneinheit}{N}{Titel}   ... \end{pythoneinheit}     % blau
\begin{werkzeugcheck}{Titel}      ... \end{werkzeugcheck}     % grün
\begin{angriff}{N}{Titel}         ... \end{angriff}           % ziegelrot, neu
```

## Impressum und Git-Stand

Die Rückseite des Titelblatts (`latex/impressum.tex`) nennt Lizenz,
KI-Unterstützung, Repo-Adresse sowie Branch und Commit. `make` schreibt dafür
vor jedem Build `latex/_gitinfo.tex` (`latex/scripts/gitinfo.py`, gitignored).
Ein `+` hinter dem Hash heißt: Beim Bauen gab es uncommittete Änderungen. Für
ein PDF, das weitergegeben wird, erst committen, dann bauen.

Die Repo-Adresse steht an genau einer Stelle: `\buchrepo` in `impressum.tex`.

## Fotos

```latex
\textbild{chiffrierscheibe}{5.4cm}{Bildunterschrift}   % Außenkante, Text läuft herum
\breitbild{enigma-draufsicht}{0.8\linewidth}{Bildunterschrift}   % zentriert, an Ort und Stelle
```

- Datei: `latex/abbildungen/fotos/<schluessel>.jpg` — **immer JPEG**, höchstens
  2000 Pixel Kantenlänge (`magick … -resize '2000x2000>' -strip -quality 85`).
  PNG nur für Strichgrafik.
- Quelle anmelden in `latex/bildquellen.tex` (`\fotoquelle{…}`); ein nicht
  angemeldetes Foto bricht den Build mit Fehler.
- Der Bildnachweis im Anhang entsteht automatisch, mit Seitenzahl.
- `\textbild` nur vor gewöhnlichen Absätzen mit genug Text; nie direkt vor
  Listen, Tabellen oder Aufgabenboxen.

## Bastelbögen (Blätter zum Zerschneiden)

```latex
\begin{bastelbogen}{Chiffrierscheibe}
  ...  % höchstens eine Seite
\end{bastelbogen}
```

Die Umgebung setzt den Inhalt auf eine physische Vorderseite, erzeugt die
gekennzeichnete, sonst leere Rückseite selbst und prüft beides über den
Shipout-Zähler (echte Blattfolge im PDF, nicht die gedruckte Seitennummer).
Bei einem Verstoß (Inhalt länger als eine Seite, falsche Seitenlage) meldet
LaTeX einen `Bastelbogen-Fehler`; das Makefile sucht dieses Stichwort im Log
und lässt `make` scheitern. Im Erfolgsfall steht im Log
`Bastelbogen ok: "…" auf Blatt mit den PDF-Seiten n und n+1`.

Voraussetzung für die Garantie: Das PDF wird doppelseitig ab PDF-Seite 1
gedruckt, ohne vorgeschaltete Einzelseite.

## Werkstattbögen neu erzeugen

```bash
python3 latex/scripts/etappe1_material.py   # prüft die Statistik, schreibt abbildungen/etappe1/
cp latex/abbildungen/etappe1/chiffrat.txt latex/code/etappe1/
```

Das Skript ist die einzige Quelle für Klartext, Schlüssel und Geheimtext.
Der Buch-Build ruft es nicht auf.

## Noch nicht übernommen

- CI (`.github/workflows` des Schwesterprojekts): steht noch aus; das Remote gibt es seit 2026-12-14.
- Auszug-Master und Make-Targets pro Besuchstag: kommen mit der ersten Etappe.
